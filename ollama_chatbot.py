import streamlit as st 
import ollama  
st.title("Ollama Chatbot")
prompt = st.text_input("Enter your message:")
if st.button("Ask any query"):
    response = ollama.chat(model = "codellama",
                      messages = [{"role": "system", "content": "you are a helpful assistant."},
                                  {"role": "user", "content": prompt}])
    st.write(response["message"]["content"])