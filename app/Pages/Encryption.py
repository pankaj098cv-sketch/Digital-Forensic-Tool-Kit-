import streamlit as st
from cryptography.fernet import Fernet, InvalidToken

# ==============================================================
# ⚙️ PAGE CONFIGURATION
# ==============================================================
st.set_page_config(
    page_title="DFTK Text Encryption Tool",
    layout="wide",
    page_icon="🔐",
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
    }
    .stMarkdown button {
        transition: all 0.3s ease-in-out;
        font-weight: 600;
        box-shadow: 0px 0px 12px rgba(0, 255, 255, 0.3);
    }
    .stMarkdown button:hover {
        transform: scale(1.05);
        box-shadow: 0px 0px 20px rgba(0, 255, 255, 0.5);
    }
    hr {
        border: 1px solid rgba(88, 166, 255, 0.3);
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================
# 🧠 HEADER SECTION
# ==============================================================
st.markdown('<h1 class="title">🔐 DFTK Text Encryption/Decryption</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle"><b>Secure Your Text Data with DFTK Cryptographic Standards</b></p>', unsafe_allow_html=True)

st.markdown("---")

# ==============================================================
# 🔑 FUNCTIONS
# ==============================================================
@st.cache_data
def generate_key():
    """Generate a unique Fernet key."""
    return Fernet.generate_key()

def encrypt_text(plain_text, key):
    """Encrypt text using Fernet symmetric encryption."""
    fernet = Fernet(key)
    return fernet.encrypt(plain_text.encode())

def decrypt_text(cipher_text, key):
    """Decrypt text using the same Fernet key."""
    fernet = Fernet(key)
    return fernet.decrypt(cipher_text).decode()

# ==============================================================
# 🧩 SIDEBAR OPERATIONS
# ==============================================================
operation = st.sidebar.radio("Select Operation", ["Generate Key", "Encrypt Text", "Decrypt Text"])

# ==============================================================
# 🔐 KEY GENERATION
# ==============================================================
if operation == "Generate Key":
    st.header("🗝️ Generate Encryption Key")
    key_name = st.text_input("Enter Key File Name", "dftk_text.key")

    if st.button("Generate Key"):
        key = generate_key()
        st.success("✅ Key generated successfully!")
        st.download_button("⬇️ Download Key", key, file_name=key_name, mime="application/octet-stream")
        st.code(key.decode(), language="text")

# ==============================================================
# ✉️ TEXT ENCRYPTION
# ==============================================================
elif operation == "Encrypt Text":
    st.header("🔒 Encrypt Text")

    key_file = st.file_uploader("Upload Key File (.key)", type=["key"])
    plain_text = st.text_area("Enter Text to Encrypt")

    if key_file and plain_text:
        key = key_file.read()
        if len(key) != 44:
            st.error("❌ Invalid key! Please upload a valid DFTK-generated key.")
        else:
            if st.button("Encrypt"):
                encrypted_text = encrypt_text(plain_text, key)
                st.success("✅ Text encrypted successfully!")
                st.text_area("Encrypted Output", encrypted_text.decode(), height=150)
                st.download_button(
                    "⬇️ Download Encrypted Text", 
                    encrypted_text, 
                    file_name="encrypted_message.txt", 
                    mime="text/plain"
                )

# ==============================================================
# 🔓 TEXT DECRYPTION
# ==============================================================
elif operation == "Decrypt Text":
    st.header("🔓 Decrypt Text")

    key_file = st.file_uploader("Upload Key File (.key)", type=["key"])
    cipher_text_input = st.text_area("Paste Encrypted Text")

    if key_file and cipher_text_input:
        key = key_file.read()
        if len(key) != 44:
            st.error("❌ Invalid key! Please upload a valid DFTK-generated key.")
        else:
            if st.button("Decrypt"):
                try:
                    decrypted_text = decrypt_text(cipher_text_input.encode(), key)
                    st.success("✅ Text decrypted successfully!")
                    st.text_area("Decrypted Output", decrypted_text, height=150)
                except InvalidToken:
                    st.error("🔒 Decryption failed! Wrong key or tampered data.")
                except Exception as e:
                    st.error(f"⚠️ Error: {e}")

# ==============================================================
# 📘 USER GUIDE
# ==============================================================
with st.expander("📘 User Guide"):
    st.markdown("""
    ### How to Use the DFTK Text Encryption Tool

    **1️⃣ Generate Key**
    - Click **Generate Key**
    - Download and store your `.key` file securely  

    **2️⃣ Encrypt Text**
    - Upload the `.key` file generated above  
    - Type or paste your text message  
    - Click **Encrypt** and download or copy the result  

    **3️⃣ Decrypt Text**
    - Upload the **same key file** used for encryption  
    - Paste the encrypted text  
    - Click **Decrypt** to reveal your original message  

    ⚠️ **Important:**  
    - Only text encrypted via this DFTK tool can be decrypted here.  
    - The key must be the same used during encryption.  
    - Never share keys publicly.
    """)

st.markdown("---")
st.caption("© 2025 DFTK Forensic Toolkit | Text Cryptographic Operations v1.0 | Confidential Use Only")
