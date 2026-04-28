import requests
from bs4 import BeautifulSoup
import re
from config import HEADERS, PROXY

def obter_preco(url):
    try:
        kwargs = {
            "headers": HEADERS,
            "timeout": 10
        }

        if PROXY:
            kwargs["proxies"] = {
                "http": PROXY,
                "https": PROXY
            }

        response = requests.get(url, **kwargs)

        if response.status_code != 200:
            print("Erro:", response.status_code)
            return None

        html = response.text

        soup = BeautifulSoup(html, "html.parser")
        preco_meta = soup.find("meta", {"itemprop": "price"})

        if preco_meta:
            return float(preco_meta["content"])

        match = re.search(r'"price":\s*([0-9]+\.?[0-9]*)', html)
        if match:
            return float(match.group(1))

        return None

    except Exception as e:
        print("Erro scraping:", e)
        return None