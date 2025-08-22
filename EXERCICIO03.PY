# Opções possíveis
opcoes = ["pedra", "papel", "tesoura"]

# Escolha do usuário
usuario = input("Escolha: pedra, papel ou tesoura: ").lower()

# Verifica se o usuário digitou corretamente
if usuario not in opcoes:
    print("Opção inválida. Tente novamente.")
else:
    # Escolha do computador (aleatória)
    import random
    computador = random.choice(opcoes)

    # Mostrar escolhas
    print(f"\nVocê escolheu: {usuario}")
    print(f"O computador escolheu: {computador}")

    # Determinar vencedor
    if usuario == computador:
        print("\nEmpate!")
    elif (usuario == "pedra" and computador == "tesoura") \
        or (usuario == "tesoura" and computador == "papel") \
        or (usuario == "papel" and computador == "pedra"):
        print("\nVocê venceu! ")
    else:
        print("\nO computador venceu! ")