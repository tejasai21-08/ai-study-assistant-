import streamlit as st
import requests
from google import genai
from google.genai import types

st.set_page_config(page_title="Brutal UI/UX Roaster", page_icon="🔥", layout="wide")

st.title("🔥 Brutal AI Website UI/UX Roaster")
st.write("Paste any website URL below. AI will screenshot it and brutally critique the design.")

with st.sidebar:
    st.header("🔑 Setup")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    st.markdown("Get a free key from **https://google.com**")

url = st.text_input("Website URL (include https://)", placeholder="https://wikipedia.org")

if st.button("Roast This Website 🔥", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API Key in the left sidebar first!")
    elif not url.startswith("http"):
        st.error("Please enter a valid URL starting with http:// or https://")
    else:
        with st.spinner("Capturing live website screenshot & warming up the roast..."):
            try:
                endpoint = "https://" + "api." + "microlink.io"
                res = requests.get(
                    endpoint,
                    params={"url": url, "screenshot": "true", "meta": "false"},
                    timeout=30,
                ).json()
                img_url = res["data"]["screenshot"]["url"]
                img_bytes = requests.get(img_url, timeout=30).content

                client = genai.Client(api_key=api_key)
                prompt = """
                You are a brutally honest, sarcastic, world-class UI/UX designer.
                Look at this website screenshot and roast it. Provide:
                1. **Brutal Score:** (X/10)
                2. **The Roast:** 3-4 funny, savage observations about layout, colors, fonts, or clutter.
                3. **3 Actionable Fixes:** Concrete, helpful improvements to make it look 10x better.
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        types.Part.from_bytes(data=img_bytes, mime_type="image/png"),
                        prompt,
                    ],
                )

                col1, col2 = st.columns([1, 1])
                with col1:
                    st.subheader("📸 Live Screenshot")
                    st.image(img_bytes, use_container_width=True)
                with col2:
                    st.subheader("💀 The Verdict")
                    st.markdown(response.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
