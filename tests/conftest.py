import pytest
from selenium import webdriver

from pages.cart_page import CartPage
from pages.product_page import ProductPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def carrinho_com_laptop(driver):
    produto = ProductPage(driver)
    produto.abrir_produto("141-inch-laptop")
    produto.adicionar_ao_carrinho()
    produto.mensagem_da_notificacao()  # espera o produto entrar no carrinho

    carrinho = CartPage(driver)
    carrinho.abrir("cart")
    return carrinho