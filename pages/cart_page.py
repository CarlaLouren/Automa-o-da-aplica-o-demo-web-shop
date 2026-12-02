from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class CartPage(BasePage):
    OPCOES_DO_PRODUTO = (By.CSS_SELECTOR, ".cart .cart-item-row .attributes")
    PRECO_UNITARIO = (By.CSS_SELECTOR, ".cart .cart-item-row .product-unit-price")
    CAMPO_QUANTIDADE = (By.CSS_SELECTOR, ".cart .cart-item-row input.qty-input")
    TOTAL_DO_PRODUTO = (By.CSS_SELECTOR, ".cart .cart-item-row .product-subtotal")
    SUBTOTAL = (
        By.XPATH,
        "//span[contains(normalize-space(), 'Sub-Total')]"
        "/ancestor::tr//span[contains(@class, 'product-price')]",
    )
    TOTAL_DO_CARRINHO = (By.CSS_SELECTOR, ".cart-total span.order-total")
    BOTAO_ATUALIZAR = (By.CSS_SELECTOR, "input[name='updatecart']")
    CAMPO_CUPOM = (By.CSS_SELECTOR, "input[name='discountcouponcode']")
    BOTAO_APLICAR_CUPOM = (By.CSS_SELECTOR, "input[name='applydiscountcouponcode']")
    MENSAGEM_CUPOM = (By.CSS_SELECTOR, ".coupon-box .message")
    CHECKBOX_TERMOS = (By.ID, "termsofservice")
    BOTAO_CHECKOUT = (By.ID, "checkout")

    def opcoes_do_produto(self):
        return self.esperar_visivel(self.OPCOES_DO_PRODUTO).text

    def preco_unitario(self):
        return self._como_numero(self.esperar_visivel(self.PRECO_UNITARIO).text)

    def alterar_quantidade(self, quantidade):
        campo = self.esperar_visivel(self.CAMPO_QUANTIDADE)
        campo.clear()
        campo.send_keys(str(quantidade))

    def atualizar_carrinho(self):
        self.clicar(self.BOTAO_ATUALIZAR)

    def esperar_total_do_produto(self, valor_esperado):
        espera = WebDriverWait(
            self.driver, 10, ignored_exceptions=(StaleElementReferenceException,)
        )
        espera.until(lambda d: self.total_do_produto() == valor_esperado)

    def total_do_produto(self):
        return self._como_numero(self.esperar_visivel(self.TOTAL_DO_PRODUTO).text)

    def subtotal(self):
        return self._como_numero(self.esperar_visivel(self.SUBTOTAL).text)

    def total_do_carrinho(self):
        return self._como_numero(self.esperar_visivel(self.TOTAL_DO_CARRINHO).text)

    def preencher_cupom(self, codigo):
        self.digitar(self.CAMPO_CUPOM, codigo)

    def aplicar_cupom(self):
        self.clicar(self.BOTAO_APLICAR_CUPOM)

    def mensagem_do_cupom(self):
        return self.esperar_visivel(self.MENSAGEM_CUPOM).text.strip()

    def aceitar_termos(self):
        self.clicar(self.CHECKBOX_TERMOS)

    def clicar_checkout(self):
        self.clicar(self.BOTAO_CHECKOUT)

    @staticmethod
    def _como_numero(texto):
        return float(texto.replace(",", "").strip())