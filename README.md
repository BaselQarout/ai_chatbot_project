# AI Chatbot Project

## Description

A simple AI chatbot web application using FastAPI (backend) and Streamlit (frontend), powered by Google Gemini API.

---

## Tech Stack

- FastAPI
- Streamlit
- Google Gemini API

---

## Project Structure

```
ai-chatbot-project/
├── backend/
├── frontend/
├── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-chatbot-project.git
cd ai-chatbot-project
```

---

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
# venv\Scripts\Activate.ps1    # PowerShell

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend will run on:

```
http://127.0.0.1:8000
```

---

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend
streamlit run app.py
```

Frontend will run on:

```
http://localhost:8501
```

---

## Environment Variables

Create a `.env` file inside `backend/`:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Features

- Chat interface
- Backend API with FastAPI
- Integration with Gemini AI
- Conversation history (frontend session)

---

## Notes

- Make sure the backend is running before starting the frontend
- Do not commit `.env` or `venv/` to GitHub
