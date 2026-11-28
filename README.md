# AI Network Troubleshooting Assistant

Reconstructed educational portfolio project; not original employer or university code.

## Architecture

```mermaid
flowchart TD
 U[Engineer] --> S[Streamlit UI]
 S --> R[Python RAG]
 N[Original technical notes] --> E[Ollama embeddings]
 R --> E
 E --> C[ChromaDB ephemeral index]
 C --> R
 R --> L[Llama 3.2 local inference]
 L --> S
 D[Authorized Cisco or Juniper lab] --> M[Netmiko read-only collector]
 M -. manual sanitized copy .-> S
```

## Quick start

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull nomic-embed-text
streamlit run app.py
```

## Engineering documentation

- [Architecture](docs/architecture.md)
- [Detailed deployment guide](docs/deployment.md)
- [Validation and troubleshooting](docs/validation.md)

## Implementation status

Local RAG and read-only collection implemented; vendor documentation corpus and M1 runtime validation pending.

Use only authorized lab environments. No production or measured performance claims.
