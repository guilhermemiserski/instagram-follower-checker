import instaloader
from typing import Set
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_instagram_cookies() -> dict:
    print("Abrindo Instagram para login manual...")
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.add_argument('--disable-notifications')
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        driver.get('https://www.instagram.com/')
        print("\nFaça login no Instagram no navegador que foi aberto.")
        print("O script continuará automaticamente após o login...")
        WebDriverWait(driver, 300).until(
            EC.presence_of_element_located((By.XPATH, "//img[contains(@alt, 'profile picture')]"))
        )
        cookies = driver.get_cookies()
        cookies_dict = {}
        for cookie in cookies:
            if cookie['name'] in ['sessionid', 'ds_user_id', 'csrftoken']:
                cookies_dict[cookie['name']] = cookie['value']
        if 'sessionid' not in cookies_dict:
            raise Exception("Não foi possível obter a sessão do Instagram. Certifique-se de estar logado.")
        return cookies_dict
    except TimeoutException:
        raise Exception("Tempo excedido ao tentar fazer login. Verifique sua conexão.")
    except Exception as e:
        raise Exception(f"Erro ao fazer login: {str(e)}")
    finally:
        driver.quit()

def get_non_followers(username: str) -> Set[str]:
    L = instaloader.Instaloader()
    try:
        cookies = get_instagram_cookies()
        L.context.username = username
        for cookie_name, cookie_value in cookies.items():
            L.context._session.cookies.set(cookie_name, cookie_value, domain='.instagram.com')
        print("\nLogin realizado com sucesso!")
        time.sleep(2)
        profile = instaloader.Profile.from_username(L.context, username)
        print("Obtendo seus seguidores...")
        followers = set(follower.username for follower in profile.get_followers())
        print("Obtendo contas que você segue...")
        following = set(followee.username for followee in profile.get_followees())
        return following - followers
    except Exception as e:
        print(f"Erro: {e}")
        return set()

def main():
    print("Instagram Follower Checker")
    print("-------------------------")
    print("Este script abrirá o Instagram no navegador para você fazer login manualmente.")
    print("O script continuará automaticamente após o login.")
    print("-------------------------\n")
    username = input("Digite seu nome de usuário do Instagram: ")
    non_followers = get_non_followers(username)
    if non_followers:
        print("\nContas que não te seguem de volta:")
        print("-----------------------------------")
        for username in sorted(non_followers):
            print(f"- {username}")
        print(f"\nTotal: {len(non_followers)} contas")
    else:
        print("\nNenhuma conta encontrada ou ocorreu um erro.")

if __name__ == "__main__":
    main() 