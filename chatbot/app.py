import streamlit as st
import requests

# Hugging Face API Details
ACCESS_TOKEN = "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"  # Replace with your token
API_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3-8B-Instruct"
HEADERS = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

# Function to get response from LLaMA 3 model
def getLLamaResponse(input_text, no_words, blog_style):
    prompt = f"Write a blog for {blog_style} job profile on the topic '{input_text}' within {no_words} words."

    payload = {"inputs": prompt}
    response = requests.post(API_URL, headers=HEADERS, json=payload)

    if response.status_code == 200:
        return response.json()[0]['generated_text']
    else:
        return f"Error {response.status_code}: {response.text}"

# Streamlit UI
st.set_page_config(page_title="Generate Blogs", page_icon='🤖', layout='centered', initial_sidebar_state='collapsed')

st.header("Generate Blogs with AI 🤖")

input_text = st.text_input("Enter the Blog Topic in Brief")

# Creating two more columns for additional fields
col1, col2 = st.columns([5, 5])

with col1:
    no_words = st.text_input('Number of words')  # Choose word count
with col2:
    blog_style = st.selectbox('Blog Target Audience', ('Researchers', 'Data Scientists', "General"), index=0)

# Button to start generation process
submit = st.button("Generate the content")

# Display the response
if submit:
    response = getLLamaResponse(input_text, no_words, blog_style)
    st.write(response)