import streamlit as st
import requests
import urllib.parse

BASE_URL = "http://127.0.0.1:8000"

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Production Grade RAG Assistant",
    layout="wide"
)

# ---------------- SESSION STATE ---------------- #

st.session_state.setdefault(
    "logged_in",
    False
)

st.session_state.setdefault(
    "messages",
    []
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(
        135deg,
        #020617,
        #0f172a,
        #111827
    );
    color: white;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Glass Card */
.glass {

    background: rgba(255,255,255,0.06);

    border-radius: 20px;

    padding: 30px;

    backdrop-filter: blur(12px);

    -webkit-backdrop-filter: blur(12px);

    border: 1px solid rgba(255,255,255,0.08);

    box-shadow: 0 8px 32px rgba(0,0,0,0.35);

    margin-top: 20px;
}

/* Sidebar */

section[data-testid="stSidebar"] {

    background: rgba(15, 23, 42, 0.95);

    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Sidebar Text */

section[data-testid="stSidebar"] * {

    color: white;
}

/* Input Fields */

.stTextInput input {

    background: rgba(255,255,255,0.08) !important;

    color: white !important;

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 12px;

    padding: 12px;
}

/* File Upload */

[data-testid="stFileUploader"] {

    background: rgba(255,255,255,0.05);

    border-radius: 15px;

    padding: 15px;
}

/* Buttons */

.stButton button {

    width: 100%;

    border-radius: 12px;

    border: none;

    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );

    color: white;

    font-size: 16px;

    font-weight: 600;

    padding: 12px;

    transition: 0.3s;
}

/* Button Hover */

.stButton button:hover {

    transform: scale(1.02);

    opacity: 0.95;
}

/* Titles */

h1, h2, h3 {
    color: white;
}

/* Chat Response */

.response-box {

    background: rgba(255,255,255,0.05);

    border-radius: 15px;

    padding: 20px;

    margin-top: 15px;

    border: 1px solid rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown("""
<h1 style='text-align:center; font-size:60px;'>
🚀 Production Grade RAG Assistant
</h1>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

if st.session_state.logged_in:

    with st.sidebar:

        st.markdown("# 🚀 Dashboard")

        menu = st.radio(
            "Navigation",
            [
                "Upload Documents",
                "Chat",
                "Logout"
            ]
        )

        st.markdown("---")

        # ---------- GET DOCUMENTS ---------- #
        try:

            documents_response = requests.get(
                f"{BASE_URL}/documents",
                headers={
                    "Authorization":
                    f"Bearer {st.session_state.token}"
                }
            )

            if documents_response.status_code == 200:

                documents = documents_response.json()[
                    "documents"
                ]

            else:

                documents = []

        except:

            documents = []

        # ---------- DOCUMENTS SECTION ---------- #

        st.markdown(
            f"## 📄 Uploaded Documents ({len(documents)})"
        )

        if len(documents) == 0:

            st.info(
                "No documents uploaded"
            )

        # ---------- DOCUMENT LIST ---------- #

        for doc in documents:

            # Backend returns filename as string
            doc_name = doc

            col1, col2 = st.columns([4, 1])

            with col1:

                st.write(f"📄 {doc_name}")

            with col2:

                if st.button(
                    "❌",
                    key=f"delete_{doc_name}"
                ):
                    
                    encoded_filename = urllib.parse.quote(doc_name)

                    response = requests.delete(
                        f"{BASE_URL}/documents/delete/{encoded_filename}/",
                        headers={
                            "Authorization":
                            f"Bearer {st.session_state.token}"
                        }
                    )

                    if response.status_code == 200:

                        st.success(
                            "Deleted successfully"
                        )

                        st.rerun()

                    else:

                        st.error(
                            "Delete failed"
                        )

else:

    menu = "Authentication"
       

# ---------------- AUTHENTICATION ---------------- #

if menu == "Authentication":

    login_tab, register_tab = st.tabs(
        [
            "🔐 Login",
            "📝 Register"
        ]
    )

    # ---------- LOGIN ---------- #

    with login_tab:

        st.markdown(
            "<div class='glass'>",
            unsafe_allow_html=True
        )

        st.subheader("User Login")

        login_email = st.text_input(
            "Email",
            key="login_email"
        )

        login_password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login" ,key="login_button") :


            if not login_email or not login_password:

                st.warning(
                    "Please enter email and password"
                )

            else:

                response = requests.post(
                    f"{BASE_URL}/auth/login",
                    json={
                        "email": login_email,
                        "password": login_password
                    }
                )

                if response.status_code == 200:

                    token = response.json()[
                        "access_token"
                    ]

                    st.session_state.logged_in = True

                    st.session_state.token = token

                    st.session_state.user_email = login_email

                    st.rerun()

                else:

                    st.error(
                        "Invalid credentials"
                    )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    # ---------- REGISTER ---------- #

    with register_tab:

        st.markdown(
            "<div class='glass'>",
            unsafe_allow_html=True
        )

        st.subheader("Create Account")

        register_email = st.text_input(
            "Register Email",
            key="register_email"
        )

        register_password = st.text_input(
            "Register Password",
            type="password",
            key="register_password"
        )

        if st.button("Register",  key="register_button"):

            if not register_email or not register_password:

                st.warning(
                    "Please enter email and password"
                )

            else:

                response = requests.post(
                    f"{BASE_URL}/auth/register",
                    json={
                        "email": register_email,
                        "password": register_password
                    }
                )

                if response.status_code == 200:

                    st.success(
                        "Registration successful"
                    )

                else:

                    st.error(
                        "User already exists"
                    )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

# ---------------- UPLOAD DOCUMENTS ---------------- #

elif menu == "Upload Documents":

    st.markdown(
        "<div class='glass'>",
        unsafe_allow_html=True
    )

    st.subheader("📄 Upload PDF Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Upload Files"):

        if not uploaded_files:

            st.warning(
                "Please upload at least one PDF"
            )

        else:

            files = []

            for file in uploaded_files:

                files.append(
                    (
                        "files",
                        (
                            file.name,
                            file,
                            "application/pdf"
                        )
                    )
                )

            response = requests.post(
                f"{BASE_URL}/documents/upload",
                files=files,
                headers={
                    "Authorization":
                    f"Bearer {st.session_state.token}"
                }
            )

            if response.status_code == 200:

                st.success(
                    "Documents uploaded successfully"
                )

                st.rerun()

            else:

                st.error(
                    "Upload failed"
                )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

# ---------------- CHAT ---------------- #

# ---------------- CHAT ---------------- #

elif menu == "Chat":

    st.markdown(
        "<div class='glass'>",
        unsafe_allow_html=True
    )

    st.subheader("💬 Chat with Documents")

    session_id = st.session_state.get(
        "user_email",
        "default_user"
    )

    # ---------- DISPLAY CHAT HISTORY ---------- #

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # ---------- CHAT INPUT ---------- #

    query = st.chat_input(
        "Ask your question"
    )

    if query:

        # ---------- STORE USER MESSAGE ---------- #

        st.session_state.messages.append(
            {
                "role": "user",
                "content": query
            }
        )

        # ---------- DISPLAY USER MESSAGE ---------- #

        with st.chat_message("user"):

            st.markdown(query)

        # ---------- BACKEND REQUEST ---------- #

        response = requests.post(
            f"{BASE_URL}/chat/",
            params={
                "query": query,
                "session_id": session_id
            },
            headers={
                "Authorization":
                f"Bearer {st.session_state.token}"
            },
            timeout=120
        )

        if response.status_code == 200:

            data = response.json()

            answer = data["answer"]

            sources = data["sources"]

            # ---------- DISPLAY ASSISTANT ---------- #

            with st.chat_message("assistant"):

                st.markdown(answer)

                if len(sources) > 0:

                    st.markdown("### 📄 Sources")

                    for source in sources:

                        st.write(f"📄 {source}")

            # ---------- STORE ASSISTANT MESSAGE ---------- #

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        else:

            st.error(
                "Chat request failed"
            )

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )
# ---------------- LOGOUT ---------------- #

elif menu == "Logout":

    st.session_state.clear()

    st.rerun()