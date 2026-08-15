import streamlit as st
import random
import string

# Configuração da página
st.set_page_config(
    page_title="Gerador de Senhas",
    page_icon="🔐",
    layout="centered"
)

# Título
st.title("🔐 Gerador de Senhas")
st.write("Gere uma senha segura e personalizada.")

# Configurações
tamanho = st.slider(
    "Tamanho da senha",
    min_value=4,
    max_value=50,
    value=12
)

usar_maiusculas = st.checkbox(
    "Incluir letras maiúsculas",
    value=True
)

usar_minusculas = st.checkbox(
    "Incluir letras minúsculas",
    value=True
)

usar_numeros = st.checkbox(
    "Incluir números",
    value=True
)

usar_simbolos = st.checkbox(
    "Incluir símbolos",
    value=True
)

# Botão para gerar
if st.button("🎲 Gerar senha", use_container_width=True):

    caracteres = ""

    if usar_maiusculas:
        caracteres += string.ascii_uppercase

    if usar_minusculas:
        caracteres += string.ascii_lowercase

    if usar_numeros:
        caracteres += string.digits

    if usar_simbolos:
        caracteres += string.punctuation

    if not caracteres:
        st.error("Selecione pelo menos uma opção de caracteres.")
    else:
        senha = "".join(
            random.choice(caracteres)
            for _ in range(tamanho)
        )

        st.success("Senha gerada com sucesso!")

        st.code(senha, language=None)

        st.info(
            f"Sua senha possui {len(senha)} caracteres."
        )