import os
import json
import urllib.request

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID", "5608994348")

def enviar_mensaje(mensaje):
    if not TOKEN:
        raise RuntimeError("Falta configurar TELEGRAM_TOKEN")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    datos = json.dumps({
        "chat_id": CHAT_ID,
        "text": mensaje
    }).encode("utf-8")

    solicitud = urllib.request.Request(
        url,
        data=datos,
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(solicitud, timeout=20) as respuesta:
        return json.loads(respuesta.read())

if __name__ == "__main__":
    enviar_mensaje(
        "🐔 ¡Bot River Entradas conectado!\n\n"
        "La conexión con Telegram funciona correctamente."
    )
