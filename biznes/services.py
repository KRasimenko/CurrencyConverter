import os
import requests
from datetime import datetime
from dotenv import load_dotenv
from db import save_rates, get_rate, get_last_update_db


load_dotenv()
API_KEY = os.getenv("API_KEY")

def update_rates():
    """
    Запрашивает актуальные курсы с exchangeratesapi.io и сохраняет в БД
    """
    url = "https://api.exchangeratesapi.io/v1/latest"  # https!
    params = {"access_key": API_KEY}

    try:
        response = requests.get(url, params=params)
        data = response.json()
        print("FULL API RESPONSE:", data)  

        
        if not data.get("success", False):
            print("Ошибка API:", data.get("error"))
            return "Ошибка API"

        rates = data.get("rates", {})
        if not rates:
            print("API не вернул курсы")
            return "Нет курсов"

        # Бесплатный тариф — базовая валюта EUR
        # Добавляем её явно в rates, чтобы convert работал
        rates["EUR"] = 1.0

        now = datetime.now().isoformat()
        save_rates(rates, now)

        print("Курсы успешно обновлены ✅")
        print("Список валют в БД:", list(rates.keys()))
        return "Курсы обновлены"

    except Exception as e:
        print("Ошибка при запросе API:", e)
        return "Ошибка запроса"

def convert_currency(from_cur, to_cur, amount):
    """
    Конвертирует сумму из from_cur в to_cur на основе курсов из БД
    """
    from_cur = from_cur.upper()
    to_cur = to_cur.upper()

    r1 = get_rate(from_cur)
    r2 = get_rate(to_cur)

    print("RATES:", from_cur, r1, to_cur, r2)

    if r1 is None or r2 is None:
        return None  # валюта не найдена

    # Формула конвертации
    result = round(amount * (r2 / r1), 2)
    return result

def get_last_update():
    """
    Возвращает дату и время последнего обновления курсов
    """
    return get_last_update_db()
