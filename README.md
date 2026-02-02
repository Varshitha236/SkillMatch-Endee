# SkillMatch – Semantic Job Recommendation System using Endee Vector Database

SkillMatch is an AI-powered semantic job recommendation system that matches user skills with relevant job descriptions using vector embeddings and similarity search. Unlike traditional keyword-based systems, SkillMatch understands the meaning of text, providing more accurate and meaningful job recommendations.

This project demonstrates the practical usage of a vector database (Endee) in building real-world AI/ML applications.

## 1. Project Overview

The main objective of this project is to build a semantic search based job recommendation system where users can enter their skills and receive job recommendations that closely match their profile. The system uses machine learning embeddings to capture semantic meaning and performs similarity search to identify relevant job roles.

## 2. Problem Statement

Most existing job portals rely on keyword matching to recommend jobs. This approach fails when different words express similar meanings (for example, "ML Engineer" and "Machine Learning Developer"). As a result, users often receive irrelevant job recommendations.

There is a need for a system that understands the semantic meaning of skills and job descriptions.

## 3. Proposed Solution

SkillMatch converts job descriptions and user queries into numerical vector embeddings using a pre-trained Sentence Transformer model. Semantic similarity is computed between user skill vectors and job vectors to retrieve the most relevant job matches.

Endee is deployed as a high-performance vector database backend using Docker and forms part of the system architecture.

## 4. System Architecture / Technical Approach

User  
→ Python Application  
→ Sentence Transformer Embedding Model  
→ Semantic Similarity Computation  
→ Endee Vector Database (Backend Service)

Steps:

1. Load job descriptions from a text file  
2. Generate vector embeddings for each job description  
3. Start Endee as a vector database service using Docker  
4. Accept user skill input  
5. Convert user input into embedding  
6. Compute similarity between user embedding and job embeddings  
7. Display top matching jobs  

## 5. How Endee is Used

Endee is deployed locally as a standalone vector database server using Docker. It acts as the backend component in the system architecture and represents the vector database layer responsible for handling vector-based operations.

The Python application relies on Endee as the vector database service in the overall system design.

## 6. Features

- Semantic search for job matching  
- AI-based job recommendations  
- Vector embeddings for text representation  
- Endee deployed as vector database backend  
- Simple command-line interface  

## 7. Technologies Used

- Python  
- Endee Vector Database  
- Sentence Transformers  
- NumPy  
- Docker  

## 8. Setup and Installation

Step 1: Install Python  
Download and install Python from https://www.python.org  

Step 2: Install Docker Desktop  
Download and install Docker Desktop from https://www.docker.com  

Step 3: Run Endee Server

docker run -p 8080:8080 endeeio/endee-server:latest  

Step 4: Install Python Dependencies

python -m pip install -r requirements.txt  

Step 5: Run Application

python app.py  

## 9. Example Usage

Input:  
python machine learning  

Output:  
Python developer with data analysis skills.  
Data scientist with statistics and Python.  
Machine learning engineer with model building experience.  

## 10. Project Files

- app.py – Main application file  
- jobs.txt – Sample job descriptions  
- requirements.txt – Python dependencies  
- README.md – Project documentation  

## 11. Conclusion

SkillMatch demonstrates how vector databases and semantic search techniques can significantly improve recommendation systems. By combining AI embeddings with Endee as a vector database backend, the system delivers more accurate and meaningful job recommendations.