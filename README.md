# CareerPilot AI
A local-first career guidance prototype for the Agents track. It extracts reference skills from a profile, compares six career roles, allocates study time, and adapts the plan based on self-reported progress.

## Run on Windows
Use Python 3.11. In the extracted folder, open a PowerShell terminal:
```
py -3.11 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m streamlit run app.py
```
Open http://localhost:8501. Existing environments with the dependencies can be reused. Optional AI mode requires Ollama running and `ollama pull qwen3:4b` (skip download if already installed). Keep AI disabled on an overheating laptop. No model weights are included.

## Architecture
Profile -> Python skill extraction -> role comparison -> remaining skills -> optional local LLM prioritization -> validated order -> time allocation -> roadmap -> user feedback -> replan. The LLM makes a bounded planning decision, not autonomous function calls; the Python controller executes tools. Default mode is deterministic, not LLM-powered. No external AI API. Learning links require internet and are search links, not verified individual courses.

## Demo
Enter Python, SQL, HTML, CSS, Machine Learning, Data Structures; choose Software Engineer, 30 days, 2 hours. Expect 37.5% initial match, 3 matched and 5 missing. Mark Git complete, set remaining days to 20, adapt roadmap. Git disappears from remaining plan. Download report. If hardware permits, enable local AI and generate again; inspect actual mode and activity.

## Limitations
Keyword matching is not a competency assessment; scanned PDFs need OCR (not included). Progress is session-only. Equal time allocation is a simple heuristic. AI mode is optional, bounded to one call with a client timeout; timeout does not guarantee server cancellation. Local AI can still generate heat. No live job-market data. Do not claim AI mode succeeded unless activity confirms it.

## Tests
`python -m unittest test_core.py` checks deterministic behavior and a mocked AI decision. Real Ollama and browser integration require local verification.
