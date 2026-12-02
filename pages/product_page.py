from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductPage(BasePage):
    PROCESSOR = (By.ID, "product_attribute_16_5_4")
    RAM = (By.ID, "product_attribute_16_6_5")
    CHECKBOXES = (By.CSS_SELECTOR, ".attributes input[type='checkbox']")
    TAMANHO = (By.CSS_SELECTOR, ".attributes select")
    BOTAO_ADD_TO_CART = (By.CSS_SELECTOR, "input[id^='add-to-cart-button']")
    BOTAO_ADD_TO_WISHLIST = (By.CSS_SELECTOR, "input[id^='add-to-wishlist-button']")
    BOTAO_ADD_TO_COMPARE = (By.CSS_SELECTOR, "input.add-to-compare-list-button")

    def abrir_produto(self, caminho):
        self.abrir(caminho)

    def selecionar_processador(self, texto):
        Select(self.esperar_visivel(self.PROCESSOR)).select_by_visible_text(texto)

    def selecionar_ram(self, texto):
        Select(self.esperar_visivel(self.RAM)).select_by_visible_text(texto)

    def escolher_opcao(self, texto):
        self.clicar((
            By.XPATH,
            f"//ul[contains(@class,'option-list')]//label[normalize-space()='{texto}']",
        ))

    def marcar_somente_software(self, texto):
        self.esperar_todos(self.CHECKBOXES)
        for caixa in self.driver.find_elements(*self.CHECKBOXES):
            id_caixa = caixa.get_attribute("id")
            rotulo = self.driver.find_element(
                By.CSS_SELECTOR, f"label[for='{id_caixa}']"
            ).text.strip()
            deve_ficar_marcada = rotulo == texto
            if caixa.is_selected() != deve_ficar_marcada:
                caixa.click()

    def selecionar_tamanho(self, texto):
        Select(self.esperar_visivel(self.TAMANHO)).select_by_visible_text(texto)

    def adicionar_ao_carrinho(self):
        self.clicar(self.BOTAO_ADD_TO_CART)

    def adicionar_a_lista_de_desejos(self):
        self.clicar(self.BOTAO_ADD_TO_WISHLIST)

    def adicionar_a_lista_de_comparacao(self):
        self.clicar(self.BOTAO_ADD_TO_COMPARE)