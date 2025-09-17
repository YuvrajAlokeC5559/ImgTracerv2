import streamlit as st
import streamlit.components.v1 as components
from PIL import Image
import base64
import io

st.set_page_config(page_title="Diagram Tracer", layout="wide")
st.title("📐 Diagram Tracer & Editor")

uploaded_file = st.file_uploader("📤 Upload Background Diagram (PNG/JPEG)", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    width, height = image.size
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_b64 = base64.b64encode(buffered.getvalue()).decode()

    # Build FabricJS init JSON
    json_init = {
        "version": "5.2.4",
        "objects": [],
        "backgroundImage": f"data:image/png;base64,{img_b64}",
        "width": width,
        "height": height
    }

    encoded_json = base64.b64encode(
        str(json_init).replace("'", '"').encode()
    ).decode()

    with open("editor.html", "r", encoding="utf-8") as f:
        html = f.read().replace("__INJECT_JSON__", encoded_json)

    components.html(html, height=height + 150, scrolling=True)

else:
    st.info("👆 Upload a diagram image to begin.")
