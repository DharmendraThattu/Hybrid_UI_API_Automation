from ui_pages.login_page import LoginPage
from ui_pages.product_page import ProductPage
from ui_pages.cart_page import CartPage
from api.users_api import UsersAPI

def test_end_to_end_ui_api_flow(driver):

    # ---------- UI FLOW ----------
    login = LoginPage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    login.login("standard_user", "secret_sauce")

    product_name_ui = product.get_product_name()
    product.add_product_to_cart()
    product.go_to_cart()

    product_name_cart = cart.get_cart_item_name()
    assert product_name_ui == product_name_cart

    # ---------- API VALIDATION ----------
    api_response = UsersAPI().get_users()

    assert api_response.status_code == 200
    users = api_response.json()

    assert isinstance(users, list)
    assert len(users) > 0
    assert "email" in users[0]
