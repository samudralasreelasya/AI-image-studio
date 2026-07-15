import streamlit as st
import requests
import random
from urllib.parse import quote

st.title("MY AI IMAGE GENERATOR")

st.sidebar.header("SETTINGS")

art_style = st.sidebar.selectbox(
    "Select desired Art Style",
    ["Photorealistic", "Anime", "Vintage Victorian", "Sketch", "3D Render"]
)

width = st.sidebar.slider("Image width", min_value=256, max_value=1024, value=768)
height = st.sidebar.slider("Image height", min_value=256, max_value=1024, value=768)

# Magic Enhance toggle
magic_enhance = st.sidebar.checkbox("✨ Enable Magic Enhance")

# Surprise Me prompt bank
surprise_prompts = [
    "An astronaut riding a horse on Mars",
    "A cyberpunk street food vendor in Tokyo",
    "A dragon made entirely of stained glass",
    "A treehouse city floating above the clouds",
    "A robot painting a self-portrait in a cozy studio"
]

user_prompt = st.text_input("Describe the image you want to generate")


def generate_image(prompt: str):
    """Builds the final prompt, calls the Pollinations API, and displays the result."""
    with st.spinner("Rendering the image"):
        full_prompt = f"{prompt}, make the art style: {art_style}"

        # Append boost words only if Magic Enhance is checked
        if magic_enhance:
            full_prompt += ", masterpiece, 8k resolution, highly detailed, trending on artstation, unreal engine 5 render"

        # URL-encode the prompt so spaces/commas don't break the URL
        encoded_prompt = quote(full_prompt)

        # Append width and height as query parameters
        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}"

        response = requests.get(url)

        if response.status_code == 200:
            st.success("Image Generated")
            st.image(response.content, caption=full_prompt)

            # Dynamic, correctly-extensioned filename
            st.download_button(
                "Download Image",
                data=response.content,
                file_name=f"{art_style}_image.png",
                mime="image/png"
            )
        else:
            st.error("API is not working")


col1, col2 = st.columns(2)

with col1:
    if st.button("Generate Image"):
        if user_prompt:
            generate_image(user_prompt)
        else:
            st.warning("Please enter a prompt first!")

with col2:
    if st.button("🎲 Surprise Me!"):
        random_prompt = random.choice(surprise_prompts)
        st.info(f"Surprise prompt: {random_prompt}")
        generate_image(random_prompt)
