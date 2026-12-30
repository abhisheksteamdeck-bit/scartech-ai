import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Scartech | Teen Mentor AI", page_icon="⚡", layout="centered")

API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(180deg, #ffffff 0%, #ffffff 55%, #fff0e5 85%, #ffd8bd 100%);
            color: #111827;
        }

        header[data-testid="stHeader"] {
            background-color: transparent !important;
        }

        /* Hide developer Deploy button & Streamlit watermark so it looks like a standalone website */
        [data-testid="stAppDeployButton"], #MainMenu, footer {
            display: none !important;
        }

        section[data-testid="stSidebar"] {
            background-color: #f8f9fa;
        }

        [data-testid="stBottom"], [data-testid="stBottom"] > div {
            background: transparent !important;
        }

        [data-testid="stChatInput"] > div {
            background-color: #ffffff !important;
            border: 1px solid rgba(255, 115, 0, 0.45) !important;
            border-radius: 20px !important;
        }

        div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) {
            flex-direction: row-reverse;
            text-align: right;
            background-color: rgba(255, 115, 0, 0.14);
            color: #111827;
            border: 1px solid rgba(255, 115, 0, 0.4);
            border-radius: 18px;
            padding: 10px 15px;
            margin-left: auto;
            max-width: 75%;
        }

        div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) {
            background-color: rgba(255, 255, 255, 0.9);
            color: #111827;
            border: 1px solid rgba(255, 115, 0, 0.25);
            border-radius: 18px;
            padding: 10px 15px;
            margin-right: auto;
            max-width: 85%;
        }

        div.stButton > button, div.stDownloadButton > button {
            border-radius: 20px;
            border: 1px solid rgba(255, 115, 0, 0.45);
            background-color: rgba(255, 255, 255, 0.95);
            color: #1f1f1f;
            padding: 6px 16px;
            transition: all 0.2s ease;
        }
        div.stButton > button:hover, div.stDownloadButton > button:hover {
            border-color: #ff7300;
            background-color: #fff0e5;
            color: #d95b00;
        }
    </style>

    <div style='text-align: center; padding-top: 10px;'>
        <h1 style='margin-bottom: 0; font-size: 2.5rem; color: #111827;'>⚡ <span style='color: #ff7300;'>SCAR</span>TECH</h1>
        <p style='color: #6b7280; font-size: 16px; margin-top: 4px;'>
            Built from scratch. Your trusted AI mentor for legal teen earning.
        </p>
    </div>
    <hr style='border-color: rgba(255, 115, 0, 0.25);'>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Teen Profile")
    age = st.slider("Select your age:", min_value=13, max_value=19, value=14)
    skill = st.selectbox(
        "Your main interest/skill:",
        ["Coding / Python", "Video Editing", "Graphic Design", "Gaming / Roblox", "Writing", "Complete Beginner"]
    )
    country = st.selectbox("Country:", ["India", "USA", "UK", "Other"])
    
    st.markdown("---")
    if "messages" in st.session_state and len(st.session_state.messages) > 1:
        chat_log = "\n\n".join([f"{m['role'].upper()}: {m['content']}" for m in st.session_state.messages])
        st.download_button("📥 Save Chat Plan", data=chat_log, file_name="scartech_plan.txt")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("🛡️ **Safety First:** Scartech AI provides educational guidance for teens. Always consult a parent or guardian before sharing personal info or setting up payouts.")

system_rules = f"""
You are Scartech AI, a trustworthy, practical, and friendly startup/earning mentor for teenagers.
Current user profile:
- Age: {age} years old
- Main Skill: {skill}
- Country: {country}

Rules you MUST follow:
1. Only suggest 100% legal, safe, zero-cost ways for a {age}-year-old in {country} to learn skills and earn money online.
2. Always mention if a platform requires users to be 18+ or if a parent/guardian's account (like UPI, bank account, or AdSense) is required for payouts.
3. Strongly warn against scams, Telegram "task" groups, paid registration fees, and low-paying survey/captcha apps.
4. Keep answers clear, encouraging, and structured with simple bullet points.
5. Stay focused on teen skills, business, online safety, and legal earning. If the user asks unrelated trivia (like animals, math, or random facts), briefly answer in 1 sentence and politely steer back to their earning or skill-building goals.
"""

welcome_text = f"Hey! I'm **Scartech AI**. I see you're **{age}** in **{country}** and interested in **{skill}**. Ask me anything about legal ways to earn online, verify if an app is a scam, or plan your first project!"

if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    st.session_state.messages = [{"role": "assistant", "content": welcome_text}]
else:
    st.session_state.messages[0]["content"] = welcome_text

chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

selected_pill = None
if len(st.session_state.messages) == 1:
    st.write("")
    if st.button(f"💡 Legal ways to earn with {skill} at {age}"):
        selected_pill = f"What are the best 100% legal ways to earn money online with {skill} at age {age} in {country}?"
    if st.button("🛡️ How do I spot fake earning apps or scams?"):
        selected_pill = "How can I tell if an online earning app or Telegram job offer is a scam?"
    if st.button("🚀 Give me a 7-day starter plan"):
        selected_pill = f"Give me a simple 7-day beginner action plan to start building skills in {skill} at age {age}."

user_input = st.chat_input(f"Ask Scartech AI (e.g., How can I earn with {skill} at {age}?)...")
prompt = selected_pill or user_input

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with chat_container:
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            placeholder = st.empty()
            placeholder.markdown("⚡ *Thinking...*")
            try:
                history = [
                    types.Content(
                        role="user" if m["role"] == "user" else "model",
                        parts=[types.Part.from_text(text=m["content"])]
                    )
                    for m in st.session_state.messages[1:]
                ]
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=history,
                    config=types.GenerateContentConfig(
                        system_instruction=system_rules,
                        temperature=0.7,
                    ),
                )
                reply = response.text
                placeholder.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()
            except Exception as e:
                placeholder.empty()
                if "503" in str(e) or "UNAVAILABLE" in str(e):
                    st.warning("⚡ Scartech AI's servers are experiencing high traffic right now. Wait 5 seconds and send your message again!")
                else:
                    st.error(f"Something went wrong: {e}")
