# 📚 AI Syllabus Scanner

**Automated Course Planning Tool for Students**

## 🚀 Overview

Syllabus Scanner is a full-stack web application that uses Generative AI (Google Gemini 2.0) to automatically parse PDF course syllabi and extract critical due dates, exams, and assignments. It replaces manual data entry with an automated, intelligent pipeline.

## 🛠️ Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript (Fetch API)
- **Backend:** Python 3, Flask
- **AI/ML:** Google Gemini API (LLM Integration)
- **Data Processing:** `pypdf` for binary file parsing

## ✨ Key Features

- **PDF Parsing:** robust extraction of text from unstructured PDF documents.
- **AI Analysis:** Utilizes Large Language Models (LLMs) to identify context-specific dates.
- **Secure Architecture:** Environment variable management for API security.

## 💻 How to Run Locally

1.  **Clone the repository**

    ```bash
    git clone [https://github.com/YOUR_USERNAME/syllabus-scanner.git](https://github.com/YOUR_USERNAME/syllabus-scanner.git)
    cd syllabus-scanner
    ```

2.  **Set up the Virtual Environment**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**
    Create a `.env` file and add your Google API key:

    ```text
    GEMINI_API_KEY=your_key_here
    ```

5.  **Run the Server**
    ```bash
    python3 app.py
    ```

## 📸 Future Roadmap

- [ ] One-click export to Google Calendar (.ics file generation)
- [ ] Drag-and-drop UI improvements
- [ ] Cloud Deployment
