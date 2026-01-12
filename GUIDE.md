# NAI Apollo Real Estate Exposure Parser - Complete Guide

Welcome to the comprehensive guide for the **NAI Apollo Real Estate Exposure Parser**. This tool automates the extraction of structured data from commercial real estate documents (PDF/PPTX) to streamline property analysis and integration into internal systems.

---

## 🚀 Getting Started

### Prerequisites

- **Docker Desktop** (Required for the easiest setup)
  - [Download for Mac](https://www.docker.com/products/docker-desktop/)
- OR **Python 3.9+** with **Redis** and **PostgreSQL** installed locally.

### Method 1: Docker Setup (Quickest)

1. **Clone the repository** (if not already done).
2. **Launch the services**:
   ```bash
   docker compose up --build
   ```
   This command starts four containers:
   - `api`: The FastAPI backend (Port 8000).
   - `worker`: The Celery task processor.
   - `frontend`: The Premium Web Application (Port 3000).
   - `dashboard`: The Gradio fallback UI (Port 7861).
   - `redis`: Task broker and backend.
   - `db`: PostgreSQL database.

### Method 2: Manual Setup (Development)

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Start Redis & PostgreSQL services** on your machine.
3. **Configure Environment Variables**:
   Create a `.env` file or export the following:
   ```bash
   DATABASE_URL=postgresql://user:password@localhost:5432/parserdb
   REDIS_URL=redis://localhost:6379/0
   ```
4. **Run the API**:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```
5. **Run the Worker**:
   ```bash
   celery -A app.worker.celery_app worker --loglevel=info
   ```
6. **Run the Dashboard**:
   ```bash
   python app/dashboard.py
   ```

---

## 🛠 Features

### 1. Multi-Format Parsing
The app uses `PyMuPDF` and the `Unstructured` library to handle complex layouts in PDFs and PPTX files.
- **Location**: `app/parser.py`
- **Capability**: Extracts raw text, tables, and document elements.

### 2. LLM-Powered Extraction
Leverages LangChain and Large Language Models (e.g., Mistral-7B) to identify and extract key real estate entities.
- **Location**: `app/extractor.py`
- **Extracted Fields**: Object ID, Address, Usage Type, Area (sqm), Price per sqm, Availability, Features, and Description.

### 3. Intelligent Validation
Every extraction goes through a rule-based validation engine to ensure data quality.
- **Location**: `app/validator.py`
- **Checks**:
    - Area must be a positive number.
    - Price must be within a realistic market range.
    - Address must contain a recognized German city (NAI Apollo focus).
- **Confidence Scoring**: Each result receives a confidence score (0.0 to 1.0) based on validation success.

### 4. Automated Routing
The system automatically determines the next step based on the extraction's confidence score.
- **High Confidence (≥ 0.85)**: Theoretically routes to internal systems (e.g., Wodis).
- **Low Confidence (< 0.85)**: Flags the document for manual human review.

---

## 🖥 Using the App

### Via the Web App (Primary UI)
1. Open your browser to `http://localhost:3000`.
2. **Dashboard**: Drag and drop your PDF/PPTX file.
3. **Extraction**: Click "Start Extraction" and watch the AI process your document in real-time with visual status updates.
4. **Insights**: View structured data, confidence scores, and validation issues in a premium dashboard.

### Via the Gradio Dashboard (Fallback)
1. Open your browser to `http://localhost:7861`.
2. A simpler interface for basic file processing and status checking.

### Via the API (Programmatic)
You can integrate the parser into your own scripts using the REST API.

**Upload a document**:
```bash
curl -X POST "http://localhost:8000/upload" -H "accept: application/json" -H "Content-Type: multipart/form-data" -F "file=@/path/to/your/exposure.pdf"
```

**Check Task Status**:
```bash
curl -X GET "http://localhost:8000/task/{task_id}"
```

---

## 🏗 Architecture Overview

The system is built with a modern, scalable asynchronous architecture:

- **FastAPI**: Handles inbound requests and serves the API.
- **Celery + Redis**: mananages long-running extraction tasks in the background, ensuring the API remains responsive.
- **LangChain**: Orchestrates the LLM prompts and extraction logic.
- **Gradio**: Provides a quick and interactive UI for end-users.

---

## 🧪 Verification & Testing

To run the automated tests:
```bash
pytest
```
---

## ❓ Troubleshooting

### "command not found: docker" or "docker-compose"
This means Docker is either not installed or not running. 
1. **Install**: Download [Docker Desktop](https://www.docker.com/products/docker-desktop/) and follow the installation steps.
2. **Start**: Open the Docker Desktop application and wait for the "Engine Running" status (green icon).
3. **Verify**: Run `docker --version` in your terminal.

### "command not found: pip"
You need to install Python.
- **Mac**: Run `brew install python` (if you have Homebrew) or download from [python.org](https://www.python.org/).

### PORT 3000 already in use
If another app is using port 3000, you can change the mapping in `docker-compose.yml`:
```yaml
frontend:
  ports:
    - "3001:80" # Change 3000 to 3001 or another available port
```
