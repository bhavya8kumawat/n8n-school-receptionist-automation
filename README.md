# n8n School Receptionist

An AI receptionist for a school in Jaipur, built with [n8n](https://n8n.io) and Google Gemini. Parents ask a question (by voice through Retell AI, or by any HTTP client), and the workflow answers in Hindi, English or Hinglish using the school's own knowledge base: fees, admissions, required documents, timings, transport and facilities.

## How it works

```
POST /webhook/school-receptionist  { "question": "..." }
        │  (header auth: X-API-Key)
        ▼
Get row(s)  ── reads every row of the school_knowledge_full data table
        ▼
Aggregate   ── packs the rows into one school_data field
        ▼
Basic LLM Chain + Google Gemini  ── answers as a polite school receptionist,
        │                            never inventing fees or seats
        ▼
Respond to Webhook  ── returns the answer
```

## What's in this repo

| Path | What it is |
|---|---|
| `workflows/ai-receptionist.json` | The main workflow (Webhook → data table → Gemini → reply) |
| `workflows/student-enquiry-automation.json` | A simpler workflow that looks up a student by `student_id` |
| `data/school_knowledge_demo.csv` | Demo school knowledge base (category, question, answer) |
| `gateway/school_gateway.py` | Small Python proxy on port 8787 that forwards requests with the API key to n8n |

## Run it again on my PC

1. Open **Docker Desktop** and wait until it says it's running.
2. Double-click `start-n8n.cmd`. It starts the `n8n` container and opens http://localhost:5678.
3. Sign in to n8n. Open **ai receptionist**; it is already set to Active.
4. Test it from PowerShell (use the key from the *Header Auth account* credential):
   ```
   Invoke-RestMethod -Method Post -Uri http://localhost:5678/webhook/school-receptionist -Headers @{ "X-API-Key" = "<your key>" } -ContentType "application/json" -Body '{"question":"Class 1 ki fees kitni hai?"}'
   ```
5. Optional, for Retell AI: run `python gateway\school_gateway.py` to expose the same webhook on port 8787.

## Run it yourself (fresh setup)

1. Start n8n in Docker:
   ```
   docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
   ```
2. Open http://localhost:5678, create a data table `school_knowledge_full` and import `data/school_knowledge_demo.csv` into it.
3. Import `workflows/ai-receptionist.json` (Workflows → Import from file).
4. Add your own credentials: a **Google Gemini (PaLM) API** key on the Gemini node, and a **Header Auth** credential (`X-API-Key`) on the Webhook. Pick the data table again in the *Get row(s)* node.
5. Activate the workflow and test it:
   ```
   curl -X POST http://localhost:5678/webhook/school-receptionist -H "Content-Type: application/json" -H "X-API-Key: <your key>" -d "{\"question\": \"Class 1 ki fees kitni hai?\"}"
   ```

No API keys or credentials are stored in this repo; credential and data table IDs are blank and must be set after import.

## Tech

n8n · Google Gemini · n8n Data Tables · Docker · Python (gateway) · Retell AI (voice)
