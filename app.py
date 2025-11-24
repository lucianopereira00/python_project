import os

restaurantes = ["Pizza", "Lasanha","Hambúrguer" ]


def exibir_nome_do_programa():  
    print('Bem vindo(a) ao 𝘚𝘢𝘣𝘰𝘳 𝘌𝘹𝘱𝘳𝘦𝘴𝘴!\n');


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    os.system('cls')    
    print('Finalizando o app\n')

def opcao_invalida():
    print('Opção invalída!\n')
    input('Digite uma tecla para retornar ao menu inicial:')
    main()

def cadastrar_novo_restaurante():
    os.system('cls')
    print('Cadastro de novos retaurantes\n')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar:\n')
    restaurantes.append(nome_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} doi criado com sucesso\n!')
    input('Digite um tecla para voltar ao menu inicial:\n')
    main()

def listar_restaurantes():
    os.system('cls')
    print('Listando todos os restaurantes:\n')
    
    for restaurante in restaurantes:
        print(f".{restaurante}")
    
    input('\nDigite um tecla para voltar ao menu inicial:')
    main()


def escolher_opcao():
    try:
        opcao_escolhida = input('Escolha um opção:  ')
        opcao_escolhida = int(opcao_escolhida)

        print(f'Você escolheu a opção {opcao_escolhida}')
    
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            print('Ativar restaurante')
        elif opcao_escolhida == 4:
            print('Finzalizar app')
        else:
            print('Opçâo inválida!') 
    except:
        opcao_invalida()

def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()
    opcao_invalida()


if __name__ == '__main__':
    main()