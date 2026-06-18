# AI Resume Ranking System

A Python-based Resume Ranking System that compares candidate resumes against a job description using NLP techniques.

## Features

* PDF Resume Parsing
* TF-IDF Vectorization
* Cosine Similarity Ranking
* Skill Matching
* Weighted Skill Scoring
* Missing Skill Analysis
* Candidate Summary Generation
* CSV Export

## Technologies Used

* Python
* Scikit-Learn
* PyPDF
* NLP

## Project Workflow

1. Read Job Description
2. Parse PDF Resumes
3. Extract Skills
4. Calculate Similarity Score
5. Rank Candidates
6. Generate Summary
7. Export Results to CSV

## Run Project

```bash
pip install -r requirements.txt
python main.py
```

## Example Output

```text
1. Siddharth.pdf
Similarity Score: 20.30%
Skill Score: 37
Matched Skills: python, sql, machine learning, git, oop

2. Abhijit singh.pdf
Similarity Score: 0.00%
Skill Score: 0
```
