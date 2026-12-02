from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RecentlyViewedPage(BasePage):
    NOMES_DOS_PRODUTOS = (By.CSS_SELECTOR, ".product-item .product-title a")

    def nomes_dos_produtos(self):
        return [p.text.strip() for p in self.esperar_todos(self.NOMES_DOS_PRODUTOS)]