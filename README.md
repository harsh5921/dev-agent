# 🧠 AI Developer Assistant — Backend

This is the backend of the **AI-Powered Developer Assistant** — an agent that can take your coding tasks, break them into steps, generate Python code, run and sandbox the execution using Docker, evaluate results, and retry with fixes if needed.

---

## ✨ Features

- 🔍 Task Planner: Breaks down user prompt into steps
- 🧠 Code Generator: Uses LLM (Gemini API) to generate Python code
- 🐳 Docker Sandbox: Executes code safely inside a Docker container
- ✅ Evaluator: Checks execution results and decides if retry is needed
- 🔁 Auto Debugger: Regenerates code with fixes and explanations
- 🧪 Pytest-based Unit Tests for core components
- 📦 Dockerized backend for easy deployment
- 🌐 FastAPI REST endpoints with CORS enabled

---

## 📁 Folder Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI entrypoint
│   ├── task.py              # Task router
│   ├── llm.py               # LLM wrapper (Gemini)
│   ├── io.py                # File I/O helper
│   └── security.py          # Code sanitizer
│
├── core/
│   ├── planner.py
│   ├── codegen.py
│   ├── executor.py
│   └── evaluator.py
│
├── tests/                   # ✅ Unit test cases
│   ├── test_codegen.py
│   ├── test_executor.py
│   └── test_evaluator.py
│
├── Dockerfile               # Production-ready image
├── requirements.txt
└── README.md
```

---

## 🚀 API Endpoints

### `POST /run-task`

**Request:**
```json
{
  "prompt": "Write a Python script to calculate factorial recursively"
}
```

**Response:**
```json
{
  "task_id": "9df5...",
  "plan": "...",
  "code": "...",
  "output": "...",
  "evaluation": "✅ Code ran successfully and produced output.",
  "bug_explanation": null
}
```

---

## 🧪 Running Tests

Run all unit tests with:

```bash
pytest tests/
```

To see output:

```bash
pytest -s -v
```

---

## 🐳 Docker Setup

### Build the image:

```bash
docker build -t dev-assistant-backend .
```

### Run the container:

```bash
docker run -p 8000:8000 dev-assistant-backend
```

Then visit: `http://localhost:8000/docs` for Swagger UI.

> Note: Docker must also be installed for sandboxed code execution.

---

## 🌐 Deployment

This backend is deployable on platforms like:

- 🟣 [Render](https://render.com)
- 🔵 [Railway](https://railway.app)
- ⚙️ Or self-hosted with Docker

---

## 🖼️ Screenshots (optional)

> Add here:
- Swagger UI screenshot
- Task prompt → Plan → Code → Output flow

---

## 📌 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_google_gemini_api_key
```

---

## ✅ Checklist Status

| Checklist Item                      | Status   |
|-------------------------------------|----------|
| Clean, modular code                 | ✅ Done  |
| README with full details            | ✅ Done  |
| Deployed version                    | 🚧 Pending |
| GitHub with organized commits       | ✅ Ongoing |
| Unit tests included                 | ✅ Done  |
| Dockerized backend                  | ✅ Done  |

---

## 👨‍💻 Author

Made with ❤️ by Harshit Singh