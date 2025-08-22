# Definindo o cardápio
cardapio = {
    1: ("Hambúrguer", 25.00),
    2: ("Batata Frita", 15.00),
    3: ("Refrigerante", 8.00)
}

# Exibir o cardápio
print("====== CARDÁPIO ======")
for codigo, (item, preco) in cardapio.items():
    print(f"{codigo} - {item} -> R${preco:.2f}")

# Solicitar a escolha do usuário
opcao = int(input("\nDigite o código do item desejado: "))

# Validar entrada
if opcao in cardapio:
    item, preco = cardapio[opcao]
    print(f"\nVocê escolheu: {item} - Preço: R${preco:.2f}")

    
else:
    print("\nOpção invalida. Tente novamente.")