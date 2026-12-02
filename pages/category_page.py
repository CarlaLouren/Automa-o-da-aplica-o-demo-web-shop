from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CategoryPage(BasePage):
    SUBCATEGORIAS = (By.CSS_SELECTOR, ".sub-category-grid .sub-category-item .title a")
    CAMPO_ORDENACAO = (By.ID, "products-orderby")
    PRECOS = (By.CSS_SELECTOR, ".product-item .prices .actual-price")
    NOMES_PRODUTOS = (By.CSS_SELECTOR, ".product-item .product-title a")
    LINK_REMOVER_FILTRO = (By.LINK_TEXT, "Remove Filter")

    def abrir_categoria(self, caminho):
        self.abrir(caminho)

    def nomes_das_subcategorias(self):
        return [s.text.strip() for s in self.esperar_todos(self.SUBCATEGORIAS)]

    def clicar_subcategoria(self, caminho):
        self.clicar((By.CSS_SELECTOR, f".sub-category-grid .title a[href='/{caminho}']"))

    def ordenar_por(self, texto_opcao):
        campo = self.wait.until(lambda d: d.find_element(*self.CAMPO_ORDENACAO))
        Select(campo).select_by_visible_text(texto_opcao)

    def opcao_de_ordenacao_selecionada(self):
        campo = self.wait.until(lambda d: d.find_element(*self.CAMPO_ORDENACAO))
        return Select(campo).first_selected_option.text

    def precos_dos_produtos(self):
        return [float(p.text.replace(",", "")) for p in self.esperar_todos(self.PRECOS)]

    def nome_do_primeiro_produto(self):
        return self.esperar_todos(self.NOMES_PRODUTOS)[0].text

    def nomes_dos_produtos(self):
        return [p.text for p in self.esperar_todos(self.NOMES_PRODUTOS)]

    def filtrar_por_preco(self, texto_faixa):
        self.clicar((By.LINK_TEXT, texto_faixa))

    def remover_filtro(self):
        self.clicar(self.LINK_REMOVER_FILTRO)