from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    URL_BASE = "https://demowebshop.tricentis.com/"

    TITULO_PAGINA = (By.CSS_SELECTOR, ".page-title h1")
    BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb")
    LINK_CARRINHO = (By.CSS_SELECTOR, ".header-links .ico-cart")
    LINK_WISHLIST = (By.CSS_SELECTOR, ".header-links .ico-wishlist")
    NOTIFICACAO = (By.CSS_SELECTOR, "#bar-notification .content")
    FECHAR_NOTIFICACAO = (By.CSS_SELECTOR, "#bar-notification .close")
    LINK_VISTOS_RECENTEMENTE = (By.CSS_SELECTOR, ".footer a[href='/recentlyviewedproducts']")
    LINK_CONTA = (By.CSS_SELECTOR, ".header-links .account")
    LINK_LOGOUT = (By.CSS_SELECTOR, ".header-links .ico-logout")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def abrir(self, caminho=""):
        self.driver.get(f"{self.URL_BASE}{caminho}")

    def esperar_visivel(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def esperar_clicavel(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def esperar_todos(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def esperar_url(self, url):
        self.wait.until(EC.url_to_be(url))

    def clicar(self, locator):
        self.esperar_clicavel(locator).click()

    def digitar(self, locator, texto):
        campo = self.esperar_visivel(locator)
        campo.clear()
        campo.send_keys(texto)

    def url_atual(self):
        return self.driver.current_url

    def titulo_da_pagina(self):
        return self.esperar_visivel(self.TITULO_PAGINA).text.strip()

    def breadcrumb(self):
        texto = self.esperar_visivel(self.BREADCRUMB).text
        return " ".join(texto.split()).upper()

    def mensagem_da_notificacao(self):
        return self.esperar_visivel(self.NOTIFICACAO).text.strip()

    def fechar_notificacao(self):
        self.clicar(self.FECHAR_NOTIFICACAO)
        self.wait.until(EC.invisibility_of_element_located(self.NOTIFICACAO))

    def texto_do_carrinho_no_cabecalho(self, esperado):
        self.wait.until(lambda d: esperado in d.find_element(*self.LINK_CARRINHO).text)
        return " ".join(self.driver.find_element(*self.LINK_CARRINHO).text.split())

    def abrir_carrinho(self):
        self.clicar(self.LINK_CARRINHO)

    def texto_da_wishlist_no_cabecalho(self, esperado):
        self.wait.until(lambda d: esperado in d.find_element(*self.LINK_WISHLIST).text)
        return " ".join(self.driver.find_element(*self.LINK_WISHLIST).text.split())

    def abrir_wishlist(self):
        self.clicar(self.LINK_WISHLIST)

    def abrir_produtos_vistos_recentemente(self):
        self.clicar(self.LINK_VISTOS_RECENTEMENTE)

    def email_da_conta_no_cabecalho(self):
        return self.esperar_visivel(self.LINK_CONTA).text.strip()

    def link_logout_visivel(self):
        return self.esperar_visivel(self.LINK_LOGOUT).is_displayed()