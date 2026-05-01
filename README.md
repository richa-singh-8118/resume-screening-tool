# 📄 AI-Based Resume Screening Tool## 📌 OverviewThis project is an AI-powered Resume Screening Tool designed to automate the process of shortlisting candidates based on a given job description using Natural Language Processing (NLP) techniques.It analyzes resumes, compares them with job requirements, and ranks candidates based on relevance, helping reduce manual effort in recruitment workflows.---## 🚀 Features- Extracts and processes text from multiple resumes  - Compares resumes with a given job description  - Uses NLP techniques for intelligent matching  - Ranks candidates based on similarity score  - Automates resume filtering and shortlisting  ---## 🛠️ Tech Stack- **Language:** Python  - **Libraries:** Scikit-learn, NumPy  - **NLP Techniques:** TF-IDF Vectorization, Text Preprocessing  - **Similarity Measure:** Cosine Similarity  ---## ⚙️ How It Works1. Load the job description from a text file  2. Read all resumes from the `resumes/` directory  3. Preprocess text (remove stopwords, clean data)  4. Convert text into numerical vectors using TF-IDF  5. Compute similarity scores using cosine similarity  6. Rank resumes based on relevance to job description  ---## 📂 Project Structure
resume-screening-tool/
│── resumes/                  # Folder containing candidate resumes
│── app.py                    # Main execution file
│── resume_screening.py       # Core NLP logic
│── job_description.txt       # Input job description
│── README.md                 # Project documentation
---## ▶️ Installation & Setup### 1. Clone the repository```bashgit clone https://github.com/richa-singh-8118/resume-screening-tool.gitcd resume-screening-tool
2. Install dependencies
pip install scikit-learn numpy
3. Run the application
python app.py

📊 Output


Displays ranked resumes with similarity scores


Helps identify best-fit candidates efficiently



🎯 Use Cases


Resume shortlisting for HR teams


Automated candidate screening


Recruitment workflow optimization



💡 Future Improvements


Add web interface using Flask or Streamlit


Integrate advanced models (BERT / LLMs)


Support PDF/DOCX parsing


Add visualization dashboard



📸 (Optional)
Add screenshots or sample output here for better understanding.

🤝 Contributing
Contributions are welcome! Feel free to fork the repo and submit pull requests.

📬 Contact
Richa Singh
📧 richa.singh8118@gmail.com
🔗 https://github.com/richa-singh-8118
---# 🔥 After You Paste This (Important)Do these 2 small things 👇## 1. Update repo description👉 Add this:```textAI-powered Resume Screening Tool using NLP (TF-IDF + Cosine Similarity) to rank candidates based on job description relevance.

