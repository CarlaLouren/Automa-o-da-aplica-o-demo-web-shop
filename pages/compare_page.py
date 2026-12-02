from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ComparePage(BasePage):
    NOMES_DOS_PRODUTOS = (By.CSS_SELECTOR, ".compare-products-table .product-name a")
    CELULAS_DE_PRECO = (By.CSS_SELECTOR, ".compare-products-table .product-price td")
    LINK_LIMPAR_LISTA = (By.CSS_SELECTOR, "a.clear-list")

    def nomes_dos_produtos(self):
        return [n.text.strip() for n in self.esperar_todos(self.NOMES_DOS_PRODUTOS)]

    def precos_dos_produtos(self):
        celulas = self.esperar_todos(self.CELULAS_DE_PRECO)[1:]
        return [float(c.text.replace(",", "").strip()) for c in celulas]

    def link_limpar_lista_visivel(self):
        return self.esperar_visivel(self.LINK_LIMPAR_LISTA).is_displayed()