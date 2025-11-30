# 🚀 CodeAlpha Internship Project - Task 4
# 🤖 Project Title: Next-Gen Rule-Based Chatbot
# 👨‍💻 Created by: AhmadXCode


import streamlit as st
from datetime import datetime


# ⚙️ Page Configuration
# -------------------------------------------
st.set_page_config(page_title="AI Chatbot | CodeAlpha", page_icon="🤖", layout="centered")


# -------------------------------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: #f1f1f1;
}
h1 {
    text-align: center;
    color: #00e6ac;
    font-family: 'Poppins', sans-serif;
    text-shadow: 0px 0px 8px #00e6ac;
}
.user-msg, .bot-msg {
    padding: 12px;
    margin: 8px 0;
    border-radius: 10px;
}
.user-msg {
    background-color: #00e6ac15;
    border-left: 4px solid #00e6ac;
}
.bot-msg {
    background-color: #ffffff15;
    border-left: 4px solid #ffffffaa;
}
button[kind="secondary"] {
    background-color: #ff7675 !important;
    color: white !important;
    border-radius: 10px !important;
}
button[kind="secondary"]:hover {
    background-color: #d63031 !important;
}
footer {
    text-align: center;
    margin-top: 50px;
    color: #aaaaaa;
}
footer a {
    color: #00e6ac;
    text-decoration: none;
}
footer a:hover {
    text-shadow: 0px 0px 6px #00e6ac;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------
# 🏷️ Header
# -------------------------------------------
st.title("🤖 AI Chatbot")
st.markdown(
    "<h5 style='text-align:center;'>Developed by <span style='color:#00ffcc;'>AhmadXCode</span> | CodeAlpha Internship Task 4</h5>",
    unsafe_allow_html=True
)
st.markdown("---")

# -------------------------------------------
# 📚 Rule-Based Responses (Exact Task-4)
# -------------------------------------------
RESPONSES = {
    "hello": "Hi!",
    "hi": "Hello!",
    "hy": "Hello!",      # 👈 FIX ADDED
    "hyy": "Hello!",     # (optional)
    "hey": "Hello!",     # (optional)
    "how are you": "I'm fine, thanks!",
    "how are you?": "I'm fine, thanks!",
    "bye": "Goodbye!",
    "by": "Goodbye!",
}


# -------------------------------------------
# 💬 Initialize Chat History
# -------------------------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []

# -------------------------------------------
# 🤖 Bot Reply Function
# -------------------------------------------
def bot_reply(message):
    msg = message.lower().strip()
    return RESPONSES.get(msg, "Sorry, I don't understand that yet.")

# -------------------------------------------
# 📝 Chat Input
# -------------------------------------------
st.subheader("💬 Chat with the Bot")

user_input = st.text_input("You:", placeholder="Type your message...")

if st.button("Send", use_container_width=True):
    if user_input.strip() != "":
        st.session_state.chat.append({
            "sender": "You",
            "msg": user_input,
            "time": datetime.now().strftime("%H:%M")
        })
        reply = bot_reply(user_input)
        st.session_state.chat.append({
            "sender": "Bot",
            "msg": reply,
            "time": datetime.now().strftime("%H:%M")
        })

st.markdown("---")

# -------------------------------------------
# 📜 Chat History Display (Correct Order)
# -------------------------------------------
st.subheader("🗂️ Chat History")

if st.session_state.chat:
    for chat in st.session_state.chat:
        if chat["sender"] == "You":
            st.markdown(
                f"<div class='user-msg'><b>You:</b> {chat['msg']}<br><small>{chat['time']}</small></div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div class='bot-msg'><b>Bot:</b> {chat['msg']}<br><small>{chat['time']}</small></div>",
                unsafe_allow_html=True
            )
else:
    st.info("Start chatting with the bot above!")

# -------------------------------------------
# 🔁 Reset Button
# -------------------------------------------
if st.button("🔄 Reset Chat", type="secondary", use_container_width=True):
    st.session_state.chat = []
    st.rerun()

# -------------------------------------------
# 👣 Footer
# -------------------------------------------
st.markdown("""
<footer>
<hr>
<p>© 2025 <a href="#">AhmadXCode</a> | CodeAlpha Internship Project (Task 4)</p>
</footer>
""", unsafe_allow_html=True)
