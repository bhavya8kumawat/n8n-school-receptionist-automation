@echo off
REM Starts the n8n container (Docker Desktop must be running) and opens n8n.
docker start n8n >nul 2>&1 || docker run -d --name n8n --restart unless-stopped -p 127.0.0.1:5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
timeout /t 5 >nul
start "" http://localhost:5678
