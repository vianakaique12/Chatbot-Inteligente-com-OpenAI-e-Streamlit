# Titulo
# Input do chat(Campo de Mensagem)
# A cada mensagem que o usuário enviar
    # Mostrar a mensagem que o usuário mostrou no chat
    # Pegar a pergunta e enviar para uma IA responder
    # Exibir a resposta da IA na tela

# A IA que vamos usar é a OpenAI

import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Chatbot com IA",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

import os

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("❌ API Key da OpenAI não encontrada. Verifique a variável de ambiente.")
    st.stop()

modelo_ia = OpenAI(api_key=api_key)

st.markdown(
    """
    <div style="text-align:center; margin-bottom: 20px;">
        <h1 style="color:#38bdf8;">🤖 Kaique AI Assistant</h1>
        <p style="color:#94a3b8;">
            Chatbot inteligente · Streamlit · OpenAI
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <hr>
    <p style="text-align:center; color:#64748b; font-size: 12px;">
        © 2026 · Kaique Viana · Projeto de Portfólio
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
    }

    h1 {
        color: #2563eb;
    }

    .stChatMessage {
        border-radius: 12px;
        padding: 10px;
        margin-bottom: 10px;
    }

    .stChatMessage.user {
        background-color: #e0e7ff;
    }

    .stChatMessage.assistant {
        background-color: #ffffff;
        border-left: 3px solid #2563eb;
    }

    section[data-testid="stSidebar"] {
        background-color: #f1f5f9;
    }

    button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = [
        {
            "role": "system",
            "content": (
                "Você é um assistente educado, claro e objetivo, "
                "especialista em tecnologia e programação."
            )
        }
    ]

# 👉 MENSAGEM INICIAL DO BOT (AQUI 👇)


if "mensagem_inicial_mostrada" not in st.session_state:
    st.session_state["mensagem_inicial_mostrada"] = False

if (
    len(st.session_state["lista_mensagens"]) == 1
    and not st.session_state["mensagem_inicial_mostrada"]
):
    st.chat_message("assistant").write(
        "Olá! 👋 Sou seu assistente de tecnologia. Em que posso ajudar?"
    )
    st.session_state["mensagem_inicial_mostrada"] = True




st.markdown("### 💬 Conversa")


# Mostrar histórico
for mensagem in st.session_state["lista_mensagens"]:
    if mensagem["role"] != "system":
        st.chat_message(mensagem["role"]).write(mensagem["content"])

# Input do usuário
texto_usuario = st.chat_input("Digite sua mensagem")

if texto_usuario:
    # Mensagem do usuário
    st.chat_message("user").write(texto_usuario)
    st.session_state["lista_mensagens"].append(
        {"role": "user", "content": texto_usuario}
    )

    # Spinner + IA
    with st.spinner("🤖 A IA está pensando..."):
        resposta_ia = modelo_ia.chat.completions.create(
            model="gpt-4.1",
            messages=st.session_state["lista_mensagens"]
        )

    texto_resposta_ia = resposta_ia.choices[0].message.content

    # Mostrar resposta
    st.chat_message("assistant").write(texto_resposta_ia)

    # Salvar resposta
    st.session_state["lista_mensagens"].append(
        {"role": "assistant", "content": texto_resposta_ia}
    )



with st.sidebar:
    st.markdown("## ⚙️ Menu")
    st.markdown("Configurações do chatbot")

    st.markdown("---")

    if st.button("🗑️ Limpar conversa"):
        st.session_state["lista_mensagens"] = []
        st.rerun()

    st.markdown("---")

    st.markdown("### 👨‍💻 Sobre")
    st.markdown(
        """
        **Autor:** Kaique Viana  
        **Tecnologias:** Python · Streamlit · OpenAI  
        **Objetivo:** Projeto de portfólio
        """
    )


