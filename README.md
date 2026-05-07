# 📬 Pipeline de Feedback Semanal Automatizado

Automação de envio de e-mails personalizados para clientes de uma assessoria de negociação veicular fictícia (**Atlas Assessoria** — projeto de portfólio).

> ⚠️ **Aviso:** Este projeto foi desenvolvido com base em uma demanda real do ambiente de trabalho e adaptado para fins de portfólio. Todos os dados, nomes e credenciais são fictícios.

---

## 🧩 Problema

Uma assessoria de negociação veicular precisava enviar, toda semana, um e-mail individualizado para cada cliente com:
- O status atual da negociação (desconto conquistado até o momento)
- Informações sobre existência ou não de processo de busca e apreensão

O processo era feito **manualmente**, e-mail por e-mail, consumindo horas da equipe e gerando inconsistências nas informações enviadas.

---

## 💡 Solução

Script Python que automatiza todo o fluxo:

1. Lê uma planilha Excel com os dados dos clientes
2. Aplica regras de negócio para classificar o status processual de cada cliente
3. Gera um e-mail HTML personalizado para cada um
4. Realiza o envio via SMTP com logo da empresa embutido
5. Registra o resultado de cada envio em um log Excel

---

## 📊 Impacto

| Antes | Depois |
|-------|--------|
| Envio manual e-mail por e-mail | Envio automático para toda a base |
| ~8h semanais de trabalho manual | Execução completa em minutos |
| Risco de erros e inconsistências | Padronização total das informações |
| Sem rastreabilidade | Log completo de cada envio gerado automaticamente |

---

## 🗂️ Estrutura do Projeto

```
📁 pipeline-feedback-semanal/
├── 📄 enviar_feedbacks.py      # Script principal
├── 📄 feedback_atlas.html      # Template HTML do e-mail
├── 📄 clientes_veiculo.xlsx    # Planilha de entrada (não incluída — dados fictícios)
├── 📄 log_feedback_veiculo.xlsx# Log de envios gerado automaticamente
├── 📄 .env.example             # Modelo de configuração de credenciais
├── 📄 .gitignore               # Arquivos ignorados pelo Git
└── 📄 README.md
```

---

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SMTP](https://img.shields.io/badge/SMTP-Email-DD4B39?style=for-the-badge&logo=gmail&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)

---

## ⚙️ Como executar

### 1. Clone o repositório
```bash
git clone https://github.com/renannscamara/pipeline-feedback-semanal.git
cd pipeline-feedback-semanal
```

### 2. Instale as dependências
```bash
pip install pandas openpyxl python-dotenv
```

### 3. Configure as credenciais
Renomeie `.env.example` para `.env` e preencha com seus dados:
```
EMAIL_ORIGEM=seuemail@gmail.com
SENHA_APP=sua_senha_de_app_gmail
```
> Para criar uma senha de app no Gmail: [Acesse aqui](https://myaccount.google.com/apppasswords)

### 4. Prepare a planilha
Crie um arquivo `clientes_veiculo.xlsx` com as colunas:

| CLIENTE | CONTRATO | EMAIL | PROCESSO | PARCELAS EM ATRASO | DESCONTO |
|---------|----------|-------|----------|--------------------|----------|

### 5. Execute
```bash
python enviar_feedbacks.py
```

---

## 📋 Regras de negócio aplicadas

- Se `PROCESSO = "NÃO"` e `PARCELAS EM ATRASO > 2` → o cliente é reclassificado como `"SIM (SIGILO)"` automaticamente
- Se houver desconto registrado na planilha, o valor é inserido no corpo do e-mail
- Um log Excel é gerado ao final com status de cada envio (`Enviado` ou `Erro`)

---

## 👤 Autor

**Renan Câmara** — [LinkedIn](https://linkedin.com/in/renannicacio) · [GitHub](https://github.com/renannscamara)
