@echo off
REM Startet das Dashboard. Im Heimnetz erreichbar unter http://<PC-IP>:8501
REM (ggf. Port 8501 in der Windows-Firewall freigeben)
cd /d "%~dp0"
if not exist .venv (
    python -m venv .venv
    call .venv\Scripts\activate
    pip install -r requirements.txt
) else (
    call .venv\Scripts\activate
)
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
