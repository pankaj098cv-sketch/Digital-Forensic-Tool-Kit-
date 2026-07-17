import streamlit as st
from cryptography.fernet import Fernet, InvalidToken

# ==============================================================  
# ⚙️ PAGE CONFIGURATION  
# ==============================================================  
st.set_page_config(
    page_title="DFTK Cryptography Tool",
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
st.markdown('<h1 class="title">🔐 DFTK Cryptography Tool</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle"><b>Secure File Encryption & Decryption for Digital Forensics</b></p>', unsafe_allow_html=True)
st.markdown("---")

# ==============================================================  
# 🔑 FUNCTIONS  
# ==============================================================  
@st.cache_data
def generate_key():
    """Generate a unique Fernet key."""
    return Fernet.generate_key()

def encrypt_data(data, key):
    """Encrypt file data."""
    fernet = Fernet(key)
    return fernet.encrypt(data)

def decrypt_data(encrypted_data, key):
    """Decrypt file data."""
    fernet = Fernet(key)
    return fernet.decrypt(encrypted_data)

# ==============================================================  
# 🧩 SIDEBAR  
# ==============================================================  
st.sidebar.title("⚙️ Operations")
operation = st.sidebar.radio("Select Operation", ["Generate Key", "Encrypt File", "Decrypt File"])

# ==============================================================  
# 🗝️ KEY GENERATION  
# ==============================================================  
if operation == "Generate Key":
    st.header("🗝️ Generate Encryption Key")
    key_name = st.text_input("Enter Key File Name", "forensic.key")
    if st.button("Generate Key"):
        key = generate_key()
        st.success("✅ Key generated successfully!")
        st.download_button("⬇️ Download Key", key, file_name=key_name, mime="application/octet-stream")
        st.code(key.decode(), language="text")

# ==============================================================  
# 🔒 FILE ENCRYPTION  
# ==============================================================  
elif operation == "Encrypt File":
    st.header("🔒 Encrypt File")
    key_file = st.file_uploader("Upload Key File (.key)", type=["key"], key="encrypt_key")
    input_file = st.file_uploader("Select File to Encrypt", key="encrypt_file")

    if key_file and input_file:
        key = key_file.read()
        if len(key) != 44:
            st.error("❌ Invalid key! Please upload a valid DFTK-generated key.")
        else:
            data = input_file.read()
            if st.button("Encrypt"):
                encrypted_data = encrypt_data(data, key)
                encrypted_filename = f"encrypted_{input_file.name}.enc"
                st.success("✅ File encrypted successfully!")
                st.download_button("⬇️ Download Encrypted File", encrypted_data, file_name=encrypted_filename, mime="application/octet-stream")

# ==============================================================  
# 🔓 FILE DECRYPTION  
# ==============================================================  
elif operation == "Decrypt File":
    st.header("🔓 Decrypt File")
    key_file = st.file_uploader("Upload Key File (.key)", type=["key"], key="decrypt_key")
    encrypted_file = st.file_uploader("Select Encrypted File (.enc or .bin)", type=["enc", "bin"], key="decrypt_file")

    if key_file and encrypted_file:
        key = key_file.read()
        if len(key) != 44:
            st.error("❌ Invalid key! Please upload a valid DFTK-generated key.")
        else:
            encrypted_data = encrypted_file.read()
            if st.button("Decrypt"):
                try:
                    decrypted_data = decrypt_data(encrypted_data, key)

                    original_filename = encrypted_file.name
                    if original_filename.startswith("encrypted_"):
                        original_filename = original_filename[len("encrypted_"):]
                    if original_filename.endswith(".enc"):
                        original_filename = original_filename[:-4]

                    decrypted_filename = f"decrypted_{original_filename}"

                    st.success("✅ File decrypted successfully!")
                    st.download_button("⬇️ Download Decrypted File", decrypted_data, file_name=decrypted_filename, mime="application/octet-stream")

                except InvalidToken:
                    st.error("🔒 Decryption failed! Wrong key or tampered data.")
                except Exception as e:
                    st.error(f"⚠️ Error: {e}")

# ==============================================================  
# 📘 USER GUIDE  
# ==============================================================  
with st.expander("📘 User Guide"):
    st.markdown("""
    ### DFTK Cryptography Tool Guide

    **1️⃣ Generate Key**
    - Click **Generate Key**  
    - Download and store your `.key` file securely  

    **2️⃣ Encrypt File**
    - Upload your `.key` file  
    - Select the file you wish to encrypt  
    - Click **Encrypt** and download the output  

    **3️⃣ Decrypt File**
    - Upload the same `.key` file used during encryption  
    - Upload your `.enc` file  
    - Click **Decrypt** to retrieve the original file  

    ⚠️ **Important Notes**
    - Use only DFTK-generated keys.  
    - Never share your key file publicly.  
    - Encrypted files are tamper-proof and irreversible without the correct key.  
    """)

st.markdown("---")
st.caption("© 2025 DFTK Forensic Toolkit | File Cryptography Module v1.0 | Confidential Operations Only")
