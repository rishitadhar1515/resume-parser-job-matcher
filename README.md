# AI-Based Resume Parsing and Job Matching Module

## Overview
This repository contains the Resume Parsing and Skill–Job Matching module of an AI-based Job Recommendation Chatbot. The system extracts structured information from user resumes and matches them with relevant job roles using semantic similarity.

## Workflow
1. Resume upload (PDF / DOCX)
2. Text extraction using pdfplumber and docx2txt
3. Information extraction using spaCy (NER + rule-based patterns)
4. Semantic embedding generation using Sentence-BERT
5. Job matching using FAISS and cosine similarity
6. Output top job domains, companies, and matching scores

## Technologies Used
- Python
- spaCy
- Sentence-BERT
- FAISS
- pdfplumber
- docx2txt

## My Contribution
I was responsible for designing and implementing the backend NLP pipeline including resume parsing, semantic embedding generation, and intelligent job matching logic.
