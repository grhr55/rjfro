import time
import requests
from pymongo import MongoClient

sites = [
    {
        "name": "Site1",
        "api": "https://fourfeef.onrender.com/avto/darc",
        "mongo_uri": "mongodb+srv://Ros:1234@cluster0.oy2npye.mongodb.net/Ros?retryWrites=true&w=majority&appName=Cluster0"
    },
    {
        "name": "Site2",
        "api": "https://iefhie.onrender.com/portfol/porf",
        "mongo_uri": "mongodb+srv://Rostik:1234@cluster0.gtudrbn.mongodb.net/Rost?retryWrites=true&w=majority&appName=Cluster0"
    },
]

PING_INTERVAL = 300  # 5 минут

def ping_mongo(uri):
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")  # простая проверка
        return True
    except:
        return False

def ping_api(url):
    try:
        res = requests.get(url, timeout=30)
        return res.status_code == 200
    except:
        return False

while True:
    for site in sites:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Проверка сайта {site['name']}")

        if ping_api(site['api']):
            print(f"{site['name']} API OK")
        else:
            print(f"{site['name']} API ПРОБЛЕМА")

        if ping_mongo(site['mongo_uri']):
            print(f"{site['name']} MongoDB OK")
        else:
            print(f"{site['name']} MongoDB ПРОБЛЕМА")

    print(f"Ждём {PING_INTERVAL} секунд до следующей проверки...\n")
    time.sleep(PING_INTERVAL)

    
