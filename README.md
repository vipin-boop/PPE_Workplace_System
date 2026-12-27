# 🦺 Real-Time PPE Detection System for Workplace Safety

An AI-powered **Personal Protective Equipment (PPE) Detection System** designed to improve workplace safety by automatically detecting workers and identifying missing safety equipment in real time using computer vision and deep learning.

The system uses **YOLOv8** to detect PPE compliance, logs safety violations, captures evidence images, and provides a web-based dashboard for monitoring workplace safety.

## 🚀 Project Overview

The Real-Time PPE Detection System helps monitor whether workers are following essential workplace safety requirements.

It identifies workers who are not wearing the required Personal Protective Equipment (PPE), records violations, and maintains violation history for monitoring and analysis.

## ✨ Key Features

- **Real-Time PPE Detection:** Detects safety equipment using YOLOv8.
- **PPE Compliance Monitoring:** Identifies missing helmets, masks, and safety vests.
- **Person Detection:** Detects individuals in the camera feed.
- **Violation Logging:** Automatically records missing-PPE violations.
- **Evidence Capture:** Saves cropped images as evidence of detected violations.
- **Cooldown Mechanism:** Uses a 30-second cooldown to reduce repeated violation logging.
- **Face Recognition:** Uses InsightFace with ArcFace (`buffalo_l`) for employee identification.
- **Web-Based Dashboard:** Provides a React-based interface for system monitoring.
- **Database Management:** Stores violation records using SQLite.
- **Authentication:** Implements JWT-based authentication.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Deep Learning | YOLOv8 |
| Computer Vision | OpenCV |
| Face Recognition | InsightFace, ArcFace |
| Backend | FastAPI |
| Frontend | React.js |
| Database | SQLite |
| Authentication | JWT |
| Development Environment | VS Code |

## 🧠 PPE Detection Classes

The YOLOv8 detection model identifies the following classes:

1. Hardhat
2. Mask
3. NO-Hardhat
4. NO-Mask
5. NO-Safety Vest
6. Person
7. Safety Cone
8. Safety Vest
9. Machinery
10. Vehicle

The system focuses on identifying missing PPE and recording safety violations.

## 🏗️ System Architecture

The application follows a frontend-backend architecture.

**Detection Workflow:**

1. Camera captures the workplace environment.
2. YOLOv8 processes the video frames.
3. The model detects workers and PPE equipment.
4. The system identifies missing safety equipment.
5. Face recognition assists with employee identification.
6. Violation details and evidence are recorded.
7. The React frontend displays relevant monitoring information.

## 📁 Project Structure

```text
PPE_WORKPLACE_SYSTEM/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── detection/
│   │   ├── services/
│   │   └── ...
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── ...
│
├── dataset/
│
├── test/
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or compatible version
- Node.js and npm
- Git
- Webcam or camera
- Windows operating system (for the current development setup)

### 1. Clone the Repository

```bash
git clone https://github.com/vipin-boop/PPE_Workplace_System.git
```

### 2. Navigate to the Project

```bash
cd PPE_Workplace_System
```

### 3. Backend Setup

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install the backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Start the FastAPI backend using your configured application entry point.

The backend is configured to run at:

```text
http://localhost:8000
```

### 4. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server using the configured npm start script.

The frontend is configured to run at:

```text
http://localhost:3000
```

## 🗄️ Database

The application uses SQLite to maintain workplace safety violation records.

Database file:

```text
ppe_violations.db
```

The database stores relevant violation information and supports violation history tracking.

## 🔐 Security and Authentication

- JWT-based authentication.
- Token storage using browser local storage.
- Protected application functionality.
- Employee identification through face recognition.

## 💻 Hardware Requirements

- Windows-based development environment.
- Webcam or compatible camera.
- CPU-based model inference is supported.
- No dedicated GPU is required for the current CPU-based setup.

## 🎯 Project Objectives

- Improve workplace safety monitoring.
- Automate PPE compliance detection.
- Reduce manual safety inspection efforts.
- Maintain records of safety violations.
- Support faster identification of workplace safety issues.

## 🔮 Future Enhancements

- Cloud-based violation management.
- Email and notification alerts.
- Advanced safety analytics and reporting.
- Multi-camera workplace monitoring.
- Improved employee and violation management.
- Integration with enterprise safety management systems.

## 👨‍💻 Author

**Vipin V Lal**

B.Tech – Computer Science and Engineering

GitHub: [vipin-boop](https://github.com/vipin-boop)

---

⭐ If you find this project interesting, consider giving the repository a star!
