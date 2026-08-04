def mostrar_menu():
    print("1 - somar\n2 - subtrair\n3 - multiplicar\n4 - dividir\n5 - sair")
    opcao_escolhida = input("escolha uma opção:")
    return opcao_escolhida

def ler_numeros():
    n1= float (input("digite o primeiro numero: "))
    n2= float (input("digite o segundo numero: "))
    return n1,n2

def somar(n1,n2):
    resultado= n1+n2
    print (resultado)
    
def subtrair(n1,n2):
    resultado= n1-n2
    print (resultado)
    
def multiplicar(n1,n2):
    resultado= n1*n2
    print (resultado)

def dividir(n1,n2):
    resultado= n1/n2
    print (resultado)
    
def main():
    opcao_escolhida = mostrar_menu()
    while opcao_escolhida != "5":
        
        if opcao_escolhida == "1":
            n1,n2 = ler_numeros()
            somar(n1,n2)
            
        elif opcao_escolhida == "2":
            n1,n2 =ler_numeros()
            subtrair(n1,n2)
            
        elif opcao_escolhida == "3":
            n1,n2 =ler_numeros()
            multiplicar(n1,n2)
            
        elif opcao_escolhida == "4":
            n1,n2 =ler_numeros()
            dividir(n1,n2)
            
        opcao_escolhida = mostrar_menu()
        

    print("Até logo!")

main()