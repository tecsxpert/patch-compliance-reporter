# Patch Compliance Reporter

AI-powered cybersecurity patch management and compliance reporting tool.

## 🚀 Overview

The Patch Compliance Reporter is a full-stack application designed to help IT teams track, analyze, and manage software patches across their infrastructure. It leverages **Groq (LLaMA-3)** to provide intelligent analysis of vulnerabilities and remediation recommendations.

## 🏗️ Architecture

- **Frontend**: React 18, Vite, Tailwind CSS (Port 3000)
- **Backend**: Spring Boot 3.x, Spring Security (JWT), Spring Data JPA (Port 8080)
- **AI Service**: Flask (Python) with Groq SDK (Port 5000)
- **Database**: PostgreSQL 15
- **Cache**: Redis 7

## 🛠️ Setup & Installation

### Prerequisites
- Docker & Docker Compose
- Node.js (for local frontend development)
- Java 17 (for local backend development)
- Python 3.9+ (for local AI service development)

### 1. Environment Variables
Copy `.env.example` to `.env` and fill in your secrets:
```bash
cp .env.example .env
```
*Note: You must provide a valid `GROQ_API_KEY` for AI features to work.*

### 2. Run with Docker
The easiest way to start the entire stack:
```bash
docker compose up --build
```

## 🔌 API Usage

### AI Service (Flask)
| Endpoint | Method | Payload | Description |
|----------|--------|---------|-------------|
| `/health` | GET | N/A | Service health status |
| `/describe` | POST | `{"issue": "text"}` | AI analysis of a security issue |

**Example Curl:**
```bash
curl -X POST http://localhost:5000/describe \
  -H "Content-Type: application/json" \
  -d '{"issue": "Ubuntu server missing OpenSSL patch CVE-2024-1234"}'
```

## 👥 Contributors
- **AI Developer 1**: [lisha-s](https://github.com/lisha-s)
- **Java Developer 2**: Sagar M D