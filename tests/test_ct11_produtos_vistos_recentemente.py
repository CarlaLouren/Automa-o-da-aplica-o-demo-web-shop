from pages.product_page import ProductPage
from pages.recently_viewed_page import RecentlyViewedPage

URL_BASE = "https://demowebshop.tricentis.com/"
PRODUTO_1 = "141-inch-laptop"
PRODUTO_2 = "fiction"


def test_ct11_produtos_vistos_recentemente_na_ordem_correta(driver):
    produto = ProductPage(driver)

    produto.abrir_produto(PRODUTO_1)

    produto.abrir_produto(PRODUTO_2)

    produto.abrir_produtos_vistos_recentemente()

    vistos = RecentlyViewedPage(driver)
    vistos.esperar_url(f"{URL_BASE}recentlyviewedproducts")
    assert vistos.url_atual() == f"{URL_BASE}recentlyviewedproducts"
    assert vistos.titulo_da_pagina() == "Recently viewed products"

    assert vistos.nomes_dos_produtos() == ["Fiction", "14.1-inch Laptop"]