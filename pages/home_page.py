from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    CAMPO_PESQUISA = (By.ID, "small-searchterms")
    BOTAO_PESQUISAR = (By.CSS_SELECTOR, "input.search-box-button")
    MENU_COMPUTERS = (By.CSS_SELECTOR, ".top-menu > li > a[href='/computers']")
    LINK_REGISTER = (By.CSS_SELECTOR, ".header-links .ico-register")

    def abrir_home(self):
        self.abrir()

    def pesquisar(self, termo):
        self.digitar(self.CAMPO_PESQUISA, termo)
        self.clicar(self.BOTAO_PESQUISAR)

    def clicar_categoria_computers(self):
        self.clicar(self.MENU_COMPUTERS)

    def clicar_register(self):
        self.clicar(self.LINK_REGISTER)