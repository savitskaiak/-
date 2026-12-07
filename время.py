import requests
from bs4 import BeautifulSoup as BS

HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# Список из 4 городов (Бишкек первый)
CITIES = [
    ('Бишкек', 'https://www.timeanddate.com/worldclock/kyrgyzstan/bishkek'),
    ('Москва', 'https://www.timeanddate.com/worldclock/russia/moscow'),
    ('Лондон', 'https://www.timeanddate.com/worldclock/uk/london'),
    ('Нью-Йорк', 'https://www.timeanddate.com/worldclock/usa/new-york'),
]


def get_html(url):
    return requests.get(url, headers=HEADERS, timeout=10)


def get_city_time(html):
    bs = BS(html, features='html.parser')
    time_tag = bs.find('span', id='ct')
    date_tag = bs.find('span', id='ctdat')

    current_time = time_tag.get_text(strip=True) if time_tag else 'Не найдено'
    current_date = date_tag.get_text(strip=True) if date_tag else ''
    return current_time, current_date


def parsing_worldclock():
    results = []
    for city_name, url in CITIES:
        response = get_html(url)
        if response.status_code == 200:
            time_str, date_str = get_city_time(response.text)
            results.append({
                'city': city_name,
                'time': time_str,
                'date': date_str
            })
        else:
            raise Exception(f'Ошибка парсинга для {city_name}! Код: {response.status_code}')
    return results


if __name__ == '__main__':
    clock_data = parsing_worldclock()
    for item in clock_data:
        print(f"{item['city']}: {item['time']} ({item['date']})")