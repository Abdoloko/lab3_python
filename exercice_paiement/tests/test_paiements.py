import pytest
from src.paiements import CarteBancaire, PayPal, Crypto

def test_cb_payer():
    cb = CarteBancaire(50, "1234567812345678", "123")
    assert "50.00" in cb.payer()
    assert "CB" in cb.payer()

def test_paypal_payer():
    pp = PayPal(30, "alice@example.com", "token123")
    assert "30.00" in pp.payer()
    assert "alice@example.com" in pp.payer()

def test_crypto_payer():
    crypto = Crypto(200, "wallet123", "BTC")
    assert "200.00" in crypto.payer()
    assert "BTC" in crypto.payer()
