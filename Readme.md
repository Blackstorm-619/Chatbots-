#  WhatsApp & Telegram AI ChatBots

This repository contains two powerful messaging bots built with Python:
-  A WhatsApp GPT Chatbot using Flask, Twilio, and OpenAI
-  A Telegram Utility Bot with multi-functional commands like weather, quotes, crypto prices, and more


##  Features

###  Telegram Bot
- '/start' – Welcome message  
- '/help' – List of available commands  
- '/time' – Current time  
- '/quote' – Motivational quote  
- '/crypto <symbol>' – Live crypto price (e.g., BTC, ETH)  
- '/weather <city>' – Weather info (e.g., Delhi, London)  
- '/news' – Latest news headlines  
- '/today' – Current date and weekday  
- '/fact' – Fun random fact  

###  WhatsApp Bot
- Uses OpenAI's GPT model to reply to user messages on WhatsApp  
- Built with Flask, Twilio Webhook, and OpenAI API  
- Can be deployed using 'ngrok' or hosted backend  

##  Tech Stack

- Python  
- Flask  
- python-telegram-bot  
- Twilio WhatsApp API  
- OpenAI API  
- Ngrok (for local testing)  
- Requests, dotenv, feedparser, datetime  


##  Environment Variables

Add a '.env' file in both folders:

For Telegram Bot:
TELEGRAM_BOT_TOKEN=your_bot_token_here


For WhatsApp Bot:
OPENAI_API_KEY=your_openai_api_key
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token


>  '.env' is excluded from Git using '.gitignore'

---

##  Project Structure

  whatsapp-gpt-chatbot
├── telegram-bot/
│ ├── telegrambot.py
│ ├── .env
│ └── requirements.txt
├── whatsapp-bot/
│ ├── app.py
│ ├── .env
│ └── requirements.txt
├── .gitignore
└── README.md



##  How to Run

### Telegram Bot

cd telegram-bot
python telegrambot.py

### WhatsApp Bot

cd whatsapp-bot
python app.py

use ngrok to expose your local server
ngrok http 5000


AUTHOR
Annant Pathak
https://www.linkedin.com/in/annant-pathak/

⭐ Show Some Love
If you found this useful, drop a ⭐ on the repo or connect with me on LinkedIn!
