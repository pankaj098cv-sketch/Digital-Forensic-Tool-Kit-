import streamlit as st

# ==============================================================
# ⚙️ PAGE CONFIGURATION
# ==============================================================
st.set_page_config(
    page_title="DIGITAL FORENSIC TOOLKIT:Crypto-Stego Tool",
    layout="wide",
    page_icon="🔐",
)

# ==============================================================
# 🎨 CUSTOM CYBER THEME STYLING
# ==============================================================
st.markdown("""
    <style>
    /* Overall background and text */
    body {
        background-color: #0d1117;
        color: #e6edf3;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Center main title */
    .title {
        text-align: center;
        color: #58a6ff;
        text-shadow: 0 0 20px rgba(88, 166, 255, 0.6);
        margin-bottom: 0.5rem;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #8b949e;
        font-size: 1.1rem;
    }

    /* Section headers */
    h2, h3, h4 {
        color: #39d353 !important;
        text-shadow: 0 0 8px rgba(57, 211, 83, 0.3);
    }

    /* Buttons */
    .stMarkdown button {
        transition: all 0.3s ease-in-out;
        font-weight: 600;
        box-shadow: 0px 0px 12px rgba(0, 255, 255, 0.3);
    }

    .stMarkdown button:hover {
        transform: scale(1.05);
        box-shadow: 0px 0px 20px rgba(0, 255, 255, 0.5);
    }

    /* Divider line */
    hr {
        border: 1px solid rgba(88, 166, 255, 0.3);
    }

    /* Footer */
    footer, .stCaption {
        color: #8b949e !important;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================
# 🧠 HEADER SECTION
# ==============================================================
st.markdown('<h1 class="title">🔐 Digital Forensic Toolkit:Crypto-Stego Tool</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle"><b>Secure Digital Forensics Toolkit for Cryptographic Operations & Steganographic Analysis</b></p>', unsafe_allow_html=True)

st.markdown("""
> A unified forensic platform designed to **secure, conceal, and reveal** information across digital assets.
""")

st.markdown("---")

# ==============================================================
# 🔐 Encryption MODULE SECTION
# ==============================================================
st.subheader("🔐 Encryption Module")
st.markdown("""
### Secure Text Encryption & Decryption

### **Features:**
- 🗝️ RSA encryption with Fernet keys  
- 🔄 Batch file and text processing capability  
- ⚡ On-demand key generation  
- 🛡️ Tamper-proof encrypted outputs  

### **Use Cases:**
- Securing case evidence packages  
- Protecting investigation documents  
- Encrypting forensic audit reports  
- Ensuring confidential data exchange  
""")

# Cyber-themed button for Crypto page
st.markdown("""
<a href="/Encryption" target="_self">
    <button style="
        background-color:#00C853;
        color:white;
        border:none;
        padding:12px 30px;
        border-radius:10px;
        font-size:16px;
        cursor:pointer;
        font-weight:600;
        box-shadow:0px 0px 20px rgba(10,132,255,0.5);
    ">
        🚀 Open Encryption Module
    </button>
</a>
""", unsafe_allow_html=True)

st.markdown("---")
# ==============================================================
# 🔐 CRYPTOGRAPHIC MODULE SECTION
# ==============================================================
st.subheader("🔐 Cryptographic Module")
st.markdown("""
### Secure File Encryption & Decryption

**Features:**
- 🗝️ AES-128 bit encryption with Fernet keys  
- 🔄 Batch file processing capability  
- ⚡ On-demand key generation  
- 🛡️ Tamper-proof encrypted outputs  

**Use Cases:**
- Securing case evidence packages  
- Protecting investigation documents  
- Encrypting forensic audit reports  
""")

# Cyber-themed button for Crypto page
st.markdown("""
<a href="/Cryptography" target="_self">
    <button style="
        background-color:#0A84FF;
        color:white;
        border:none;
        padding:12px 30px;
        border-radius:10px;
        font-size:16px;
        cursor:pointer;
        font-weight:600;
        box-shadow:0px 0px 20px rgba(10,132,255,0.5);
    ">
        🚀 Open Cryptography Module
    </button>
</a>
""", unsafe_allow_html=True)

st.markdown("---")



# ==============================================================
# 🖼️ STEGANOGRAPHY MODULE SECTION
# ==============================================================
st.subheader("🖼️ Steganography Module")
st.markdown("""
### Covert Message Embedding & Extraction

**Features:**
- 📸 PNG image carrier support  
- 🔍 Least Significant Bit (LSB) encoding  
- 📝 Text message obfuscation  
- 🔎 Hidden message detection  

**Use Cases:**
- Secure investigator communications  
- Metadata concealment  
- Covert documentation  
""")

# Cyber-themed button for Stego page
st.markdown("""
<a href="/Steganography" target="_self">
    <button style="
        background-color:#00C853;
        color:white;
        border:none;
        padding:12px 30px;
        border-radius:10px;
        font-size:16px;
        cursor:pointer;
        font-weight:600;
        box-shadow:0px 0px 20px rgba(0,200,83,0.5);
    ">
        🧩 Open Steganography Module
    </button>
</a>
""", unsafe_allow_html=True)

st.markdown("---")

# ==============================================================
# 📄 FOOTER
# ==============================================================
st.caption("© 2025 DFTK Forensic Toolkit | Crypto-Stego Module v1.0 | Confidential Operations Only")
