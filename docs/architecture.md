# Architecture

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

Local RAG and read-only collection implemented; vendor documentation corpus and M1 runtime validation pending.
