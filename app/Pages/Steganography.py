import streamlit as st
from PIL import Image
import struct
import io

# ==============================================================  
# ⚙️ PAGE CONFIGURATION  
# ==============================================================  
st.set_page_config(
    page_title="DFTK Steganography Tool",
    layout="wide",
    page_icon="🧩",
)

# ==============================================================  
# 🎨 CYBER THEME STYLING  
# ==============================================================  
st.markdown("""
    <style>
    body {
        background-color: #0d1117;
        color: #e6edf3;
        font-family: 'Segoe UI', sans-serif;
    }
    .title {
        text-align: center;
        color: #58a6ff;
        text-shadow: 0 0 20px rgba(88, 166, 255, 0.6);
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #8b949e;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .stButton button {
        background-color: #238636 !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        box-shadow: 0px 0px 12px rgba(88, 166, 255, 0.3);
        transition: all 0.3s ease-in-out;
    }
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0px 0px 18px rgba(88, 166, 255, 0.5);
    }
    hr {
        border: 1px solid rgba(88, 166, 255, 0.3);
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================  
# 🧠 HEADER SECTION  
# ==============================================================  
st.markdown('<h1 class="title">🧩 DFTK Steganography Tool</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle"><b>Hide & Reveal Messages Securely Inside Digital Images</b></p>', unsafe_allow_html=True)
st.markdown("---")

# ==============================================================  
# 🔑 CORE FUNCTIONS  
# ==============================================================  
def encode_image(image, message):
    img = image.convert('RGB')
    pixels = list(img.getdata())
    width, height = img.size
    
    message_bytes = message.encode('utf-8')
    message_len = len(message_bytes)
    header = struct.pack('>I', message_len)
    header_bits = ''.join(format(byte, '08b') for byte in header)
    message_bits = ''.join(format(byte, '08b') for byte in message_bytes)
    all_bits = header_bits + message_bits
    
    required_bits = len(all_bits)
    available_bits = len(pixels) * 3
    if required_bits > available_bits:
        raise ValueError("Message too long for the image")
    
    new_pixels = []
    bit_index = 0
    for pixel in pixels:
        r, g, b = pixel
        if bit_index < required_bits:
            r = (r & 0xFE) | int(all_bits[bit_index])
            bit_index += 1
        if bit_index < required_bits:
            g = (g & 0xFE) | int(all_bits[bit_index])
            bit_index += 1
        if bit_index < required_bits:
            b = (b & 0xFE) | int(all_bits[bit_index])
            bit_index += 1
        new_pixels.append((r, g, b))
    
    encoded_img = Image.new('RGB', (width, height))
    encoded_img.putdata(new_pixels)
    output = io.BytesIO()
    encoded_img.save(output, format='PNG')
    return output.getvalue()

def decode_image(image):
    img = image.convert('RGB')
    pixels = list(img.getdata())
    bit_stream = []
    for r, g, b in pixels:
        bit_stream.append(r & 1)
        bit_stream.append(g & 1)
        bit_stream.append(b & 1)
    
    bit_string = ''.join(str(bit) for bit in bit_stream)
    if len(bit_string) < 32:
        raise ValueError("Invalid image format")
    header_bits = bit_string[:32]
    
    header_bytes = [int(header_bits[i*8:(i+1)*8], 2) for i in range(4)]
    message_len = struct.unpack('>I', bytes(header_bytes))[0]
    
    start_idx = 32
    end_idx = start_idx + message_len * 8
    if end_idx > len(bit_string):
        raise ValueError("Message corrupted or incomplete")
    
    message_bits = bit_string[start_idx:end_idx]
    message_bytes = bytearray()
    for i in range(0, len(message_bits), 8):
        byte_bits = message_bits[i:i+8]
        message_bytes.append(int(byte_bits, 2))
    
    return message_bytes.decode('utf-8', errors='replace')

# ==============================================================  
# 🧩 OPERATION SELECTION  
# ==============================================================  
operation = st.sidebar.radio("Select Operation", ["Encode Message", "Decode Message"])

# ==============================================================  
# 🧠 ENCODE SECTION  
# ==============================================================  
if operation == "Encode Message":
    st.header("🧠 Encode Hidden Message")
    uploaded_image = st.file_uploader("Upload a Carrier Image (PNG)", type=["png"])
    message = st.text_area("Enter the message to hide")

    if st.button("🔐 Encode and Download"):
        if uploaded_image and message:
            image = Image.open(uploaded_image)
            try:
                encoded_image = encode_image(image, message)
                st.success("✅ Message encoded successfully!")
                st.download_button("⬇️ Download Encoded Image", encoded_image, file_name="encoded_image.png", mime="image/png")
            except ValueError as e:
                st.error(f"⚠️ Error: {e}")
        else:
            st.warning("Please upload an image and enter a message before encoding.")

# ==============================================================  
# 🔍 DECODE SECTION  
# ==============================================================  
elif operation == "Decode Message":
    st.header("🔍 Decode Hidden Message")
    uploaded_image = st.file_uploader("Upload an Encoded Image (PNG)", type=["png"])

    if st.button("🔎 Decode Message"):
        if uploaded_image:
            image = Image.open(uploaded_image)
            try:
                decoded_message = decode_image(image)
                st.success("✅ Message decoded successfully!")
                st.text_area("Decoded Message", decoded_message, height=200, disabled=True)
            except ValueError as e:
                st.error(f"⚠️ Error: {e}")
        else:
            st.warning("Please upload an encoded PNG image.")

# ==============================================================  
# 📘 USER GUIDE  
# ==============================================================  
with st.expander("📘 User Guide"):
    st.markdown("""
    ### DFTK Steganography Tool Guide

    **1️⃣ Encode Message**
    - Upload a clean `.png` image (carrier)
    - Type the secret message
    - Click **Encode and Download**
    - Save your encoded image safely  

    **2️⃣ Decode Message**
    - Upload the encoded `.png` image
    - Click **Decode Message**
    - Retrieve the hidden text instantly  

    ⚠️ **Important Notes**
    - Only `.png` files are supported for precision  
    - The hidden message should be within image capacity  
    - Avoid compressing or re-saving encoded images (can destroy data)  
    """)

st.markdown("---")
st.caption("© 2025 DFTK Forensic Toolkit | Image Steganography Module v1.0 | Confidential Operations Only")
