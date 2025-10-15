import streamlit as st
import random

# Título
st.title("Enem Teste para o Administrador Vinicius Gallardo Ribeiro")

# -------------------------------
# Pergunta 1: Pessoa mais inteligente
# -------------------------------
st.subheader("Escolha a pessoa mais inteligente que você conhece:")

opcao_inteligente = st.radio(
    "Selecione uma opção:",
    ["-- Selecione --", "Einstein", "Tesla", "Da Vinci", "Tio Marco"],
    key="pessoa_inteligente"
)

if opcao_inteligente != "-- Selecione --":
    if opcao_inteligente == "Tio Marco":
        st.success("Parabéns! Você acertou, o Tio Marco é fantástico mesmo .")
    else:
        st.info("Tem uma outra opção mais inteligente.")

st.write("---")

# -------------------------------
# Mini-jogo (número da sorte)
# -------------------------------
st.subheader("Mini-jogo: adivinhe o número secreto (1 a 50) — opcional")

numero_secreto = random.randint(1, 50)
palpite = st.number_input("Digite seu palpite (1-50):", min_value=1, max_value=50, step=1, key="palpite_enem")

if st.button("Verificar palpite", key="btn_verificar_palpite"):
    if palpite == numero_secreto:
        st.success(f"Uau! Você acertou o número secreto: {numero_secreto} 🏆")
    elif palpite < numero_secreto:
        st.info("Tente um número maior! 🔼")
    else:
        st.info("Tente um número menor! 🔽")

st.write("---")

# -------------------------------
# Pergunta 2: Expectativa de vida do Marreco de Brusque
# -------------------------------
st.subheader("Qual a expectativa de vida de um Marreco de Brusque?")

opcao_marreco = st.radio(
    "Escolha a alternativa:",
    ["-- Selecione --", "A: 5 anos", "B: 10 anos", "C: 15 anos", "D: 20 anos"],
    key="marreco_expectativa"
)

if opcao_marreco != "-- Selecione --":
    if opcao_marreco == "D: 20 anos":
        st.success("Parabéns ....voce realmente é especialista em marreco.")
    else:
        st.error("Errou...tem que estudar mais senão não vai passar no ENEM.")

st.write("---")

# -------------------------------
# Pergunta 3: Prato favorito do Vinicius
# -------------------------------
st.subheader("Qual o prato favorito do Vinicius?")

opcao_prato = st.radio(
    "Escolha a alternativa:",
    ["-- Selecione --", "A: Pizza de Abobrinha", "B: Calzone", "C: Camarão", "D: Marreco Frito"],
    key="prato_vinicius"
)

if opcao_prato != "-- Selecione --":
    if opcao_prato == "B: Calzone":
        st.success("Parabéns..o Calzone de Floripa é maravilhoso, como quase todos os dias .")
    else:
        st.error("Errou, esse não é meu prato favorito !")

st.write("---")

# -------------------------------
# Pergunta 4: Esporte favorito do Vinicius
# -------------------------------
st.subheader("Qual o esporte favorito do Vinicius?")

opcao_esporte = st.radio(
    "Escolha a alternativa:",
    ["-- Selecione --", "A: Escalar Montanha com o Sogro", "B: Correr com a Manuela", "C: Ballet Clássico", "D: Futebol"],
    key="esporte_vinicius"
)

if opcao_esporte != "-- Selecione --":
    if opcao_esporte == "A: Escalar Montanha com o Sogro":
        st.success("Acertou, eu adoro escalar com o sogro e quanto mais íngreme e perigoso melhor! 🧗‍♂️⛰️")
    elif opcao_esporte == "B: Correr com a Manuela":
        st.warning("Não gosto de correr com a Manuela, pois ela é mais rápida. 🏃‍♀️💨")
    elif opcao_esporte == "C: Ballet Clássico":
        st.info("Está quase certo: parei momentaneamente as aulas de ballet. Mas pretendo voltar em breve ! 🩰😅")
    elif opcao_esporte == "D: Futebol":
        st.error("Meu ídolo é o Neymar... , mas eu infelzimente não jogo nada! ⚽😂")

st.write("---")
st.write("Created by Marco Fogs")
