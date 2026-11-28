# Validation and troubleshooting

Expected checks only; no measured results claimed.

| Scenario | Expected evidence | Verification |
|---|---|---|
| OSPF EXSTART | Compare MTU, area and timers | show ip ospf neighbor / show ospf neighbor |
| DNS timeout | Compare IP and name reachability | show hosts / show configuration system name-server |
| Interface CRC | Compare counter deltas and physical link | show interfaces / show interfaces extensive |

## Troubleshooting

Check ollama list and curl http://127.0.0.1:11434/api/tags. If embeddings fail, verify nomic-embed-text is installed. If SSH fails, check reachability, trusted host key and credentials. Treat retrieved notes and model output as untrusted; never execute suggested changes automatically.

## Evidence template

- Date and environment:
- Software versions:
- Command and actual output:
- Pass/fail and reason:
- Remediation and retest:
