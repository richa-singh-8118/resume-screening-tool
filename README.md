# 📄 AI-Based Resume Screening Tool

## 📌 Overview
This project is an AI-powered Resume Screening Tool designed to automate the process of shortlisting candidates based on a given job description using Natural Language Processing (NLP) techniques.

It analyzes resumes, compares them with job requirements, and ranks candidates based on relevance, helping reduce manual effort in recruitment workflows.

---

## 🚀 Features
- Extracts and processes text from multiple resumes  
- Compares resumes with a given job description  
- Uses NLP techniques for intelligent matching  
- Ranks candidates based on similarity score  
- Automates resume filtering and shortlisting  

---

## 🛠️ Tech Stack
- **Language:** Python  
- **Libraries:** Scikit-learn, NumPy  
- **NLP Techniques:** TF-IDF Vectorization, Text Preprocessing  
- **Similarity Measure:** Cosine Similarity  

---

## ⚙️ How It Works
1. Load the job description from a text file  
2. Read resumes from the `resumes/` folder  
3. Preprocess text (cleaning, stopword removal)  
4. Convert text into vectors using TF-IDF  
5. Calculate similarity using cosine similarity  
6. Rank resumes based on relevance  

---

## 📂 Project Structure
resume-screening-tool/
│── resumes/
│── app.py
│── resume_screening.py
│── job_description.txt
│── README.md


---

## ▶️ Installation & Setup
### Clone the repository
git clone https://github.com/richa-singh-8118/resume-screening-tool.git

cd resume-screening-tool


### Install dependencies

pip install scikit-learn numpy


### Run the project

python app.py


---

## 📊 Output
- Ranked resumes based on similarity score  
- Helps identify best-fit candidates quickly  

---

## 🎯 Use Cases
- HR automation  
- Resume shortlisting  
- Recruitment workflow optimization  

---

## 💡 Future Improvements
- Add web UI (Streamlit / Flask)  
- Use advanced models (BERT / LLMs)  
- Support PDF/DOCX parsing  

---

## 📬 Contact
**Richa Singh**  
📧 richa.singh8118@gmail.com  
🔗 https://github.com/richa-singh-8118


### Clone the repository

## 📂 Project Structure
