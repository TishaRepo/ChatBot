import streamlit as st
import requests

st.set_page_config(page_title="AI Recipe Assistant", page_icon="🍳")

st.title("🍳 AI Recipe Assistant")
st.markdown("Enter the ingredients you have, and I'll suggest a delicious recipe!")

# Backend URL
API_URL = "http://localhost:8000/recipe"

# Sidebar for instructions
with st.sidebar:
    st.header("How to use")
    st.write("1. Enter ingredients separated by commas.")
    st.write("2. Click 'Get Recipe'.")
    st.write("3. Enjoy your meal!")

# Main interface
ingredients = st.text_input("What's in your fridge?", placeholder="e.g., Egg, Onions, Spinach")

if st.button("Get Recipe"):
    if ingredients:
        with st.spinner("🍳 Cooking up a recipe for you..."):
            try:
                response = requests.post(API_URL, json={"ingredients": ingredients})
                if response.status_code == 200:
                    recipe_content = response.json().get("recipe")
                    st.subheader("Your Recipe:")
                    st.markdown(recipe_content)
                else:
                    st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the backend server.")
                st.info("💡 **Checklist to fix this:**\n"
                        "1. Ensure **FastAPI** is running (`python backend/main.py`)\n"
                        "2. Ensure **Ollama** is installed and running (`ollama serve`)\n"
                        "3. If you don't have a GPU, follow the **CPU-Only Alternative** in the README.")
    else:
        st.warning("Please enter some ingredients first!")

# Footer
st.markdown("---")
st.caption("Powered by Llama-3.2, Unsloth, Ollama, and FastAPI")
