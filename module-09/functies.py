def toon_producten(producten_lijst):
    print("\n--- Huidige voorraad ---")
    for product in producten_lijst:
        status = ""
        if is_bijnaop(product["aantal"]):
            status = " (LET OP: BIJNA OP!)"
        print(f"- {product['naam']}: {product[' aantal']} stuks{status}")    