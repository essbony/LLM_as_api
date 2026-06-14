import requests
import streamlit as st

# ================== Fonction Générale ==================


def get_response(url: str, text_input: str):
# url="http://localhost:8000/essay/invoke"
    payload = {"input":{"topic": text_input}    
        }
    response = requests.post(url, json=payload)
    return response.json()['output']['content']



# ================== Streamlit ==================


st.title("LANGCHAIN Demo with GROQ API")

input_text = st.text_input("Rédiger un essai ")
input_text1 = st.text_input("Écrire un poème ")

if input_text:
    st.subheader("📝 Essai")
    with st.spinner("Génération de l'essai..."):
        result = get_response("http://localhost:8000/essay/invoke", input_text)
        st.write(result)

if input_text1:
    st.subheader("🎨 Poème")
    with st.spinner("Génération du poème..."):
        result = get_response("http://localhost:8000/poem/invoke", input_text1)
        st.write(result)