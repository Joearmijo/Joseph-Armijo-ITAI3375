from pathlib import Path
import pandas as pd, numpy as np, sqlite3, hashlib, json, zipfile, urllib.request, io
URL='https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip'
FIELDS=['encounter_id','patient_nbr','race','gender','age','time_in_hospital','num_lab_procedures','num_procedures','num_medications','number_outpatient','number_emergency','number_inpatient','number_diagnoses','diabetesMed','readmitted']
NUM=FIELDS[5:13]
AGE=[f'[{i}-{i+10})' for i in range(0,100,10)]
RACE=['Caucasian','AfricanAmerican','Asian','Hispanic','Other']

def run(root='.', source=None):
    root=Path(root); out=root/'outputs'; out.mkdir(parents=True,exist_ok=True)
    try:
        if source is None:
            local=root/'diabetic_data.csv'
            if not local.exists() and (root/'source'/'diabetic_data.csv').exists(): local=root/'source'/'diabetic_data.csv'
            if local.exists(): source=local.read_bytes()
            else:
                with urllib.request.urlopen(URL,timeout=90) as r: archive=r.read()
                with zipfile.ZipFile(io.BytesIO(archive)) as z: source=z.read(next(n for n in z.namelist() if n.endswith('diabetic_data.csv')))
        raw=pd.read_csv(io.BytesIO(source),dtype=str,keep_default_na=False)
        assert set(FIELDS)<=set(raw), 'Required fields missing'
        assert len(raw)==101766, f'Unexpected source count: {len(raw)}'
        sha=hashlib.sha256(source).hexdigest()
        x=raw[FIELDS].copy(); x['source_row']=np.arange(1,len(x)+1)
        x=x.sample(n=10000,random_state=3375).sort_values('source_row').copy()
        before=x.copy(); x['race']=x.race.replace({'?':'Unknown','':'Unknown'}); x['gender']=x.gender.replace({'Unknown/Invalid':'Unknown','?':'Unknown','':'Unknown'})
        for c in NUM: x[c]=pd.to_numeric(x[c],errors='coerce')
        valid=x.encounter_id.str.fullmatch(r'\d+') & x.patient_nbr.str.fullmatch(r'\d+') & x.age.isin(AGE) & x.race.isin(RACE+['Unknown']) & x.gender.isin(['Male','Female','Unknown']) & x.readmitted.isin(['NO','<30','>30']) & x.diabetesMed.isin(['Yes','No']) & x.time_in_hospital.between(1,14)
        for c in NUM: valid &= x[c].notna() & (x[c]>=0) & (x[c]%1==0)
        valid &= x.num_lab_procedures.ge(1) & x.num_medications.ge(1) & x.number_diagnoses.ge(1)
        dup=x.encounter_id.duplicated(keep='first'); keep=valid & ~dup
        removed=x.loc[~keep,['source_row','race','gender','age']].copy(); removed['reason']=np.where(~valid.loc[~keep],'invalid or missing required value','duplicate encounter identifier'); removed.to_csv(out/'excluded_rows.csv',index=False)
        clean=x.loc[keep].copy(); repeat=int(clean.patient_nbr.duplicated().sum()); clean=clean.drop(columns=['patient_nbr','encounter_id']); clean.insert(0,'curated_id',clean.source_row.map(lambda i:f'ENC-{i:06d}')); clean['readmitted_30d']=(clean.readmitted=='<30').astype(int)
        for c in NUM: clean[c]=clean[c].astype(int)
        clean.to_csv(out/'curated_encounters.csv',index=False)
        with sqlite3.connect(out/'curated_encounters.sqlite') as db:
            clean.to_sql('encounters',db,if_exists='replace',index=False); db.execute('CREATE UNIQUE INDEX IF NOT EXISTS ix_encounters ON encounters(curated_id)'); assert db.execute('SELECT COUNT(*) FROM encounters').fetchone()[0]==len(clean)
        reread=pd.read_csv(out/'curated_encounters.csv'); pd.testing.assert_frame_equal(clean.reset_index(drop=True),reread,check_dtype=False)
        coverage=[]
        for c in ['race','gender','age','readmitted']:
            a=raw[c].replace({'?':'Unknown','':'Unknown','Unknown/Invalid':'Unknown'}).value_counts(); b=x[c].value_counts(); d=clean[c].value_counts()
            for k in sorted(set(a.index)|set(b.index)|set(d.index)):
                coverage.append(dict(field=c,group=k,source=int(a.get(k,0)),sample=int(b.get(k,0)),curated=int(d.get(k,0)),removed=int(b.get(k,0)-d.get(k,0)),source_pct=round(100*a.get(k,0)/len(raw),3),curated_pct=round(100*d.get(k,0)/len(clean),3)))
        pd.DataFrame(coverage).to_csv(out/'coverage.csv',index=False)
        # Independent record reconciliation using original source row positions.
        review=clean.sample(n=min(100,len(clean)),random_state=12).copy(); audit=[]
        for _,r in review.iterrows():
            original=raw.iloc[int(r.source_row)-1]; mismatches=[]
            for c in FIELDS[2:]:
                expected=original[c]
                if c in ['race','gender'] and expected in ['?','','Unknown/Invalid']: expected='Unknown'
                if c in NUM: expected=int(expected)
                if r[c]!=expected: mismatches.append(c)
            audit.append(dict(curated_id=r.curated_id,source_row=r.source_row,automated_mismatch=';'.join(mismatches),source_demographic_missing=original.race in ['?',''] or original.gender in ['Unknown/Invalid','?',''],manual_status='PENDING',manual_issue=''))
        audit=pd.DataFrame(audit); audit.to_csv(out/'manual_review_checklist.csv',index=False)
        stats={'source_sha256':sha,'source_rows':len(raw),'source_fields':len(raw.columns),'sample_rows':len(x),'curated_rows':len(clean),'curated_fields':len(clean.columns),'excluded_rows':int((~keep).sum()),'invalid_rows':int((~valid).sum()),'duplicate_encounters_in_sample':int(dup.sum()),'repeat_patient_encounters_after_first':repeat,'unknown_race':int((clean.race=='Unknown').sum()),'unknown_gender':int((clean.gender=='Unknown').sum()),'source_missing_markers_by_field':{c:int(raw[c].isin(['?','']).sum()) for c in raw},'automated_review_rows':len(audit),'automated_review_mismatch_rows':int(audit.automated_mismatch.ne('').sum()),'review_rows_with_source_demographic_missing':int(audit.source_demographic_missing.sum()),'manual_review_rows':0,'manual_review_problem_rows':None,'readmitted_30d_count':int(clean.readmitted_30d.sum()),'readmitted_30d_pct':round(100*clean.readmitted_30d.mean(),3),'synthetic_rows':0}
        assert clean.curated_id.is_unique and clean.source_row.is_unique and not clean.isna().any().any()
        for name,group in [('age','age'),('stay','time_in_hospital'),('prior_inpatient','number_inpatient'),('prior_emergency','number_emergency'),('race','race'),('gender','gender')]:
            clean.groupby(group).readmitted_30d.agg(encounters='size',readmitted='sum',rate='mean').reset_index().to_csv(out/f'analysis_{name}.csv',index=False)
        # Full source reconciliation and database parity, independent of the sample audit.
        fields=[c for c in FIELDS if c in clean.columns]
        aligned=raw.iloc[clean.source_row.to_numpy()-1].reset_index(drop=True)
        expected=aligned[fields].copy()
        expected['race']=expected.race.replace({'?':'Unknown','':'Unknown'})
        expected['gender']=expected.gender.replace({'Unknown/Invalid':'Unknown','?':'Unknown','':'Unknown'})
        mismatch=int((expected.astype(str)!=clean[fields].reset_index(drop=True).astype(str)).any(axis=1).sum())
        assert mismatch==0
        with sqlite3.connect(out/'curated_encounters.sqlite') as db:
            sql=pd.read_sql_query('SELECT * FROM encounters ORDER BY source_row',db)
        pd.testing.assert_frame_equal(sql,clean.reset_index(drop=True),check_dtype=False)
        assert ((clean.readmitted=='<30').astype(int)==clean.readmitted_30d).all()
        stats.update(full_source_reconciliation_rows=len(clean),full_source_reconciliation_mismatch_rows=mismatch,csv_sqlite_full_comparison='PASS',derived_outcome_check='PASS')
        comparison=[]
        for _,r in review.iterrows():
            original=raw.iloc[int(r.source_row)-1]
            entry={'source_row':r.source_row,'curated_id':r.curated_id}
            for f in fields:
                entry[f+'_source']=original[f]; entry[f+'_curated']=r[f]
            entry.update(readmitted_30d=r.readmitted_30d,human_status='PENDING',human_issue='')
            comparison.append(entry)
        pd.DataFrame(comparison).to_csv(out/'manual_review_side_by_side.csv',index=False)
        (out/'validation.json').write_text(json.dumps(stats,indent=2)); (out/'run_status.txt').write_text('Automated pipeline passed. Manual review and release approval pending.\n')
        (out/'Validation_Record.md').write_text('# Validation record\n\n'+ '\n'.join(f'- {k}: {v}' for k,v in stats.items() if k!='source_missing_markers_by_field')+'\n\nSee coverage.csv for group counts and exclusions, validation.json for source missingness, and analysis tables for descriptive questions. Unknown demographic values retained; repeat encounters are not independent patients. Automated reconciliation is not manual review.\n')
        (out/'Summary_Results.md').write_text(f'# Measured results\n\nThe curated sample contains {len(clean):,} encounters. {stats["readmitted_30d_count"]:,} ({stats["readmitted_30d_pct"]}%) had a recorded readmission within 30 days. Filtering removed {stats["excluded_rows"]} sampled records. Unknown race: {stats["unknown_race"]}; unknown gender: {stats["unknown_gender"]}. Automated reconciliation checked {len(audit)} records and found {stats["automated_review_mismatch_rows"]} mismatches. Manual review is pending. See group analysis tables; associations do not establish causation.\n')
        print(json.dumps(stats,indent=2)); return stats
    except Exception as exc:
        (out/'run_status.txt').write_text(f'FAILED: {type(exc).__name__}: {exc}\n'); raise

if __name__=='__main__': run()
