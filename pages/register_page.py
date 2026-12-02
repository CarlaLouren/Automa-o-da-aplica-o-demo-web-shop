from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    GENERO_FEMININO = (By.ID, "gender-female")
    GENERO_MASCULINO = (By.ID, "gender-male")
    NOME = (By.ID, "FirstName")
    SOBRENOME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    SENHA = (By.ID, "Password")
    CONFIRMAR_SENHA = (By.ID, "ConfirmPassword")
    BOTAO_REGISTER = (By.ID, "register-button")
    MENSAGEM_RESULTADO = (By.CSS_SELECTOR, ".result")

    def selecionar_genero(self, genero):
        if genero == "Female":
            self.clicar(self.GENERO_FEMININO)
        else:
            self.clicar(self.GENERO_MASCULINO)

    def preencher_formulario(self, genero, nome, sobrenome, email, senha):
        self.selecionar_genero(genero)
        self.digitar(self.NOME, nome)
        self.digitar(self.SOBRENOME, sobrenome)
        self.digitar(self.EMAIL, email)
        self.digitar(self.SENHA, senha)
        self.digitar(self.CONFIRMAR_SENHA, senha)

    def clicar_register(self):
        self.clicar(self.BOTAO_REGISTER)

    def mensagem_de_resultado(self):
        return self.esperar_visivel(self.MENSAGEM_RESULTADO).text.strip()