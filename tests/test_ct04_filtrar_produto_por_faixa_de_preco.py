from pages.category_page import CategoryPage

URL_BASE = "https://demowebshop.tricentis.com/"
FAIXA = "Under 25.00"


def test_ct04_filtrar_produtos_por_faixa_de_preco(driver):
    categoria = CategoryPage(driver)

    categoria.abrir_categoria("books")

    categoria.filtrar_por_preco(FAIXA)

    categoria.esperar_url(f"{URL_BASE}books?price=-25")
    assert categoria.url_atual() == f"{URL_BASE}books?price=-25"

    precos = categoria.precos_dos_produtos()

    assert len(precos) > 0
    assert all(preco < 25.00 for preco in precos)
    assert "Science" not in categoria.nomes_dos_produtos()

    categoria.remover_filtro()

    categoria.esperar_url(f"{URL_BASE}books")
    assert "Science" in categoria.nomes_dos_produtos()