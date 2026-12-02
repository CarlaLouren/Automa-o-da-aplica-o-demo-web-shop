from pages.compare_page import ComparePage
from pages.product_page import ProductPage

URL_BASE = "https://demowebshop.tricentis.com/"
PRODUTO_1 = "141-inch-laptop"
PRODUTO_2 = "fiction"


def test_ct10_lista_de_comparacao_mostra_produtos_lado_a_lado(driver):
    produto = ProductPage(driver)
    comparacao = ComparePage(driver)

    produto.abrir_produto(PRODUTO_1)
    produto.adicionar_a_lista_de_comparacao()

    comparacao.esperar_url(f"{URL_BASE}compareproducts")
    assert comparacao.url_atual() == f"{URL_BASE}compareproducts"

    produto.abrir_produto(PRODUTO_2)
    produto.adicionar_a_lista_de_comparacao()

    comparacao.esperar_url(f"{URL_BASE}compareproducts")
    assert comparacao.url_atual() == f"{URL_BASE}compareproducts"

    assert comparacao.nomes_dos_produtos() == ["Fiction", "14.1-inch Laptop"]

    assert comparacao.precos_dos_produtos() == [24.00, 1590.00]

    assert comparacao.link_limpar_lista_visivel()