import requests
import time

while True:
    log = {
        "message": "log from python app",
        "level": "info"
    }

    try:
        requests.post("http://localhost:8080/app.log", json=log)
        print("Log sent:", log)
    except Exception as e:
        print("Error:", e)

    time.sleep(5)