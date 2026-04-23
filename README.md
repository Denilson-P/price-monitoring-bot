# Price Monitoring Bot (Mercado Livre)

Projeto de automação para monitoramento de preços de produtos no Mercado Livre utilizando Selenium, com comparação de histórico e envio de alertas via Telegram.

## Funcionalidades

* Coleta automática de produtos via web scraping
* Tratamento e padronização de preços
* Comparação com dados anteriores
* Identificação de variação de preço (alta, queda ou igual)
* Envio de alertas no Telegram para quedas de preço
* Armazenamento histórico em CSV
* Registro de logs da aplicação

---

## Tecnologias utilizadas

* Python
* Selenium
* Pandas
* Requests
* Logging

---

## Estrutura do projeto

```
projeto/
│
├── bot/
│   └── scraper.py
│
├── services/
│   ├── comparator.py
│   └── notifier.py
│
├── data/
│   └── df.csv
│
├── logs/
│   └── app.log
│
├── main.py
└── README.md
```

---

## Como executar o projeto

### 1. Clonar o repositório

```
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

---

### 2. Criar e ativar ambiente virtual

```
python -m venv env
```

Windows:

```
env\Scripts\activate
```

---

### 3. Instalar dependências

```
pip install selenium pandas requests
```

---

### 4. Configurar o Telegram

No arquivo `services/notifier.py`, configure:

```
BOT_TOKEN = "SEU_TOKEN"
CHAT_ID = "SEU_CHAT_ID"
```

Para obter:

* Token: criar bot no BotFather
* Chat ID: usar a API getUpdates após enviar mensagem ao bot

---

### 5. Executar o projeto

```
python main.py
```

---

## Como funciona

1. O scraper coleta produtos da página
2. Os dados são transformados e convertidos para formato numérico
3. O sistema compara com o histórico salvo em CSV
4. Identifica variações de preço
5. Envia alerta via Telegram quando há queda
6. Atualiza o histórico de dados

---

## Observações

* O arquivo CSV é utilizado como base histórica para comparação
* O sistema evita duplicação de produtos usando links únicos
* Os links são normalizados para remover tracking
* Logs de execução são salvos automaticamente

---

## Autor

Denilson