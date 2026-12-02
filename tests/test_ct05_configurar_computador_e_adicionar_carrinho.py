from pages.product_page import ProductPage
from pages.cart_page import CartPage

URL_BASE = "https://demowebshop.tricentis.com/"

PROCESSOR = "2.5 GHz Intel Pentium Dual-Core E2200 [+15.00]"
RAM = "8GB [+60.00]"
HDD = "400 GB [+100.00]"
OS = "Windows 10 [+60.00]"
SOFTWARE = "Microsoft Office [+50.00]"


def test_ct05_produto_configuravel_no_carrinho(driver):
    produto = ProductPage(driver)

    produto.abrir_produto("build-your-own-computer")

    produto.selecionar_processador(PROCESSOR)
    produto.selecionar_ram(RAM)
    produto.escolher_opcao(HDD)
    produto.escolher_opcao(OS)
    produto.marcar_somente_software(SOFTWARE)

    produto.adicionar_ao_carrinho()

    assert "The product has been added to your shopping cart" in produto.mensagem_da_notificacao()

    assert produto.texto_do_carrinho_no_cabecalho("(1)") == "Shopping cart (1)"

    produto.fechar_notificacao()
    produto.abrir_carrinho()

    carrinho = CartPage(driver)
    carrinho.esperar_url(f"{URL_BASE}cart")
    assert carrinho.url_atual() == f"{URL_BASE}cart"

    opcoes = carrinho.opcoes_do_produto()
    for opcao in (PROCESSOR, RAM, HDD, OS, SOFTWARE):
        assert opcao in opcoes
    assert carrinho.preco_unitario() == 1485.00