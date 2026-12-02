import time

from pages.product_page import ProductPage
from pages.wishlist_page import WishlistPage

URL_BASE = "https://demowebshop.tricentis.com/"
PRODUTO = "50s-rockabilly-polka-dot-top-jr-plus-size"
NOME_DO_PRODUTO = "50's Rockabilly Polka Dot Top JR Plus Size"
TAMANHO = "Small"


def test_ct09_produto_adicionado_aparece_na_lista_de_desejos(driver):
    produto = ProductPage(driver)

    produto.abrir_produto(PRODUTO)

    produto.selecionar_tamanho(TAMANHO)
    produto.adicionar_a_lista_de_desejos()

    assert "The product has been added to your wishlist" in produto.mensagem_da_notificacao()

    assert produto.texto_da_wishlist_no_cabecalho("(1)") == "Wishlist (1)"

    produto.fechar_notificacao()
    produto.abrir_wishlist()

    wishlist = WishlistPage(driver)
    wishlist.esperar_url(f"{URL_BASE}wishlist")
    assert wishlist.url_atual() == f"{URL_BASE}wishlist"

    assert NOME_DO_PRODUTO in wishlist.nomes_dos_produtos()
    assert f"Size: {TAMANHO}" in wishlist.opcoes_do_produto()
    assert wishlist.preco_unitario() == 11.00
    time.sleep(10)