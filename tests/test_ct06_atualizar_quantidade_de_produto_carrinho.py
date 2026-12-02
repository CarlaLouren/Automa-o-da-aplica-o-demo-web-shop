from pages.cart_page import CartPage

URL_BASE = "https://demowebshop.tricentis.com/"
QUANTIDADE = 3


def test_ct06_recalcular_total_ao_alterar_quantidade(carrinho_com_laptop):
    carrinho = carrinho_com_laptop

    assert carrinho.preco_unitario() == 1590.00

    carrinho.alterar_quantidade(QUANTIDADE)

    carrinho.atualizar_carrinho()
    carrinho.esperar_total_do_produto(4770.00)

    assert carrinho.url_atual() == f"{URL_BASE}cart"

    assert carrinho.total_do_produto() == 4770.00

    assert carrinho.subtotal() == 4770.00

    assert carrinho.texto_do_carrinho_no_cabecalho("(3)") == "Shopping cart (3)"