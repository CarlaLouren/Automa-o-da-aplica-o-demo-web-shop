import re
import time

from pages.checkout_page import CheckoutPage

URL_BASE = "https://demowebshop.tricentis.com/"


def test_ct08_fluxo_completo_de_compra_sem_cadastro(carrinho_com_laptop):
    carrinho = carrinho_com_laptop
    email = f"aluno.qa{int(time.time())}@example.com"

    carrinho.aceitar_termos()
    carrinho.clicar_checkout()

    checkout = CheckoutPage(driver=carrinho.driver)
    checkout.fazer_checkout_como_convidado()
    checkout.esperar_url(f"{URL_BASE}onepagecheckout")
    assert checkout.url_atual() == f"{URL_BASE}onepagecheckout"

    checkout.preencher_endereco_de_cobranca(
        nome="Aluno",
        sobrenome="QA",
        email=email,
        pais="Brazil",
        cidade="Recife",
        endereco="Rua Teste, 100",
        cep="50000-000",
        telefone="81999990000",
    )
    checkout.continuar_cobranca()

    checkout.continuar_endereco_de_entrega()

    checkout.selecionar_metodo_de_entrega("Ground")

    checkout.selecionar_metodo_de_pagamento("Cash On Delivery")

    assert "You will pay by COD" in checkout.mensagem_de_pagamento()

    checkout.continuar_info_de_pagamento()

    assert checkout.total_do_pedido() == 1597.00
    checkout.confirmar_pedido()

    assert "Your order has been successfully processed!" in checkout.mensagem_de_sucesso()
    assert re.search(r"Order number:\s*\d+", checkout.detalhes_do_pedido())

    checkout.esperar_url(f"{URL_BASE}checkout/completed/")
    assert checkout.url_atual() == f"{URL_BASE}checkout/completed/"