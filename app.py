import streamlit as st
from genreator import gen_ans
st.title("PDF Question Answering App")
history = []
if 'history' not in st.session_state:
    st.session_state.history = history
#display previous conversation history
for msg in st.session_state.history:
    with st.chat_message(msg['role']):
        st.write(msg['content'])
with st.chat_message("user"):
    question = st.chat_input("Enter your question")
    if question:
        st.write(question)
    st.session_state.history.append({'role': "user", 'content': question})   
if question:
    with st.spinner("Generating answer..."):
        generated_answer = gen_ans(question,history=st.session_state.history)
        st.session_state.history.append({'role': "assistant", 'content': generated_answer})
    #with st.chat_message("assistant"):
    #    st.write(generated_answer)