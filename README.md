# Face Recognition Attendance System

An AI-powered face recognition attendance system built using Face Recognition, FastAPI, React, and SQLite.

## Features

- Admin login authentication
- Employee registration
- Multiple face image uploads
- Face embedding generation using ArcFace
- Face verification using cosine similarity
- Automatic attendance marking
- Employee management
- Add/Delete employee face images
- Attendance tracking dashboard

## Tech Stack

### Backend
- Python
- FastAPI
- InsightFace (ArcFace)
- OpenCV
- SQLite
- SQLAlchemy

### Frontend
- React.js
- Vite
- JavaScript
- CSS

## Project Structure
version3/
│
├── backend/
│ ├── main.py
│ ├── database.py
│ ├── face_engine.py
│ ├── routers/
│ └── models/
│
├── frontend/
│ ├── src/
│ ├── components/
│ └── pages/
│
└── README.md

## How It Works

1. Admin registers an employee.
2. Multiple face images are uploaded.
3. ArcFace generates face embeddings.
4. Embeddings are stored in the database.
5. During attendance, the captured face is compared with stored embeddings.
6. If similarity crosses the threshold, attendance is marked automatically.

## Setup Instructions

### Backend

Create virtual environment:
python -m venv .venv
Activate environment:

Windows:.venv\Scripts\activate
Install dependencies:
pip install -r requirements.txt


Run backend:


uvicorn backend.main:app --reload


### Frontend

Install packages:


npm install


Run frontend:


npm run dev


## Future Improvements

- Cloud deployment
- Real-time camera recognition
- Better accuracy with larger datasets
- Mobile application integration

## Author

Shreya Sanghavi