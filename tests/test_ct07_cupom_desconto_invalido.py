URL_BASE = "https://demowebshop.tricentis.com/"
CUPOM = "CUPOMINVALIDO"
MENSAGEM_ESPERADA = "The coupon code you entered couldn't be applied to your order"


def test_ct07_cupom_inexistente_e_recusado(carrinho_com_laptop):
    carrinho = carrinho_com_laptop

    total_antes = carrinho.total_do_carrinho()

    carrinho.preencher_cupom(CUPOM)

    carrinho.aplicar_cupom()

    assert MENSAGEM_ESPERADA in carrinho.mensagem_do_cupom()

    assert carrinho.total_do_carrinho() == total_antes

    assert carrinho.url_atual() == f"{URL_BASE}cart"