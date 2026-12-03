# ROS 2 Robotics Knowledge Base and Retrieval Evaluation

## Overview

This project implements and evaluates a local citation-first knowledge retrieval system based on official ROS 2 Jazzy technical documentation.

The experiment compares two document chunking strategies to determine which approach retrieves relevant supporting evidence more effectively.

## Objective

Develop a reproducible robotics knowledge base that retrieves relevant technical information while documenting retrieval failures and unsupported questions.

## Tools and Technologies

- Python
- scikit-learn
- TF-IDF vectorization
- Cosine similarity
- Natural language processing
- Document chunking
- JSON and CSV
- Information retrieval evaluation

## Knowledge Base Content

Seven attributed study-note documents cover the following ROS 2 concepts:

- Nodes and modular robotics software
- Topics and sensor communication
- Services and request-response communication
- Parameters and configuration
- Quality of Service
- Actions and long-running robotics tasks
- tf2 coordinate frames

The corpus contains 1,684 words including metadata.

## System Architecture

Source documentation is converted into attributed local notes, divided into chunks, and indexed using TF-IDF. User queries are compared against indexed chunks using cosine similarity.

The system returns the three highest-ranked passages with source identifiers and similarity scores.

## Experimental Design

Two chunking strategies were evaluated using the same source documents, preprocessing rules, retrieval algorithm, and evaluation questions.

| Method | Chunking Strategy |
|---|---|
| Fixed55 | Fixed-size chunks of 55 words |
| Sections145 | Section-aware chunks of up to 145 words |

Fifteen evaluation questions were defined before indexing. Twelve questions had supporting evidence within the corpus, and three intentionally requested information that was absent.

## Evaluation Results

| Metric | Fixed55 | Sections145 |
|---|---:|---:|
| Chunks generated | 29 | 14 |
| Top-three evidence retrieval | 12/12 | 10/12 |
| Top-three evidence percentage | 100% | 83.3% |
| Expected source in top three | 12/12 | 11/12 |
| Supporting evidence at rank one | 9/12 | 9/12 |
| Mean reciprocal rank | 0.875 | 0.792 |
| Unsupported questions identified through review | 3/3 | 3/3 |

## Documented Failures

The section-aware approach failed to retrieve sufficient supporting evidence for two answerable questions.

The first failure involved continuous sensor communication through ROS 2 topics. Broader passages about configuration and actions ranked above the relevant source.

The second failure involved the command used to identify a service type. The correct source document was retrieved, but the selected passage did not contain the required command.

The failures demonstrated that retrieving the correct document does not necessarily mean retrieving the correct evidence.

## Final Recommendation

Use the fixed-size chunking strategy for this particular knowledge base because it achieved stronger top-three evidence retrieval.

This finding is specific to the tested corpus and should not be generalized to every retrieval system.

## Limitations

- Only seven source documents were evaluated.
- The evaluation contained 15 fixed questions.
- TF-IDF relies on lexical similarity rather than semantic understanding.
- No language model answer-generation stage was tested.
- Retrieval latency was not benchmarked.
- Unsupported questions were identified through evidence review rather than a fully implemented automatic abstention mechanism.

## Reflection

This project helped me understand how document chunking directly affects the quality of information retrieval.

The most surprising result was that smaller chunks retrieved supporting evidence more consistently than larger section-aware chunks. Preserving more context did not automatically improve retrieval performance.

The two failed questions demonstrated that a retrieval system can return relevant-looking information without actually answering the question.

If I repeated this project, I would test overlapping chunks of approximately 70 to 100 words, preserve section headings as metadata, compare lexical and semantic retrieval methods, and introduce an explicit unsupported-answer mechanism.

I would also evaluate the system using a larger document collection, fresh questions, retrieval precision, and latency measurements.

## Supporting Documentation

[Complete ROS 2 Knowledge Base Evaluation Report](ITAI3375_L08_JosephArmijo.pdf)
