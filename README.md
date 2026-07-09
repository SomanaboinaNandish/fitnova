# 🏋️ FitNova AI Sales Call Intelligence System

An end-to-end AI-powered Sales Call Intelligence platform built for the **FitNova AI Engineer Intern Take-Home Assignment**.

The system automatically uploads sales call recordings, transcribes conversations with speaker diarization, analyzes sales quality using Generative AI, stores results in MongoDB, and provides role-based dashboards for Advisors, Team Leaders, and Sales Directors.

---

# 🚀 Features

## ✅ Authentication

- User Registration
- User Login
- JWT Authentication
- Protected Routes
- Password Hashing using bcrypt
- Role-based Access Control (RBAC)

Roles Supported:
- Advisor
- Team Leader
- Sales Director

---

## 🎙 Audio Processing Pipeline

Sales Call Audio
↓

AssemblyAI Speech-to-Text

↓

Speaker Diarization

↓

Conversation Builder

↓

Gemini AI Analysis

↓

MongoDB Storage

↓

Dashboard Visualization

---

## 🧠 AI Analysis

The system automatically evaluates:

- Overall Sales Score
- Communication Skills
- Rapport Building
- Objection Handling
- Closing Skills
- Customer Sentiment
- Conversation Summary
- Strengths
- Weaknesses
- Recommendations

Additionally, the AI detects:

- Missing Needs Discovery
- Weak Closing
- Poor Rapport
- Missed Sales Opportunities
- High/Medium Severity Issues
- Evidence Quotes from Transcript

---

## 📜 Transcript Generation

- Automatic Speech Recognition
- Speaker Identification
- Advisor / Customer Separation
- Full Conversation Display

---

## 💬 Feedback System

Advisors can submit feedback if they believe an AI assessment is incorrect.

Feedback includes:

- Analysis ID
- User
- Feedback Text
- Stored in MongoDB

This demonstrates a Human-in-the-Loop workflow.

---

## 📂 Analysis History

Users can:

- View Previous Analyses
- Open Past Reports
- Delete Reports

History is stored permanently in MongoDB.

---

## 👥 Role-Based Dashboards

### Advisor Dashboard

- Individual Analysis
- Transcript
- AI Scores
- Feedback Submission

### Team Leader Dashboard

- Total Calls
- Average Team Score
- Calls Needing Coaching
- Recent Team Calls

### Sales Director Dashboard

- Organization Overview
- Total Calls
- Organization Average Score
- Overall Sales Performance

---

# 🗄 Database

MongoDB Atlas

Collections:

- users
- sales_analysis
- feedback

Example Analysis Document

```json
{
    "_id": "...",
    "user_email": "...",
    "audio_path": "...",
    "conversation": "...",
    "analysis": {},
    "created_at": "..."
}
```

---

# 🏗 System Architecture

```
          Sales Call Audio
                 │
                 ▼
        AssemblyAI API
       (Speech + Diarization)
                 │
                 ▼
     Speaker Conversation Builder
                 │
                 ▼
        Gemini 2.5 Flash AI
                 │
                 ▼
        Sales Call Analysis
                 │
                 ▼
            MongoDB Atlas
        ┌────────┼────────┐
        ▼        ▼        ▼
     Advisor   Team     Director
    Dashboard Dashboard Dashboard
```

---

# 🛠 Tech Stack

## Frontend

- React
- React Router
- Axios
- Tailwind CSS

## Backend

- FastAPI
- Python
- JWT Authentication
- bcrypt

## Database

- MongoDB Atlas

## AI Services

- AssemblyAI
- Google Gemini 2.5 Flash

---

# 📁 Project Structure

```
fitnova-ai
│
├── backend
│   ├── app
│   │   ├── routers
│   │   ├── services
│   │   ├── database
│   │   ├── models
│   │   ├── utils
│   │   └── dependencies
│   │
│   ├── requirements.txt
│   └── main.py
│
├── frontend
│   ├── src
│   │   ├── api
│   │   ├── components
│   │   ├── pages
│   │   ├── routes
│   │   └── utils
│   │
│   └── package.json
│
└── README.md
```

---

# ⚙ Installation

## Backend

```bash
cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs at:

```
http://localhost:8000
```

Swagger:

```
http://localhost:8000/docs
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Runs at

```
http://localhost:5173
```

---

# 🔐 Environment Variables

Backend

```
GEMINI_API_KEY=

ASSEMBLY_API_KEY=

MONGODB_URI=

DATABASE_NAME=

SECRET_KEY=
```

Frontend

```
VITE_API_URL=http://localhost:8000/api
```

---

# 📈 Current Workflow

1. User registers and logs in.
2. Audio file is uploaded.
3. AssemblyAI transcribes the recording and performs speaker diarization.
4. Conversation is analyzed by Gemini AI.
5. Scores, summary, and detected issues are generated.
6. Results are stored in MongoDB.
7. Users can view analysis, browse history, submit feedback, and access role-based dashboards.

---

# ⚠ Edge Cases Considered

- Invalid JWT
- Missing Audio File
- Duplicate Registration
- Invalid Login Credentials
- Missing Analysis Record
- AI Feedback Submission
- Speaker Diarization
- Role-Based Authentication

---

# 🔮 Future Improvements

- Source-agnostic ingestion (telephony/CRM integrations)
- Organization and Team data model
- Admin panel for role assignment
- Analytics charts and trends
- Retry mechanism for AI API failures
- PII redaction
- Multi-language support
- RAG-based coaching assistant
- Automated quality monitoring
- Real-time call processing

---

# 📹 Demo

The project demonstrates:

- End-to-end AI pipeline
- Speech-to-Text
- Speaker Diarization
- AI-based Sales Analysis
- MongoDB Storage
- History Management
- Human Feedback Loop
- Role-Based Dashboards
- Secure Authentication

---

# 👨‍💻 Developed By

**Nandish Somanaboina**

IIIT Sri City

AI Engineer Intern Take-Home Assignment
