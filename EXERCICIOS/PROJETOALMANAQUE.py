import os
import time

PASTA = r"C:\Users\Aluno\Desktop\luis"

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def intro():
    limpar()
    print("=" * 70)
    print("           SISTEMA DE EXECUÇÃO DE EXERCÍCIOS PYTHON")
    print("=" * 70)
    print("\nBem-vindo ao seu painel de exercícios.")
    print("Selecione um exercício para executar diretamente no terminal.\n")
    time.sleep(1)

def listar_arquivos():
    arquivos = [
        "exercicio09-10.py",
        "exercicio09-11.py",
        "exercicio09-12.py",
        "exercicio09-13.py",
        "exercicio 01-01.py",
        "exercicio 01-02.py",
        "exercicio01-03.py",
        "exercicio01-04.py",
        "exercicio01-05.py",
        "exercicio01-06.py",
        "exercicio03-01.py",
        "exercicio03-02.py",
        "exercicio03-03.py",
        "exercicio03-04.py",
        "exercicio03-05,2.py",
        "exercicio03-05.py",
        "exercicio03-06.py",
        "exercicio03-07.py",
        "exercicio03-08.py",
        "exercicio03-10.py",
        "exercicio03-11.py",
        "exercicio03-12.py",
        "exercicio03-13.py",
        "exercicio03-14.py",
        "exercicio04-01.py",
        "exercicio04-02.py",
        "exercicio04-03.py",
        "exercicio04-04.py",
        "exercicio04-05.py",
        "exercicio04-06.py",
        "exercicio04-07.py",
        "exercicio04-08.py",
        "exercicio04-09.py",
        "exercicio04-10.py",
        "exercicio04-11.py",
        "exercicio04-12.py",
        "exercicio04-13.py",
        "exercicio04-14.py",
        "exercicio04-15.py",
        "exercicio04-16.py",
        "exercicio04-17.py",
        "exercicio04-18.py",
        "exercicio04-20.py",
        "exercicio05-01.py",
        "exercicio05-02.py",
        "exercicio05-03.py",
        "exercicio05-04.py",
        "exercicio05-05.py",
        "exercicio05-06.py",
        "exercicio05-07.py",
        "exercicio05-08.py",
        "exercicio05-09.py",
        "exercicio05-10.py",
        "exercicio05-11.py",
        "exercicio05-12.py",
        "exercicio05-13.py",
        "exercicio05-14.py",
        "exercicio05-15.py",
        "exercicio05-16.py",
        "exercicio05-17.py",
        "exercicio05-18.py",
        "exercicio05-19.py",
        "exercicio05-20.py",
        "exercicio05-21.py",
        "exercicio05-22.py",
        "exercicio05-23.py",
        "exercicio05-24.py",
        "exercicio05-25.py",
        "exercicio05-26.py",
        "exercicio05-27.py",
        "exercicio06-01.py",
        "exercicio06-02.py",
        "exercicio06-03.py",
        "exercicio06-04.py",
        "exercicio06-05.py",
        "exercicio06-06.py",
        "exercicio06-07.py",
        "exercicio06-08.py",
        "exercicio06-09.py",
        "exercicio06-10.py",
        "exercicio06-11.py",
        "exercicio06-17.py",
        "exercicio07-16.py",
        "exercicio07-17.py",
        "exercicio07-18.py",
        "exercicio07-19.py",
        "exercicio07-20.py",
        "exercicio08-01.py",
        "exercicio08-02.py",
        "exercicio08-03.py",
        "exercicio08-04.py",
        "exercicio08-05.py",
        "exercicio08-06.py",
        "exercicio08-07.py",
        "exercicio08-08.py",
        "exercicio08-09.py",
        "exercicio08-21.py",
        "exercicio08-22.py",
        "exercicio08-23.py",
        "exercicio08-24.py",
        "exercicio-8-23.py"
    ]

    for i, arq in enumerate(arquivos, start=1):
        print(f"{i:03d} - {arq}")

    return arquivos

def executar(arquivo):
    caminho = os.path.join(PASTA, arquivo)
    print(f"\nExecutando: {arquivo}\n")
    time.sleep(0.5)
    os.system(f'python "{caminho}"')

def menu():
    intro()

    arquivos = listar_arquivos()

    print("\n" + "=" * 70)
    print("0 - Sair")
    print("=" * 70)

    while True:
        try:
            op = int(input("\nEscolha um exercício: "))

            if op == 0:
                print("\nEncerrando sistema... Até mais!")
                break

            elif 1 <= op <= len(arquivos):
                limpar()
                executar(arquivos[op - 1])
                input("\nPressione ENTER para voltar ao menu...")
                limpar()
                intro()
                listar_arquivos()
                print("\n0 - Sair")

            else:
                print("Opção inválida!")

        except ValueError:
            print("Digite apenas números!")

menu()