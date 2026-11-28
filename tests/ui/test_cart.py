"""Testy pro cart (košík) stránku SauceDemo.

Smoke test ověřuje zobrazení přidaných položek.
Regression test ověřuje odebrání položky z košíku.
"""

import re

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


@allure.feature("Cart")
@pytest.mark.ui
class TestCart:
    """Testy pro košík — přidání, zobrazení, odebrání položek."""

    @pytest.mark.smoke
    def test_cart_displays_added_items(self, logged_in_page: Page) -> None:
        """Přidané produkty se zobrazí v košíku se správnými názvy."""
        inventory = InventoryPage(logged_in_page)

        # Zapamatuj si název prvního produktu
        product_names = inventory.get_product_names()
        first_product = product_names[0]
        inventory.add_product_to_cart(index=0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        expect(logged_in_page.locator(CartPage.CART_ITEM)).to_have_count(1)
        cart_items = cart.get_item_names()
        assert first_product in cart_items, (
            f"Produkt '{first_product}' není v košíku. Košík obsahuje: {cart_items}"
        )

    @pytest.mark.regression
    def test_remove_item_from_cart(self, logged_in_page: Page) -> None:
        """Odebrání položky z košíku — počet položek se sníží."""
        inventory = InventoryPage(logged_in_page)
        inventory.add_product_to_cart(index=0)
        inventory.go_to_cart()

        cart = CartPage(logged_in_page)
        items = logged_in_page.locator(CartPage.CART_ITEM)
        expect(items).to_have_count(1)

        cart.remove_first_item()
        expect(items).to_have_count(0)

    @pytest.mark.regression
    def test_continue_shopping_returns_to_inventory(self, logged_in_page: Page) -> None:
        """Klik na Continue Shopping v košíku vrátí na inventory."""
        # Přidej produkt a jdi do košíku
        inventory = InventoryPage(logged_in_page)
        inventory.add_product_to_cart(index=0)
        inventory.go_to_cart()

        # Klikni Continue Shopping
        cart = CartPage(logged_in_page)
        cart.continue_shopping()

        # Ověř že jsme zpět na inventory
        expect(logged_in_page).to_have_url(re.compile(r"inventory\.html"))
