# 🤖 Kaique AI Assistant

Chatbot inteligente desenvolvido com **Python**, **Streamlit** e **OpenAI**, criado como projeto de portfólio para demonstrar habilidades em desenvolvimento de aplicações com IA, integração de APIs e experiência do usuário.

---

## 🚀 Demonstração

Aplicação interativa de chat onde o usuário pode conversar com uma IA especializada em tecnologia e programação, com histórico persistente durante a sessão.

---

## 🧠 Funcionalidades

- 💬 Interface de chat em tempo real
- 🤖 Integração com a API da OpenAI
- 🗂️ Histórico de mensagens com `session_state`
- 🎨 Layout personalizado com CSS
- 🔐 Uso seguro da API Key via variável de ambiente
- 🧹 Botão para limpar conversa
- 📱 Interface simples, clara e responsiva

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Streamlit**
- **OpenAI API**
- **HTML / CSS (customização visual)**

---

## 📂 Estrutura do Projeto

## 📂 Estrutura do Projeto

📁 chatbot-streamlit-openai  
├── main.py              # Código principal do chatbot  
├── requirements.txt     # Dependências do projeto  
├── README.md            # Documentação do projeto  

## ⚙️ Como Executar o Projeto

### 1️⃣ Clonar o repositório
Abra o terminal e execute os comandos abaixo: 
git clone https://github.com/vianakaique12/Chatbot-Inteligente-com-OpenAI-e-Streamlit.git

### 2️⃣ Instalar dependências

pip install -r requirements.txt

### 3️⃣ Configurar a variável de ambiente da OpenAI (Windows)
setx OPENAI_API_KEY "sua_api_key_aqui"

### 4️⃣ Executar a aplicação
streamlit run main.py