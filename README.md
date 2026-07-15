#🎨 AI Image Studio

A Streamlit app for creating AI images based on text prompts created for **MirAI School of Technology Virtual Summer Internship 2026 - AI Builder Track**.

## Features

- **Custom Prompts** — input any text prompt to create image
- **Art Style Selector** — select from available art styles: Photorealistic, Anime, Vintage Victorian, Sketch, or 3D Render
- **Dimensions Controls** — two sliders that allow changing dimensions of the generated image
- **✨ Magic Enhance** — switch that automatically adds keywords to the prompt (masterpiece, 8k, highly detailed, etc.)
- **🎲 Surprise Me!** — generates an image from random creative prompt if you can't think of any
- **Download Button** — downloads the generated image locally as `.png` file

## Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [Requests](https://docs.python-requests.org/) — API requests
- [Pollinations AI](https://pollinations.ai/) — free text-to-image generation API (no API key needed)

## Project Structure
image-studio/
├── app.py             # Main Streamlit application
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
## Running Locally / in Codespaces

1. Clone this repository (or open it in GitHub Codespaces)
2. Install dependencies:
```bash
   pip install -r requirements.txt
```
3. Run the app:
```bash
   streamlit run app.py
```
4. Access the app on your web browser from the local URL given by Streamlit

## Working of App

1. Provide your own prompt for creating the image or press **Surprise Me!** to get a random creative prompt
2. Select an art style along with width & height using the sliders in the side bar
3. (optional) Check the option for **Magic Enhance** for automatic quality enhancement of your prompt
4. Press **Generate Image** button which triggers the API from Pollinations AI and display the result
5. Press **Download Image** to download the created image to your computer

## Author

Samudrala Sreelasya — B.Tech CSE Student
MirAI School of Technology — AI Builder Track, Summer 2026
