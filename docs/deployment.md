# Deployment guide

Install Python 3.11 and Ollama on macOS. Start Ollama, create a virtual environment, install requirements, pull both models and launch Streamlit. Open http://localhost:8501. Paste sample_logs/ospf.txt. For SSH collection, verify the device host key out of band before adding it to known_hosts; run device_connector.py with host, username and platform. Never paste secrets.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull nomic-embed-text
streamlit run app.py
```

Record OS, dependency versions and actual results. Run one VM lab at a time on the M1 16 GB Mac.
