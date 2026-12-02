from pages.home_page import HomePage
from pages.search_page import SearchPage

URL_BASE = "https://demowebshop.tricentis.com/"
TERMO = "laptop"


def test_ct01_pesquisar_produto_pelo_nome(driver):
    home = HomePage(driver)
    home.abrir_home()
    home.pesquisar(TERMO)

    resultado = SearchPage(driver)
    resultado.esperar_url(f"{URL_BASE}search?q={TERMO}")

    assert resultado.url_atual() == f"{URL_BASE}search?q={TERMO}"
    assert resultado.titulo_da_pagina() == "Search"
    assert "14.1-inch Laptop" in resultado.nomes_dos_produtos()