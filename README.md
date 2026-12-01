# JobMatch AI

Final project for the Building AI course

## Summary

JobMatch AI is an intelligent assistant that helps unemployed people find jobs faster. It analyzes resumes, recommends matching vacancies using AI, and helps improve resume text and cover letters.

## Background

Many people spend months applying for jobs with very little success. They send dozens of applications and rarely get replies. This is especially hard for recent graduates, career changers, and people who have been unemployed for a long time.

My motivation is to make the job search process less stressful and more effective with the help of artificial intelligence.

## How is it used?

1. The user pastes their resume into the system
2. The AI analyzes the text and extracts key skills
3. The system finds the most relevant job vacancies
4. It suggests improvements to the resume
5. It can generate a cover letter

The main users are unemployed people, career consultants, and employment centers.

## Data sources and AI methods

- Job vacancy data from open sources (hh.ru, Kaggle datasets)
- Resume examples
- Natural Language Processing (TF-IDF, cosine similarity)
- Recommendation systems
- Text generation for improving resumes

## Challenges

- The system cannot guarantee a job
- Quality depends on the freshness of vacancy data
- May work worse for rare or very specialized professions
- Possible bias in recommendations if training data is unbalanced
- Does not replace human judgment in the hiring process

## What next?

- Add interview preparation with common questions
- Create a mobile version
- Integrate with real job boards via API
- Add support for career change recommendations
- Partner with employment centers

## Acknowledgments

- Building AI course by University of Helsinki and Reaktor
- scikit-learn library
- Streamlit for the interface
