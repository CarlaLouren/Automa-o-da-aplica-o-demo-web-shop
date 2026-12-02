from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class WishlistPage(BasePage):
    NOMES_DOS_PRODUTOS = (By.CSS_SELECTOR, ".cart .cart-item-row .product a")
    OPCOES_DO_PRODUTO = (By.CSS_SELECTOR, ".cart .cart-item-row .attributes")
    PRECO_UNITARIO = (By.CSS_SELECTOR, ".cart .cart-item-row .product-unit-price")

    def nomes_dos_produtos(self):
        return [p.text.strip() for p in self.esperar_todos(self.NOMES_DOS_PRODUTOS)]

    def opcoes_do_produto(self):
        return self.esperar_visivel(self.OPCOES_DO_PRODUTO).text.strip()

    def preco_unitario(self):
        texto = self.esperar_visivel(self.PRECO_UNITARIO).text
        return float(texto.replace(",", "").strip())