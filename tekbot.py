import streamlit as st
from langchain_ollama import OllamaLLM
from prompts import advanced_prompt
from memory_manager import store_conversation, load_conversations, get_memory
from auth import authenticate, register_user
from streamlit_extras.add_vertical_space import add_vertical_space
import uuid

# Sayfa ayarı
st.set_page_config(page_title="🧙‍♂️ ÇatÇat Chat Bot", layout="wide")

# Model başlat
model = OllamaLLM(model="llama3:8b")

user_id = st.session_state.get("user_email", st.session_state.get("session_id", str(uuid.uuid4())))
memory = get_memory(user_id)

# Oturum yönetimi
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "register_mode" not in st.session_state:
    st.session_state.register_mode = False

# STİL 
st.markdown("""
    <style>
        .auth-box {
            background-color: #f7f7f9;
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 0 8px rgba(0,0,0,0.05);
            width: 50%;
            max-width: 100px;
            margin: auto;
        }
        .auth-title {
            text-align: center;
            margin-bottom: 1rem;
        }
        .auth-btn {
            width: 100%;
            background-color: #0066cc;
            color: white;
            border: none;
            padding: 0.5rem;
            border-radius: 8px;
        }
        .auth-btn:hover {
            background-color: #005bb5;
        }
        .switch-link {
            text-align: center;
            margin-top: 1rem;
            color: #555;
        }
    </style>
""", unsafe_allow_html=True)

# GİRİŞ / KAYIT UI 
if not st.session_state.authenticated:
    with st.container():
        st.markdown('<h2 class="auth-title">🧙‍♂️ ÇatÇat Chat Bot Hoşgeldiniz..</h2>', unsafe_allow_html=True)

        if st.session_state.register_mode:
            st.markdown('<h3 class="auth-title">📝 Kayıt Ol</h3>', unsafe_allow_html=True)
            new_email = st.text_input("📧 Email", key="new_email")
            new_password = st.text_input("🔑 Şifre", type="password", key="new_pass")
            new_password2 = st.text_input("🔁 Şifre Tekrar", type="password", key="new_pass2")

            if st.button("✅ Hesap Oluştur", use_container_width=True):
                if new_password != new_password2:
                    st.error("Şifreler eşleşmiyor.")
                elif register_user(new_email, new_password):
                    st.success("Kayıt başarılı. Giriş yapabilirsiniz.")
                    st.session_state.register_mode = False
                    st.rerun()
                else:
                    st.error("Bu email zaten kayıtlı.")

            st.markdown('<div class="switch-link">Zaten hesabınız var mı? <a href="#" onclick="window.location.reload()">Giriş Yap</a></div>', unsafe_allow_html=True)

        else:
            st.markdown('<h3 class="auth-title">🔐 Giriş Yap</h3>', unsafe_allow_html=True)
            email = st.text_input("📧 Email", key="login_email")
            password = st.text_input("🔑 Şifre", type="password", key="login_pass")

            if st.button(" Giriş Yap", use_container_width=True):
                if authenticate(email, password):
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Hatalı email veya şifre.")

            if st.button(" Kayıt Ol", use_container_width=True):
                st.session_state.register_mode = True
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
        st.stop()


def login_register_ui():
    st.markdown("""
        <style>
            .login-container {
                max-width: 400px;
                margin: auto;
                padding: 2rem;
                border-radius: 10px;
                background-color: #1e1e1e;
                color: white;
            }
            .stTextInput>div>div>input {
                background-color: #333;
                color: white;
            }
            .stPasswordInput>div>div>input {
                background-color: #333;
                color: white;
            }
            .stButton>button {
                width: 100%;
                border-radius: 8px;
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
            }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown("## 👋 Hoşgeldiniz!", unsafe_allow_html=True)
    st.markdown("### Lütfen giriş yapın veya kayıt olun", unsafe_allow_html=True)

    email = st.text_input("📧 Email")
    password = st.text_input("🔑 Şifre", type="password")

    login_col, register_col = st.columns(2)
    with login_col:
        if st.button(" Giriş Yap"):
            if email and password:
                st.session_state.is_logged_in = True
                st.success("Giriş başarılı!")
            else:
                st.warning("Lütfen tüm alanları doldurun.")

    with register_col:
        if st.button(" Kayıt Ol"):
            if email and password:
                st.session_state.is_logged_in = True
                st.success("Kayıt başarılı!")
            else:
                st.warning("Lütfen tüm alanları doldurun.")

    st.markdown('</div>', unsafe_allow_html=True)

# SOHBET PANELİ

# Oturum başlat
if "conversations" not in st.session_state:
    st.session_state.conversations = load_conversations()

if "active_chat_id" not in st.session_state or st.session_state.active_chat_id is None:
    new_id = str(uuid.uuid4())[:8]
    st.session_state.conversations[new_id] = {"title": "Yeni Sohbet", "messages": []}
    st.session_state.active_chat_id = new_id

# ANA BAŞLIK
st.title("🧙‍♂️ ÇatÇat Chat Bot")

# SIDEBAR
with st.sidebar:
    st.markdown("### 🛠️ Sohbet Kontrolleri")
    col1, col2 = st.columns(2)

    with col1:
        if st.button("➕ Yeni Sohbet", use_container_width=True):
            new_id = str(uuid.uuid4())[:8]
            st.session_state.conversations[new_id] = {"title": "Yeni Sohbet", "messages": []}
            st.session_state.active_chat_id = new_id
            st.rerun()

    with col2:
        if st.button("🗑️ Tüm Sohbetleri Sil", type="primary", use_container_width=True):
            st.session_state.conversations = {}
            st.session_state.active_chat_id = None
            store_conversation(st.session_state.conversations)
            st.rerun()

    st.markdown("---")

    st.markdown("### 💬 Sohbetler")

    search_query = st.text_input("🔍 Sohbetlerde Ara", placeholder="Sohbet başlığı girin...")
    st.markdown("---")
    
    # Arama filtresi uygulama
    filtered_conversations = {
        chat_id: chat_data for chat_id, chat_data in st.session_state.conversations.items()
        if search_query.lower() in chat_data["title"].lower()
    }

    def truncate_title(title, max_length=22):
        if len(title) <= max_length:
            return title
        return title[:max_length - 3] + "..."


    for chat_id, chat_data in filtered_conversations.items():

        is_editing = st.session_state.get(f"editing_{chat_id}", False)

        row = st.columns([0.85, 0.15])

        with row[0]:
            if is_editing:
                new_title = st.text_input(
                    label="",
                    value=chat_data["title"],
                    key=f"input_{chat_id}",
                    label_visibility="collapsed"
                )

                if new_title.strip() != "":
                    st.session_state.conversations[chat_id]["title"] = new_title
                    st.session_state[f"editing_{chat_id}"] = False
                    store_conversation(st.session_state.conversations)
                    st.rerun()
            else:
                short_title = truncate_title(chat_data["title"])
                if st.button(short_title, key=f"chat_{chat_id}", use_container_width=True):

                     st.session_state.active_chat_id = chat_id
                     st.rerun()


        with row[1]:
            if st.button("❌", key=f"delete_{chat_id}", use_container_width=True):
                del st.session_state.conversations[chat_id]
                if st.session_state.active_chat_id == chat_id:
                    st.session_state.active_chat_id = None
                store_conversation(st.session_state.conversations)
                st.rerun()

    st.markdown("---")
    if st.button("🚪 Çıkış Yap", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.login_error = ""
        st.rerun()

# SOHBET ALANI
if not st.session_state.active_chat_id:
    st.info("Sol menüden bir sohbet seçin veya yeni bir sohbet başlatın.")
    st.stop()

chat_data = st.session_state.conversations[st.session_state.active_chat_id]
chat_history = chat_data["messages"]

for msg in chat_history:
    with st.chat_message("user"):
        st.markdown(msg["soru"])
    with st.chat_message("assistant"):
        st.markdown(msg["cevap"])

user_input = st.chat_input("Bir soru sorun...")

current_chat = st.session_state.conversations[st.session_state.active_chat_id]

if user_input:
    with st.chat_message("user"):
            st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("🤖 ÇatÇat düşünüyor..."):
                prompt = advanced_prompt(user_input)
                response = model.invoke(prompt)
                st.markdown(response)

    chat_history.append({"soru": user_input, "cevap": response})
    current_chat["messages"] = chat_history

# Otomatik başlık atama
    if current_chat["title"] == "Yeni Sohbet" and len(chat_history) == 1:
        short_title = user_input.strip()
        short_title = short_title[:30] + "..." if len(short_title) > 30 else short_title
        current_chat["title"] = short_title
        st.rerun()

    

