import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="💝 A Special Question for Sayali 💝",
    page_icon="💘",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #FFE5E5 0%, #FFC0CB 25%, #FFB6C1 50%, #FF69B4 75%, #FFC0CB 100%);
        background-attachment: fixed;
    }
    
    .main-title {
        text-align: center;
        color: #C41E3A;
        font-size: 80px;
        font-weight: bold;
        text-shadow: 3px 3px 6px rgba(255,255,255,0.5);
        margin-top: 50px;
        animation: pulse 2s infinite;
        text-decoration: none !important;
    }
    
    .main-title::before {
        content: "❤️ ";
    }
    
    .main-title::after {
        content: " ❤️";
    }
    
    .main-title a, .main-title a::before, .main-title a::after {
        display: none !important;
    }
    
    h1 a, h1 a svg {
        display: none !important;
    }
    
    .question {
        text-align: center;
        color: #8B0000;
        font-size: 70px;
        margin: 40px 0;
        text-shadow: 2px 2px 4px rgba(255,255,255,0.5);
        font-weight: bold;
    }
    
    .sub-question {
        text-align: center;
        color: #8B0000;
        font-size: 50px;
        margin: 30px 0;
        font-weight: bold;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .firework {
        font-size: 60px;
        animation: explode 1s ease-out;
    }
    
    @keyframes explode {
        0% { transform: scale(0); opacity: 0; }
        50% { transform: scale(1.2); opacity: 1; }
        100% { transform: scale(1); opacity: 1; }
    }
    
    .celebration {
        text-align: center;
        color: #FFD700;
        font-size: 50px;
        font-weight: bold;
        animation: bounce 0.5s infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    
    div.stButton > button {
        font-size: 150px !important;
        padding: 80px 150px !important;
        font-weight: bold !important;
        display: block !important;
        margin: 0 auto !important;
    }
    
    div.stButton > button[kind="secondary"] {
        font-size: 16px !important;
        padding: 8px 16px !important;
    }
    
    /* Center the button container */
    .stColumns {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0
if 'answered_yes' not in st.session_state:
    st.session_state.answered_yes = False
if 'button_position' not in st.session_state:
    st.session_state.button_position = 1

# List of persuasive questions when she says no (30 messages)
no_questions = [
    "Are you sure? 🥺",
    "Please reconsider... 💔",
    "Maybe you didn't hear me right? 🤔",
    "What if I said please? 🙏",
    "Can you think about it one more time? 💭",
    "Are you really really sure? 😢",
    "What if I promise to make you smile every day? 😊",
    "Just one more chance to think? ⏰",
    "My heart is breaking... sure you want that? 💔",
    "But why not YES? 🌹",
    "You're making me sad... 😭",
    "Think about all the fun we'll have! 🎉",
    "Is that your final answer? 🙈",
    "Come on, give it a chance! 💖",
    "You know you want to say yes... 😏",
    "Pretty please with a cherry on top? 🍒",
    "I'll be the best Valentine ever! 🏆",
    "Don't break my heart like this... 💔",
    "What if I get you flowers? 💐",
    "Reconsider? For me? 🥰",
    "You're killing me here! 😵",
    "I promise it'll be worth it! ✨",
    "Just say yes already! 😄",
    "Think of the chocolates! 🍫",
    "We'd make a great team! 💕",
    "Give love a chance! 💘",
    "You won't regret it! 🌟",
    "Say yes, you know you want to! 😁",
    "Last chance to change your mind! ⚡",
    "Okay fine, I'll just assume you meant YES! 😂"
]

def show_fireworks():
    """Display fireworks celebration"""
    fireworks = "🎆 🎇 ✨ 🎉 🎊 💖 🎆 🎇 ✨ 🎉"
    st.markdown(f'<div class="firework" style="text-align: center;">{fireworks}</div>', unsafe_allow_html=True)
    st.balloons()

def main():
    # Title
    st.markdown('<h1 class="main-title" id="">💕 Dear Sayali 💕</h1>', unsafe_allow_html=True)
    
    # Check if she already said yes
    if st.session_state.answered_yes:
        st.markdown('<div class="celebration">🎉 CONGRATULATIONS! 🎉</div>', unsafe_allow_html=True)
        show_fireworks()
        st.markdown('<p class="question">You made the RIGHT choice! 💕</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-question">This Valentine\'s Day is going to be AMAZING! 🌹</p>', unsafe_allow_html=True)
        
        # Add more celebration elements
        st.markdown('<p style="text-align: center; font-size: 45px; color: #FFD700; font-weight: bold; margin-top: 30px;">💖 Happy Valentine\'s Day in Advance! 💖</p>', unsafe_allow_html=True)
        st.markdown("---")
        st.markdown('<p style="text-align: center; font-size: 35px; color: white; font-weight: bold;">Looking forward to celebrating with you! 🥰</p>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2, 1, 2])
        with col2:
            if st.button("🔄 Start Over (just for fun)", key="restart", type="secondary"):
                st.session_state.answered_yes = False
                st.session_state.no_count = 0
                st.session_state.button_position = 1
                st.rerun()
    else:
        # Main question or follow-up questions
        if st.session_state.no_count == 0:
            st.markdown('<p class="question">Will you be my Valentine? 💘</p>', unsafe_allow_html=True)
        else:
            if st.session_state.no_count <= len(no_questions):
                question_text = no_questions[st.session_state.no_count - 1]
                st.markdown(f'<p class="sub-question">{question_text}</p>', unsafe_allow_html=True)
            else:
                st.markdown('<p class="sub-question">Okay, I think you mean YES! 😄</p>', unsafe_allow_html=True)
                st.session_state.answered_yes = True
                st.rerun()
        
        # Create columns for buttons side by side - centered
        if st.session_state.no_count < 30:
            col1, col2, col3 = st.columns([2, 1, 2])
            
            with col2:
                # Place both buttons in same column to keep them together
                btn_col1, btn_col2 = st.columns(2)
                
                # Place YES button with green styling
                with btn_col1:
                    st.markdown("""
                        <style>
                        div[data-testid="column"]:nth-of-type(1) button {
                            background-color: #28a745 !important;
                            color: white !important;
                        }
                        div[data-testid="column"]:nth-of-type(1) button:hover {
                            background-color: #218838 !important;
                        }
                        </style>
                    """, unsafe_allow_html=True)
                    if st.button(" Y E S ", key=f"yes_{st.session_state.no_count}"):
                        st.session_state.answered_yes = True
                        st.rerun()
                
                # Place NO button with red styling
                with btn_col2:
                    st.markdown("""
                        <style>
                        div[data-testid="column"]:nth-of-type(2) button {
                            background-color: #dc3545 !important;
                            color: white !important;
                        }
                        div[data-testid="column"]:nth-of-type(2) button:hover {
                            background-color: #c82333 !important;
                        }
                        </style>
                    """, unsafe_allow_html=True)
                    if st.button("N O ", key=f"no_{st.session_state.no_count}"):
                        st.session_state.no_count += 1
                        st.rerun()
        

if __name__ == "__main__":
    main()