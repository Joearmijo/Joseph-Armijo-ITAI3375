# Synthetic Data Generation and Evaluation

## Overview

This project investigates whether synthetic data can address a deliberately created class imbalance in a machine learning training dataset.

The UCI Iris dataset was used as a real reference, and synthetic virginica flower measurements were generated and evaluated against untouched real observations.

## Objective

Improve minority-class representation while evaluating synthetic data quality, coverage, bias, and downstream classification performance.

## Tools and Technologies

- Python
- NumPy
- pandas
- scikit-learn
- Logistic regression
- Statistical analysis
- CSV data processing

## Dataset Composition

| Species | Real Reference | Training Records | Synthetic Added | Final Training |
|---|---:|---:|---:|---:|
| Setosa | 50 | 30 | 0 | 30 |
| Versicolor | 50 | 30 | 0 | 30 |
| Virginica | 50 | 10 | 20 | 30 |
| Total | 150 | 70 | 20 | 90 |

Eighty real observations were reserved for independent testing and were not used to generate synthetic records.

## Generation Method

The synthetic records were generated using a bootstrap-and-perturbation approach with random seed 337511.

Existing virginica training records were sampled and modified using random measurement noise equal to 25% of each feature's training standard deviation.

Generated measurements were rounded to 0.1 centimeters. Records outside the observed training range, nonpositive measurements, and exact duplicates were rejected.

## Generation Results

| Metric | Result |
|---|---:|
| Generation attempts | 31 |
| Accepted synthetic records | 20 |
| Rejected for range violations | 9 |
| Rejected for duplicates | 2 |
| Valid final synthetic records | 20 |
| Missing values in final CSV | 0 |

All generated records were explicitly labeled as synthetic.

## Quality and Coverage Assessment

Although the synthetic records corrected the numerical class imbalance, they did not fully reproduce the variation observed in real virginica flowers.

| Measurement | Real Holdout | Synthetic Data |
|---|---:|---:|
| Mean petal length | 5.55 cm | 5.49 cm |
| Petal length standard deviation | 0.59 cm | 0.32 cm |
| Mean sepal width | 2.97 cm | 3.08 cm |
| Sepal width standard deviation | 0.35 cm | 0.17 cm |
| Petal length above 6 cm | 20% | 0% |

The generation process produced narrower measurement distributions and failed to represent some extreme values.

## Machine Learning Evaluation

Two logistic regression classifiers were evaluated using the same 80 real test records.

| Metric | Real Data Only | With Synthetic Data |
|---|---:|---:|
| Setosa recall | 100% | 100% |
| Versicolor recall | 100% | 100% |
| Virginica recall | 67.5% | 92.5% |
| Overall accuracy | 83.8% | 96.3% |

Synthetic augmentation improved classification results in this particular experiment, especially for the underrepresented virginica class.

## Limitations

- Only one train/test split was evaluated.
- Synthetic observations were generated from ten real virginica training records.
- Some extreme measurements were not represented.
- Synthetic measurements showed less variation than real observations.
- No formal privacy guarantee was applied.
- Improved classification performance does not establish real-world reliability.

## Final Recommendation

Accept the synthetic dataset for controlled classroom demonstrations and further experimental evaluation.

Do not use it as a replacement for real botanical observations or approve it for production deployment without additional validation.

## Reflection

This project helped me understand that balancing a dataset numerically does not necessarily eliminate bias.

The most surprising finding was that the synthetic data improved classifier performance while still failing to represent the complete range of real flower measurements.

I learned that model accuracy alone is insufficient when evaluating synthetic data. Distribution coverage, variability, and similarity to the original observations must also be examined.

If I repeated this project, I would collect more real minority-class observations, compare multiple generation techniques, evaluate additional random splits, and investigate whether the synthetic records are too similar to their original training examples.

## Supporting Documentation

- [Synthetic Data Evaluation Report](ITAI3375_L11_JosephArmijo.docx)
- [Generated Synthetic Iris Dataset](ITAI3375_Lab11_JosephArmijo.csv)

## Dataset Sources

- [UCI Iris Dataset](https://doi.org/10.24432/C56C76)
- [Scikit-learn Iris Dataset Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)
