print("Progetto avviato.")
from dotenv import load_dotenv
import os

load_dotenv("dati.env")

import requests
from bs4 import BeautifulSoup
import time
old_value = None
actual_value = None
url = "https://www.gigroup.it/lavoro/aziende-che-assumono/amazon/amazon-castel-san-giovanni/?gad_source=1&gad_campaignid=15316983100&gclid=Cj0KCQjw-pHPBhCdARIsAHXYWP_d9OJX2G-g4rBrOam_1pIChtyJXdYtlau7feuli-o-UrkIUUisDsAaApGnEALw_wcB"
TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
print(CHAT_ID)
def send_telegram(msg):
	URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
	requests.post(URL, data={"chat_id": CHAT_ID, "text": msg})

send_telegram("prova")
def get_value():
	try:
		headers={
				"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
			}
		response = requests.get(url, headers = headers)
		print(f"Status code:{response.status_code}")
		if response.status_code != 200:
			return f"Errore: Sito non raggiungibile (Status {response.status_code})"
		soup = BeautifulSoup(response.text, "html.parser")
		container = soup.find(id="page-content-element-9CFAAE0C-0B98-4613-9488-8A2A3916E9E4")
		if not container:
			return None
		testo_estratto = container.get_text(strip=True)
		#print(f"Ecco cosa hai trovato: {testo_estratto}")

		if "Attualmente non ci sono posizioni aperte." in testo_estratto:
			print("trovato in testo estratto")
			actual_value = 1
		else:
			print("non trovato in testo estratto")
			actual_value = 0
	except Exception as e:
		return f"Errore impevisto: {e}"
	return actual_value


while True:
	actual_value = get_value()
	if old_value and actual_value != old_value:
		send_telegram("cambiamento rilevato")
	old_value = actual_value
	time.sleep(60*60)
