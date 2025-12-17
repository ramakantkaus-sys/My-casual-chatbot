# Deployment Guide

You can host this chatbot on GitHub (for code storage) and a cloud platform (to run the app live).

## 1. Hosting Code on GitHub

> [!WARNING]
> **NEVER upload your `.env` file to GitHub.** It contains your API Key. I have created a `.gitignore` file to prevent this automatically.

1. **Initialize Git**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of Ramakant Bot"
   ```
2. **Create New Repo**: Go to GitHub.com, create a new repository.
3. **Push**: Follow the instructions to push your code.

## 2. Deploying Live (Cloud)

Since this is a Python backend, you cannot use Netlify or Vercel (static sites). You need a container platform.

### Option A: Render.com (Easiest / Free Tier)

1. Create account on [Render](https://render.com).
2. Click **New +** -> **Web Service**.
3. Connect your GitHub repository.
4. **Settings**:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port 10000`
5. **Environment Variables** (Advanced Settings):
   - Key: `OPENAI_API_KEY`
   - Value: `sk-proj-...` (Your actual key)
   - Key: `PYTHON_VERSION`
   - Value: `3.9.0` (Optional)
6. Click **Deploy**.

Render will give you a URL (e.g., `ramakant-bot.onrender.com`). You can share this!

### Option B: Railway.app

1. Go to [Railway.app](https://railway.app).
2. "Deploy a Repo" -> Select your GitHub repo.
3. Add Variables: `OPENAI_API_KEY`.
4. Railway usually auto-detects Python and runs it.

## 3. Running Locally
If you just want to run it on your own machine, you are already doing it!
- `uvicorn app.main:app --reload`
