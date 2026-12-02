from pages.category_page import CategoryPage

URL_BASE = "https://demowebshop.tricentis.com/"


def test_ct03_ordenar_produtos_por_preco_decrescente(driver):
    categoria = CategoryPage(driver)
    categoria.abrir_categoria("books")

    categoria.ordenar_por("Price: High to Low")
    categoria.esperar_url(f"{URL_BASE}books?orderby=11")

    assert categoria.url_atual() == f"{URL_BASE}books?orderby=11"
    assert categoria.opcao_de_ordenacao_selecionada() == "Price: High to Low"

    precos = categoria.precos_dos_produtos()
    assert precos == sorted(precos, reverse=True)
    assert categoria.nome_do_primeiro_produto() == "Science"
    assert precos[0] == 51.00