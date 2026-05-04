# Website_monitor

Uno script Python automatizzato che monitora la pagina delle offerte di lavoro di Amazon (Castel San Giovanni) sul portale Gi Group e invia una notifica Telegram quando lo stato delle posizioni aperte cambia.

Funzionalità:

Scraping Automatico: Controlla periodicamente il contenuto della pagina web.
Rilevamento Cambiamenti: Identifica se la frase "Attualmente non ci sono posizioni aperte" scompare o cambia.
Notifiche Telegram: Invia un messaggio immediato tramite Bot API in caso di aggiornamenti.
Esecuzione Continua: Lo script resta attivo e interroga il sito ogni ora.

🛠️ Requisiti:

Python 3.x
Un Bot Telegram (creabile tramite @BotFather)

📦 Installazione:

1) Clona il repository:
  git clone https://github.com/tuo-username/nome-repo.git
  cd nome-repo
  
2) Installa le dipendenze:
  pip install requests beautifulsoup4 python-dotenv

3) Configura le variabili d'ambiente:
Crea un file chiamato dati.env nella root del progetto e inserisci le tue credenziali:

Snippet di codice:
    TOKEN=il_tuo_telegram_bot_token
    CHAT_ID=il_tuo_chat_id_personale
   

 🖥️ Utilizzo
Per avviare il monitoraggio, esegui semplicemente:
  python nome_tuo_script.py

Lo script invierà un messaggio di "prova" su Telegram per confermare l'avvio e poi eseguirà un controllo ogni 60 minuti.



