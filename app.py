import streamlit as st
import pandas as pd

from chatbot import NYSCChatbot


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NYSC FAQ Chatbot",
    page_icon="🇳🇬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }

    .answer-box {
        padding: 1.2rem;
        border-radius: 12px;
        background-color: #f5f7f9;
        border: 1px solid #e1e5e9;
        margin-top: 1rem;
        color: #222222 !important;
        font-size: 1.05rem;
        line-height: 1.6;
    }

    .category {
        font-size: 0.9rem;
        color: #666;
        margin-top: 1rem;
    }

    .footer {
        text-align: center;
        color: #777;
        font-size: 0.8rem;
        margin-top: 3rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD CHATBOT
# ============================================================

@st.cache_resource
def load_chatbot():

    return NYSCChatbot()


chatbot = load_chatbot()


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🇳🇬 NYSC FAQ Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
    Your intelligent assistant for frequently asked questions
    about the National Youth Service Corps (NYSC).
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("🇳🇬 NYSC FAQ Chatbot")

    st.write(
        """
        This AI-powered chatbot helps users find answers
        to common NYSC questions using Natural Language
        Processing and information retrieval.
        """
    )

    st.divider()

    st.subheader("Topics Covered")

    st.write(
        """
        📋 Registration & Mobilization

        🏕️ Orientation Camp

        🏢 Place of Primary Assignment (PPA)

        🤝 Community Development Service (CDS)

        📍 Relocation & Redeployment

        🌍 Foreign-Trained Graduates

        📜 Certification & Completion

        🌐 NYSC Portals & Online Services
        """
    )

    st.divider()

    st.subheader("How it works")

    st.write(
        """
        This chatbot uses Natural Language Processing "
        "(NLP) to retrieve the most relevant answer from "
        "an NYSC FAQ knowledge base.
        """
    )

    st.divider()

    st.caption("3MTT Fellowship - AI/ML Project")


# ============================================================
# QUESTION INPUT
# ============================================================

question = st.chat_input(
    "Ask an NYSC question..."
)


# ============================================================
# CHAT RESPONSE
# ============================================================

if question:

    # User message
    with st.chat_message("user"):

        st.write(question)


    # Assistant response
    with st.chat_message("assistant"):

        result = chatbot.get_response(question)


        # -----------------------------------------------
        # Successful response
        # -----------------------------------------------

        if result["success"]:

            st.markdown(
                f"""
                <div class="answer-box">
                
                {result["answer"]}
                </div>
                """,
                unsafe_allow_html=True
            )

            
            # Category
            if (
                pd.notna(result["category"])
                and str(result["category"]).strip()
            ):

                st.caption(
                    f"📂 Category: {result['category']}"
                )



            # Official link
            if (
                pd.notna(result["action_url"])
                and str(result["action_url"]).strip()
            ):

                label = (
                    str(result["action_label"]).strip()
                    if (
                        pd.notna(result["action_label"])
                        and str(result["action_label"]).strip()
                    )
                    else "Open Official NYSC Link"
                )

                st.link_button(
                    label,
                    str(result["action_url"]).strip()
                )


        # -----------------------------------------------
        # Fallback response
        # -----------------------------------------------

        else:

            st.warning(
                result["answer"]
            )


# ============================================================
# SUGGESTED QUESTIONS
# ============================================================

if not question:

    st.divider()

    st.subheader("💡 Try asking")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            **Registration**

            What is NYSC?

            How do I register for NYSC?

            What is biometric registration?
            """
        )

    with col2:

        st.markdown(
            """
            **Service**

            What is PPA?

            What does CDS mean?

            How long is orientation camp?
            """
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
    NYSC FAQ Chatbot • 3MTT AI/ML Project<br>
    Powered by Natural Language Processing and Information Retrieval
    </div>
    """,
    unsafe_allow_html=True
)