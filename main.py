def mostrar_menu():
    print("1 - somar\n2 - subtrair\n3 - multiplicar\n4 - dividir\n5 - sair")
    opcao_escolhida = input("escolha uma opção:")
    return opcao_escolhida

def main():
    opcao_escolhida = mostrar_menu()
    while opcao_escolhida != "5":
        print(f"Você escolheu a opção {opcao_escolhida}")

        opcao_escolhida = mostrar_menu()

    print("Até logo!")

main()