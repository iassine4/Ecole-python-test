from ecole.models.address import Address


def test_address_should_store_given_values():
    # Arrange : on prépare les données d'entrée
    street = "128 rue de la marne"
    city = "Mérignac"
    postal_code = 33700

    # Act : on crée l'objet à tester
    address = Address(street=street, city=city, postal_code=postal_code)

    # Assert : on vérifie que les attributs ont bien été stockés
    assert address.street == street
    assert address.city == city
    assert address.postal_code == postal_code

def test_address_str_should_return_formatted_string():
    # Arrange : on crée une adresse de test
    address = Address(
        street="128 rue de la marne",
        city="Mérignac",
        postal_code=33700
    )

    # Act : on appelle la méthode __str__
    result = str(address)

    # Assert : on vérifie le format exact attendu
    assert result == "128 rue de la marne, 33700 Mérignac"