import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--log-level=3")

service = Service(r"C:/Users/Admin/Desktop/Projetoaposta/chromedriver.exe")
url = "https://betesporte.bet.br/sports/mobile/sport-league/999/4200000001"

# Regex para pegar apenas "mais/menos de X gols na partida"
pattern = re.compile(r"(mais de|menos de)\s\d+(\.\d+)?\s*gols na partida", re.IGNORECASE)

def get_goals_only_odds():
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.get(url)
    time.sleep(5)  # espera JS carregar

    cards = driver.find_elements(By.CSS_SELECTOR, "div.card.temp1")
    goals_odds = []

    for card in cards:
        try:
            nome = card.find_element(By.CSS_SELECTOR, "div.onlyName span").text.lower()
            
            # Aplicar regex para pegar somente apostas de gols na partida
            if pattern.search(nome):
                odd = card.find_element(By.CSS_SELECTOR, "span.oddValue").text
                tipo = "over" if "mais de" in nome else "under"
                goals_odds.append({"jogo": nome, "odd": float(odd), "tipo": tipo})
        except:
            continue

    driver.quit()
    return goals_odds

# Teste rápido
odds = get_goals_only_odds()
for o in odds:
    print(o)
