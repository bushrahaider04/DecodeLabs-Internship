import streamlit as st
import re

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Bushra's AI Chatbot",
    page_icon="🤖",
    layout="centered",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Inter:wght@400;600;700&display=swap');

  html, body, [data-testid="stAppViewContainer"] {
      background: #0a0f1e !important;
      color: #e0e6f0;
      font-family: 'Inter', sans-serif;
  }
  [data-testid="stHeader"] { background: transparent !important; }
  [data-testid="stSidebar"] { display: none; }

  .block-container {
      max-width: 820px !important;
      padding: 2rem 1.5rem 4rem !important;
  }

  /* ── Hero banner ── */
  .hero-banner {
      background: linear-gradient(135deg, #0d1b3e 0%, #0f2460 50%, #091428 100%);
      border: 1px solid #00e5ff33;
      border-radius: 16px;
      padding: 1.6rem 2rem 1.4rem;
      margin-bottom: 1.4rem;
      position: relative;
      overflow: hidden;
  }
  .hero-banner::before {
      content: '';
      position: absolute;
      top: -40px; right: -40px;
      width: 180px; height: 180px;
      background: radial-gradient(circle, #00e5ff18 0%, transparent 70%);
      border-radius: 50%;
  }
  .hero-title {
      font-family: 'JetBrains Mono', monospace;
      font-size: 1.6rem;
      font-weight: 700;
      color: #00e5ff;
      margin: 0 0 .25rem;
      letter-spacing: 1px;
  }
  .hero-sub {
      font-size: 0.82rem;
      color: #7aa8cc;
      font-family: 'JetBrains Mono', monospace;
  }
  .hero-badge {
      display: inline-block;
      background: #00e5ff18;
      border: 1px solid #00e5ff44;
      color: #00e5ff;
      border-radius: 20px;
      padding: 3px 12px;
      font-size: 0.7rem;
      font-family: 'JetBrains Mono', monospace;
      margin-top: .7rem;
  }

  /* ── Chat scroll area ── */
  .chat-scroll {
      max-height: 400px;
      overflow-y: auto;
      padding: 12px 6px;
      scrollbar-width: thin;
      scrollbar-color: #00e5ff22 transparent;
  }
  .chat-scroll::-webkit-scrollbar { width: 4px; }
  .chat-scroll::-webkit-scrollbar-thumb { background: #00e5ff22; border-radius: 4px; }

  .chat-wrap { display: flex; flex-direction: column; gap: 14px; }

  .msg-user {
      align-self: flex-end;
      background: linear-gradient(135deg, #1a3a6e, #0f2460);
      border: 1px solid #2a5298;
      color: #c8deff;
      border-radius: 18px 18px 4px 18px;
      padding: 10px 16px;
      max-width: 75%;
      font-size: 0.9rem;
      line-height: 1.5;
  }
  .msg-bot {
      align-self: flex-start;
      background: linear-gradient(135deg, #0d1f0d, #0a2a1a);
      border: 1px solid #00ff8844;
      color: #b8ffdc;
      border-radius: 18px 18px 18px 4px;
      padding: 10px 16px;
      max-width: 78%;
      font-size: 0.9rem;
      line-height: 1.6;
  }
  .bot-label {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.62rem;
      color: #00ff8888;
      letter-spacing: 1px;
      margin-bottom: 4px;
  }
  .user-label {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.62rem;
      color: #5588cc;
      letter-spacing: 1px;
      margin-bottom: 4px;
      text-align: right;
  }
  .empty-chat {
      text-align: center;
      padding: 2.5rem 0 1.5rem;
      color: #2a5a80;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.78rem;
      letter-spacing: 1px;
  }

  /* ── Divider ── */
  .tech-divider {
      border: none;
      border-top: 1px solid #00e5ff1a;
      margin: .8rem 0;
  }

  /* ── Input area ── */
  [data-testid="stTextInput"] input {
      background: #0d1b3e !important;
      border: 1px solid #00e5ff44 !important;
      border-radius: 12px !important;
      color: #c8deff !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 0.88rem !important;
      padding: 12px 16px !important;
  }
  [data-testid="stTextInput"] input:focus {
      border-color: #00e5ffaa !important;
      box-shadow: 0 0 0 2px #00e5ff22 !important;
  }
  [data-testid="stTextInput"] input::placeholder { color: #3a5a80 !important; }

  /* ── All buttons base ── */
  .stButton > button {
      background: linear-gradient(135deg, #003366, #0055aa) !important;
      border: 1px solid #00e5ff44 !important;
      color: #00e5ff !important;
      border-radius: 10px !important;
      font-family: 'JetBrains Mono', monospace !important;
      font-size: 0.82rem !important;
      padding: 8px 18px !important;
      transition: all .2s !important;
  }
  .stButton > button:hover {
      background: linear-gradient(135deg, #0055aa, #0077cc) !important;
      border-color: #00e5ffaa !important;
      transform: translateY(-1px) !important;
  }

  /* ── Scrolling ticker for suggested questions ── */
  .ticker-wrapper {
      width: 100%;
      overflow: hidden;
      background: #080d1a;
      border: 1px solid #00e5ff1a;
      border-radius: 10px;
      padding: 6px 0;
      margin-top: .8rem;
      position: relative;
  }
  .ticker-label {
      position: absolute;
      left: 0; top: 0; bottom: 0;
      background: #0d1b3e;
      border-right: 1px solid #00e5ff22;
      display: flex;
      align-items: center;
      padding: 0 12px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.62rem;
      color: #00e5ff88;
      letter-spacing: 1px;
      z-index: 2;
      white-space: nowrap;
  }
  .ticker-track {
      display: flex;
      gap: 0;
      animation: ticker-scroll 28s linear infinite;
      padding-left: 110px;   /* offset past the label */
      width: max-content;
  }
  .ticker-track:hover { animation-play-state: paused; }
  @keyframes ticker-scroll {
      0%   { transform: translateX(0); }
      100% { transform: translateX(-50%); }
  }
  .ticker-chip {
      display: inline-block;
      background: #0d1b3e;
      border: 1px solid #00e5ff22;
      color: #7fcfff;
      border-radius: 20px;
      padding: 4px 14px;
      font-size: 0.76rem;
      font-family: 'JetBrains Mono', monospace;
      margin-right: 10px;
      cursor: pointer;
      white-space: nowrap;
      transition: all .2s;
      user-select: none;
  }
  .ticker-chip:hover {
      background: #00e5ff18;
      border-color: #00e5ff66;
      color: #00e5ff;
  }

  /* ── Status bar ── */
  .status-bar {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.66rem;
      color: #2a6a4a;
      letter-spacing: .8px;
      margin-top: .6rem;
  }
  .status-dot {
      display: inline-block;
      width: 7px; height: 7px;
      background: #00ff88;
      border-radius: 50%;
      margin-right: 6px;
      animation: pulse 2s infinite;
  }
  @keyframes pulse {
      0%,100% { opacity:1; } 50% { opacity:.3; }
  }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  KNOWLEDGE BASE
# ─────────────────────────────────────────────
RESPONSES = {
    "what is your name":      "My name is <b>Bushra</b>. Nice to meet you! 👋",
    "what's your name":       "My name is <b>Bushra</b>. Nice to meet you! 👋",
    "whats your name":        "My name is <b>Bushra</b>. Nice to meet you! 👋",
    "your name":              "My name is <b>Bushra</b>. Nice to meet you! 👋",
    "who are you":            "I'm <b>Bushra</b> — an AI chatbot built to introduce myself to you. Ask me anything!",
    "tell me about yourself": "I'm <b>Bushra</b>, 23 years old, from <b>Baltistan, Pakistan</b>. Pursuing <b>BSCS</b> at <b>COMSATS University Islamabad</b>, 2nd Year, Semester 4. 😊",
    "introduce yourself":     "Sure! I'm <b>Bushra</b>, 23, from <b>Baltistan</b>. BSCS student at <b>COMSATS University Islamabad</b> — Semester 4, 2nd Year. 🚀",

    "how old are you":        "I'm <b>23 years old</b>. 🎂",
    "what is your age":       "I'm <b>23 years old</b>. 🎂",
    "what's your age":        "I'm <b>23 years old</b>. 🎂",
    "your age":               "I'm <b>23 years old</b>. 🎂",
    "age":                    "I'm <b>23 years old</b>. 🎂",

    "where are you from":     "I'm from <b>Baltistan, Pakistan</b> 🏔️ — a stunning mountainous region in the north.",
    "where do you live":      "Originally from <b>Baltistan</b>, currently studying in Islamabad at COMSATS. 🏙️",
    "your hometown":          "My hometown is <b>Baltistan, Pakistan</b> 🏔️ — known for its majestic peaks and culture.",
    "location":               "I'm from <b>Baltistan, Pakistan</b>. 📍",
    "where you from":         "I'm from <b>Baltistan, Pakistan</b> 🏔️!",
    "baltistan":              "Yes! Baltistan is my home — famous for K2 and the Karakoram range! 🏔️",

    "what are you studying":  "Pursuing <b>BSCS</b> at <b>COMSATS University Islamabad</b>, currently <b>Semester 4, 2nd Year</b>. 🎓",
    "your degree":            "I'm doing <b>BSCS</b> from <b>COMSATS University Islamabad</b> — Semester 4, 2nd Year. 🎓",
    "your education":         "I study <b>Computer Science (BSCS)</b> at <b>COMSATS University Islamabad</b>, 2nd Year, Semester 4. 📚",
    "which university":       "I attend <b>COMSATS University Islamabad (CUI)</b> — one of Pakistan's top CS universities! 🏫",
    "comsats":                "Yes! I'm a student at <b>COMSATS University Islamabad</b> — BSCS, Semester 4, 2nd Year. 🏫",
    "what semester":          "I'm in <b>Semester 4</b> of my BSCS at COMSATS University Islamabad. 📖",
    "which semester":         "I'm in <b>Semester 4</b>! 2nd Year of BSCS at COMSATS. 📖",
    "what year":              "I'm in <b>2nd Year</b> of BSCS at COMSATS University Islamabad (Semester 4). 🗓️",
    "bscs":                   "Yes! <b>BSCS (Bachelor of Science in Computer Science)</b> at COMSATS Islamabad — Semester 4, 2nd Year. 💻",
    "computer science":       "Studying <b>Computer Science (BSCS)</b> at COMSATS Islamabad, Semester 4, 2nd Year! 💻",

    "hello":        "Hello! 👋 I'm Bushra's personal AI bot. Ask me about her name, age, location, or education!",
    "hi":           "Hi there! 😊 What would you like to know about Bushra?",
    "hey":          "Hey! 👋 Ask me anything about Bushra!",
    "good morning": "Good morning! ☀️ Ask me about Bushra anytime!",
    "good evening": "Good evening! 🌙 How can I help you learn about Bushra?",
    "salam":        "Wa Alaikum Assalam! 🌙 Ask me anything about Bushra!",
    "assalam":      "Wa Alaikum Assalam! 🌙 How can I help you today?",

    "bye":      "Goodbye! It was great chatting. Take care! 👋",
    "goodbye":  "Bye bye! Have a wonderful day! 👋😊",
    "exit":     "Session ended. Thanks for visiting! 👋",
    "quit":     "Alright, take care! 👋",
    "thanks":   "You're welcome! Feel free to ask more anytime. 😊",
    "thank you":"You're very welcome! 😊 Anything else about Bushra?",
}

SUGGESTED = [
    "What is your name?", "How old are you?", "Where are you from?",
    "What are you studying?", "Which university?", "What semester?",
    "Tell me about yourself", "Your hometown?", "Your degree?", "Hi 👋",
]

FALLBACK = "I'm not sure about that! 🤔 Try asking about Bushra's <b>name</b>, <b>age</b>, <b>location</b>, or <b>education</b>."


# ─────────────────────────────────────────────
#  CHATBOT LOGIC
# ─────────────────────────────────────────────
def get_response(user_text: str) -> str:
    clean = user_text.lower().strip().rstrip("?!.,")
    if clean in RESPONSES:
        return RESPONSES[clean]
    for key, reply in RESPONSES.items():
        if key in clean or clean in key:
            return reply
    return FALLBACK


# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "input_key" not in st.session_state:
    st.session_state.input_key = 0
if "pending_chip" not in st.session_state:
    st.session_state.pending_chip = None


# ─────────────────────────────────────────────
#  HERO BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
  <div class="hero-title">🤖 BUSHRA.AI — PERSONAL CHATBOT</div>
  <div class="hero-badge">● SYSTEM ONLINE</div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  CHAT HISTORY
# ─────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown('<div class="empty-chat">// NO MESSAGES YET — TYPE BELOW OR CLICK A SUGGESTION</div>', unsafe_allow_html=True)
else:
    chat_html = '<div class="chat-scroll"><div class="chat-wrap">'
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f"""
            <div class="msg-user">
              <div class="user-label">YOU</div>
              {msg['text']}
            </div>"""
        else:
            chat_html += f"""
            <div class="msg-bot">
              <div class="bot-label">BUSHRA.AI</div>
              {msg['text']}
            </div>"""
    chat_html += '</div></div>'
    st.markdown(chat_html, unsafe_allow_html=True)

st.markdown('<hr class="tech-divider">', unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  INPUT ROW
# ─────────────────────────────────────────────
col_in, col_btn, col_clr = st.columns([6, 1, 1])

with col_in:
    user_input = st.text_input(
        label="",
        placeholder="// Type your message here...",
        key=f"chat_input_{st.session_state.input_key}",
        label_visibility="collapsed",
    )

with col_btn:
    send = st.button("SEND ➤", key="send_btn")

with col_clr:
    if st.button("CLEAR", key="clear_btn"):
        st.session_state.messages = []
        st.session_state.input_key += 1
        st.rerun()

# Handle send button
if send and user_input.strip():
    st.session_state.messages.append({"role": "user", "text": user_input.strip()})
    st.session_state.messages.append({"role": "bot",  "text": get_response(user_input.strip())})
    st.session_state.input_key += 1
    st.rerun()


# ─────────────────────────────────────────────
#  SCROLLING TICKER — SUGGESTED QUESTIONS
# ─────────────────────────────────────────────
# Build chips HTML (duplicated for seamless loop)
chips_html = ""
for q in SUGGESTED * 2:          # duplicate for infinite scroll effect
    chips_html += f'<span class="ticker-chip">{q}</span>'

st.markdown(f"""
<div class="ticker-wrapper">
  <div class="ticker-label">// SUGGESTIONS</div>
  <div class="ticker-track">{chips_html}</div>
</div>
""", unsafe_allow_html=True)

# Clickable buttons below the ticker (hidden style — same questions as tappable chips)
st.markdown('<div style="margin-top:.6rem;">', unsafe_allow_html=True)
btn_cols = st.columns(5)
for i, q in enumerate(SUGGESTED[:5]):
    with btn_cols[i]:
        if st.button(q, key=f"chip_{i}"):
            st.session_state.messages.append({"role": "user", "text": q})
            st.session_state.messages.append({"role": "bot",  "text": get_response(q)})
            st.rerun()

btn_cols2 = st.columns(5)
for i, q in enumerate(SUGGESTED[5:]):
    with btn_cols2[i]:
        if st.button(q, key=f"chip2_{i}"):
            st.session_state.messages.append({"role": "user", "text": q})
            st.session_state.messages.append({"role": "bot",  "text": get_response(q)})
            st.rerun()
st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  STATUS BAR
# ─────────────────────────────────────────────
msg_count = len([m for m in st.session_state.messages if m["role"] == "user"])
st.markdown(f"""
<div class="status-bar">
  <span class="status-dot"></span>
  SYSTEM ACTIVE &nbsp;|&nbsp; INTENTS LOADED: {len(RESPONSES)} &nbsp;|&nbsp; MESSAGES: {msg_count}
</div>
""", unsafe_allow_html=True)
#streamlit run app.py