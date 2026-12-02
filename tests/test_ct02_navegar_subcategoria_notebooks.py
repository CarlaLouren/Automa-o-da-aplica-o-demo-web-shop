from pages.home_page import HomePage
from pages.category_page import CategoryPage

URL_BASE = "https://demowebshop.tricentis.com/"


def test_ct02_navegar_ate_subcategoria(driver):
    home = HomePage(driver)
    home.abrir_home()
    home.clicar_categoria_computers()

    categoria = CategoryPage(driver)
    categoria.esperar_url(f"{URL_BASE}computers")
    assert categoria.url_atual() == f"{URL_BASE}computers"
    assert categoria.nomes_das_subcategorias() == ["Desktops", "Notebooks", "Accessories"]

    categoria.clicar_subcategoria("notebooks")
    categoria.esperar_url(f"{URL_BASE}notebooks")
    assert categoria.url_atual() == f"{URL_BASE}notebooks"
    assert categoria.titulo_da_pagina() == "Notebooks"
    assert categoria.breadcrumb() == "HOME / COMPUTERS / NOTEBOOKS"