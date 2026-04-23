import requests


BOT_TOKEN = "SEU_TOKEN"
CHAT_ID = "SEU_ID"


def send_telegram(df_drops):
    if df_drops.empty:
        print("Nenhuma queda de preço.")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    message = "📉 Queda de preço detectada!\n\n"

    for _, row in df_drops.iterrows():
        message += (
            f"Produto: {row['title']}\n"
            f"Atual: {row['price_float_new']}\n"
            f"Antes: {row['price_float_old']}\n"
            f"Diferença: {row['price_diff']:.2f}\n"
            f"{row['link']}\n"
            f"----------------------\n"
        )

    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("Mensagem enviada no Telegram!")
    else:
        print("Erro:", response.text)