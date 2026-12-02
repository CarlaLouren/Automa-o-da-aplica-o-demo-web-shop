import time

from pages.home_page import HomePage
from pages.register_page import RegisterPage

URL_BASE = "https://demowebshop.tricentis.com/"
SENHA = "Teste@1234"


def test_ct12_cadastro_de_novo_cliente(driver):
    email = f"aluno.qa{int(time.time())}@example.com"

    home = HomePage(driver)
    home.abrir_home()

    home.clicar_register()

    cadastro = RegisterPage(driver)
    cadastro.esperar_url(f"{URL_BASE}register")
    assert cadastro.url_atual() == f"{URL_BASE}register"

    cadastro.preencher_formulario(
        genero="Female",
        nome="Aluno",
        sobrenome="QA",
        email=email,
        senha=SENHA,
    )

    cadastro.clicar_register()

    assert "Your registration completed" in cadastro.mensagem_de_resultado()

    cadastro.esperar_url(f"{URL_BASE}registerresult/1")
    assert cadastro.url_atual() == f"{URL_BASE}registerresult/1"

    assert cadastro.email_da_conta_no_cabecalho() == email
    assert cadastro.link_logout_visivel()