#pip install python-dotenv
#pip install langchain-openai
#pip install streamlit

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI

chat_model = ChatOpenAI(model="gpt-4o-mini")

st.title("인공지능 시인")
subject = st.text_input("시의 주제를 입력하세요")

if st.button("시 작성"):
    with st.spinner("시를 쓰는 중..."):
        result = chat_model.invoke(subject + "에 대한 시를 써줘")
        st.write(result.content)