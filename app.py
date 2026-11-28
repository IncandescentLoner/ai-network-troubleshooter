import streamlit as st
from rag import analyze
st.title('Network troubleshooting assistant')
log=st.text_area('Paste sanitized lab logs',max_chars=12000)
if st.button('Analyze') and log.strip():
    try:
        answer,sources=analyze(log);st.write(answer);st.caption('Retrieved: '+', '.join(sources))
    except Exception as e: st.error(str(e))
st.caption('AI suggestions require engineer verification. No configuration changes are executed.')
