#titulo
#input do chat
#A cada mensagem que o usuaria enviar:
    #mostrar a mensagem que o usuario mandou
    #pegar a mensagem e enviar para uma ia responder
    #exibir a resposta da ia no final na tela

#Vamos usar framework
#streamlit -> apenas com python criar front end e backend
#Vamos usar a ia: OpenAi
#pip install openai streamlit #instalar os pacotes
#para rodar o projeto: streamlit run main.py ou python -m streamlit run main.py


#importar streamlit
import streamlit as st
from openai import OpenAI
#chave de api, acessar:https://platform.openai.com/home
modelo_ia = OpenAI(api_key="")

#Titulo
st.write("# Chatbot com IA - Dev Matheus Leite Lima") #markdown
#cookie que verifica se já existe lista de mensagem  
#se não existir vai criar uma
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = [{"role": "system", "content":"Responder com educação"}]

#exibir todas as mensagens da lista de mensagem
texto_usuario = st.chat_input("Envie sua mensagem") 
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)



if  texto_usuario:
    st.chat_message("user").write(texto_usuario)
    #lista de mensagem
    mensagem_usuario = {"role":"user", "content":texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)
    #Matheus - no input vai aparecer matheus
    # user - vai aparecer um icone
    # assitant - vai aparecer icone do robo

    #resposta ia
    resposta_ia = modelo_ia.chat.completions.create(messages=st.session_state["lista_mensagens"], model="gpt-4o")
    texto_resposta_ia= resposta_ia.choices[0].message.content

    st.chat_message("assistant").write(texto_resposta_ia)
    #lista de mensagem
    mensagem_ia =  {"role":"assistant", "content": texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)

