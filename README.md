📄 Resume Analyzer & AI Interview Coach

An AI-powered resume analysis and interview preparation application built using Python, Streamlit, and Google Gemini API.

📌 Project Overview

Resume Analyzer & AI Interview Coach helps candidates evaluate their resumes against job descriptions and prepare for interviews.

The application extracts information from uploaded PDF resumes, identifies relevant skills, calculates a keyword-based job match score, and uses Google Gemini to generate resume feedback and personalized interview preparation questions.

✨ Features

- Upload resumes in PDF format.
- Extract text from PDF resumes.
- Enter job descriptions for comparison.
- Identify technical and soft skills.
- Calculate resume-job match percentage using keyword matching.
- Display matched and missing skills.
- Generate AI-powered resume analysis.
- Receive resume improvement suggestions.
- Generate Technical Interview questions.
- Generate HR Interview questions.
- Generate Project Interview questions.
- Get sample answers and important preparation points.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Streamlit| Web application interface
pdfplumber| PDF text extraction
Google Gemini API| AI-powered analysis and interview preparation
python-dotenv| Environment variable management
Regular Expressions| Text processing and skill identification

⚙️ How It Works

1. Upload a resume in PDF format.
2. Extract text using pdfplumber.
3. Paste the target job description.
4. Identify skills from both the resume and job description using predefined keywords.
5. Calculate the match score based on matched job skills.
6. Display matched skills and skills to improve.
7. Send the resume and job description to Google Gemini for detailed analysis.
8. Select an interview type: Technical, HR, or Project.
9. Generate personalized questions, sample answers, and preparation tips using Gemini.

📂 Project Structure

Resume-Analyzer-Ai-Interview-Coach/
│
├── app.py
├── requirements.txt
├── .env
└── README.md

Note: Adjust this structure to match your actual project files.

🚀 Installation and Setup

1. Clone the Repository

git clone https://github.com/sumiyajasmin3-lgtm/Resume-Analyzer-Ai-Interview-Coach.git

2. Navigate to the Project Folder

cd Resume-Analyzer-Ai-Interview-Coach

3. Install Dependencies

pip install -r requirements.txt

4. Configure the Gemini API Key

Create a ".env" file in the project folder:

GOOGLE_API_KEY=your_gemini_api_key

Replace the placeholder with your own API key.

5. Run the Application

streamlit run app.py

⚠️ Important Notes

- The match score is based on keyword comparison and is not a complete measure of candidate suitability.
- AI-generated feedback and interview answers should be reviewed before use.
- Resume data should be handled responsibly and kept private.

👩‍💻 Author

Sumiya Jasmin

B.Tech – Computer Science and Engineering

GitHub: https://github.com/sumiyajasmin3-lgtm
