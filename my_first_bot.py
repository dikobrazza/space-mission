import os
import threading
import time
from datetime import datetime
import telebot
TOKEN = "8894582529:AAEX6k7cfgr_I2HWTI1eusvsbpSLiaZ2LzM" # Мой токен 
bot = telebot.TeleBot(TOKEN) 
DB_FILE = "user_times.txt"
def load_reminders():
    reminders = []
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                # Формат в файле: chat_id;HH:MM;действие
                if ";" in line:
                    parts  = line.split(";", 2)
                    if len(parts) == 3:
                        reminders.append({
                            "chat_id": int(parts[0]),
                            "time": parts[1],
                            "action": parts[2]
                        })
    return reminders
def save_reminder(chat_id, time_str, action):
    with open(DB_FILE, "a", enconding="utf-8") as f:
        f.write(f"{chat_id};{time_str};{action}\n")

        