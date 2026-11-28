# AI Network Troubleshooting Assistant

Reconstructed portfolio lab; not original employer or university code. Use only authorized lab devices.

## macOS setup
```sh
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull nomic-embed-text
streamlit run app.py
```
Open Ollama first. Paste `sample_logs/ospf.txt` into the UI. Expected: MTU mismatch hypothesis and read-only OSPF checks. Notes are original examples; add your own authorized vendor documentation as text files. Optional device collection: `python device_connector.py HOST USER cisco_ios` (trusted SSH host key required). No real device needed for the sample. Embeddings are rebuilt each analysis. Model output is not guaranteed correct.

## Validation status
M1 runtime and live device testing pending. Record actual test results, not expected results.
