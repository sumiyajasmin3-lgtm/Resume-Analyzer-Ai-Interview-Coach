Resume Analyzer and AI Interview Coach

An AI-powered web application built using Python and Streamlit that helps job seekers analyze their resumes against job descriptions and prepare for interviews using Google Gemini.

Project Overview

Finding suitable job opportunities and preparing for interviews can be challenging for freshers. This project helps users understand how well their resumes match a job description, identify missing skills, receive AI-powered feedback, and practice interview questions.

Users can upload their resumes in PDF format, enter a job description, and generate personalized resume analysis and interview preparation.

Features

- Upload resumes in PDF format.
- Extract resume text using pdfplumber.
- Enter and analyze job descriptions.
- Automatically identify technical and soft skills.
- Calculate a keyword-based resume match score.
- Display matched and missing skills.
- Generate detailed AI-powered resume feedback.
- Generate Technical, HR, and Project interview questions.
- Provide sample answers and interview preparation tips.
- Simple and interactive Streamlit interface.

Technologies Used

Technology| Purpose
Python| Main programming language
Streamlit| Web application interface
pdfplumber| PDF text extraction
Google Gemini API| AI-powered resume analysis and interview preparation
python-dotenv| Environment variable management
Regular Expressions| Text processing and skill extraction

How It Works

1. Upload your resume in PDF format.
2. Enter the job description.
3. Extract text from the uploaded resume.
4. Identify skills from the resume and job description.
5. Calculate the resume match score based on matching skills.
6. Display matched and missing skills.
7. Generate detailed resume feedback using Google Gemini.
8. Select an interview type: Technical, HR, or Project.
9. Generate relevant interview questions and sample answers.

Project Structure

Resume-Analyzer-Ai-Interview-Coach/
│
├── app.py
├── requirements.txt
├── .env
└── README.md

Installation and Setup

1. Clone the Repository

git clone https://github.com/sumiyajasmin3-lgtm/Resume-Analyzer-Ai-Interview-Coach.git

2. Navigate to the Project Folder

cd Resume-Analyzer-Ai-Interview-Coach

3. Install Dependencies

pip install -r requirements.txt

4. Configure the Gemini API Key

Create a ".env" file in the project folder and add:

GOOGLE_API_KEY=your_gemini_api_key

Replace "your_gemini_api_key" with your own Google Gemini API key.

Important: Never upload your actual API key or ".env" file to GitHub.

5. Run the Application

streamlit run app.py

The application will open in your web browser.

Important Notes

- The resume match score is calculated using keyword-based skill matching.
- AI-powered analysis and interview preparation use the Google Gemini API.
- The application currently supports text-based PDF resumes.
- A valid Google Gemini API key is required for AI features.

Future Enhancements

- Add support for more document formats.
- Improve skill matching with semantic analysis.
- Add resume improvement recommendations.
- Include more interview preparation categories.
- Add downloadable resume analysis reports.

Author

Sumiya Jasmin

B.Tech – Computer Science and Engineering

GitHub: "sumiyajasmin3-lgtm" (https://github.com/sumiyajasmin3-lgtm)
