from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    BOTAO_CHECKOUT_COMO_CONVIDADO = (By.CSS_SELECTOR, "input.checkout-as-guest-button")


    NOME = (By.ID, "BillingNewAddress_FirstName")
    SOBRENOME = (By.ID, "BillingNewAddress_LastName")
    EMAIL = (By.ID, "BillingNewAddress_Email")
    PAIS = (By.ID, "BillingNewAddress_CountryId")
    CIDADE = (By.ID, "BillingNewAddress_City")
    ENDERECO = (By.ID, "BillingNewAddress_Address1")
    CEP = (By.ID, "BillingNewAddress_ZipPostalCode")
    TELEFONE = (By.ID, "BillingNewAddress_PhoneNumber")
    CONTINUAR_COBRANCA = (By.CSS_SELECTOR, "#billing-buttons-container .new-address-next-step-button")

    CONTINUAR_ENDERECO_ENTREGA = (By.CSS_SELECTOR, "#shipping-buttons-container .new-address-next-step-button")

    CONTINUAR_METODO_ENTREGA = (By.CSS_SELECTOR, "#shipping-method-buttons-container .shipping-method-next-step-button")

    CONTINUAR_METODO_PAGAMENTO = (By.CSS_SELECTOR, "#payment-method-buttons-container .payment-method-next-step-button")

    INFO_PAGAMENTO = (By.CSS_SELECTOR, "#checkout-payment-info-load .info")
    CONTINUAR_INFO_PAGAMENTO = (By.CSS_SELECTOR, "#payment-info-buttons-container .payment-info-next-step-button")

    TOTAL_DO_PEDIDO = (By.CSS_SELECTOR, "#checkout-confirm-order-load span.order-total")
    BOTAO_CONFIRMAR = (By.CSS_SELECTOR, "#confirm-order-buttons-container .confirm-order-next-step-button")

    MENSAGEM_SUCESSO = (By.CSS_SELECTOR, ".order-completed .title strong")
    DETALHES_DO_PEDIDO = (By.CSS_SELECTOR, ".order-completed .details")

    def fazer_checkout_como_convidado(self):
        self.clicar(self.BOTAO_CHECKOUT_COMO_CONVIDADO)

    def preencher_endereco_de_cobranca(
        self, nome, sobrenome, email, pais, cidade, endereco, cep, telefone
    ):
        self.digitar(self.NOME, nome)
        self.digitar(self.SOBRENOME, sobrenome)
        self.digitar(self.EMAIL, email)
        Select(self.esperar_visivel(self.PAIS)).select_by_visible_text(pais)
        self.digitar(self.CIDADE, cidade)
        self.digitar(self.ENDERECO, endereco)
        self.digitar(self.CEP, cep)
        self.digitar(self.TELEFONE, telefone)

    def continuar_cobranca(self):
        self.clicar(self.CONTINUAR_COBRANCA)

    def continuar_endereco_de_entrega(self):
        self.clicar(self.CONTINUAR_ENDERECO_ENTREGA)

    def selecionar_metodo_de_entrega(self, nome_metodo):

        self.clicar((
            By.XPATH,
            f"//ul[contains(@class,'method-list')]//label[contains(normalize-space(), '{nome_metodo}')]",
        ))
        self.clicar(self.CONTINUAR_METODO_ENTREGA)

    def selecionar_metodo_de_pagamento(self, nome_metodo):
        self.clicar((
            By.XPATH,
            f"//ul[contains(@class,'method-list')]//label[contains(normalize-space(), '{nome_metodo}')]",
        ))
        self.clicar(self.CONTINUAR_METODO_PAGAMENTO)

    def mensagem_de_pagamento(self):
        return self.esperar_visivel(self.INFO_PAGAMENTO).text.strip()

    def continuar_info_de_pagamento(self):
        self.clicar(self.CONTINUAR_INFO_PAGAMENTO)

    def total_do_pedido(self):
        texto = self.esperar_visivel(self.TOTAL_DO_PEDIDO).text
        return float(texto.replace(",", "").strip())

    def confirmar_pedido(self):
        self.clicar(self.BOTAO_CONFIRMAR)

    def mensagem_de_sucesso(self):
        return self.esperar_visivel(self.MENSAGEM_SUCESSO).text.strip()

    def detalhes_do_pedido(self):
        return self.esperar_visivel(self.DETALHES_DO_PEDIDO).text