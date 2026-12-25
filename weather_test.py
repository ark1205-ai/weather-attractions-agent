import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        data = response.json()
        current = data["current_condition"][0]

        return {
            "city": city,
            "temperature": int(current["temp_C"]),
            "description": current["weatherDesc"][0]["value"]
        }

    except requests.exceptions.RequestException:
        return {
            "city": city,
            "error": "天气查询失败：网络连接、超时或HTTP错误。"
        }

if __name__ == "__main__":
    city = input("请输入城市英文名，例如 Shanghai：")
    weather = get_weather(city)

    print(weather["temperature"])
    print(weather["description"])