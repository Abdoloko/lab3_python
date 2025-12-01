from paiements import CarteBancaire, PayPal, Crypto, traiter_paiements

if __name__ == "__main__":
    paiements = [
        CarteBancaire(50.0, "1234567812345678", "123"),
        CarteBancaire(120.5, "8765432187654321", "456"),
        PayPal(30.0, "alice@example.com", "token123"),
        PayPal(75.25, "bob@example.com", "token456"),
        Crypto(200.0, "wallet123", "BTC"),
        Crypto(500.0, "wallet456", "ETH")
    ]

    traiter_paiements(paiements)
