# Usando apenas como estudo sobre paramêtros

# Sistema básico feito em python, no Microsoft Visual Studio Code

# Material de estudo, caso alguém queira saber como funciona: cole ou tire print do código e mande uma Inteligênia Ariticial interpretá-la para você.

def login(nome, password, estado):


    """Usando paramêtros (nome = Nome de Usuário / password = Senha do Usuário / estado = Verifica o estado do perfil através da entrada de dados.)
        Código simples, 100% Python. Até Mais!"""
    

    print('Olá! Bem vindo ao catalogo que mostra os statuis de seu perfil.\n')
    print(f'\nNome de Usuário: {nome}')
    print(f'\nSenha: {password}')
    if estado == True:
        print('\nEstado da conta: Online')
    else:
        print('\nEstado da conta: Offline')

login(nome = input('Seu nome: '), password = int(input('Sua senha, em números inteiros e positivos: ')), estado = bool(int(input('1 para Online e 0 para Offline: '))))



# Esse Help(x) funciona para lembrar as anotações anteriormente feitas pelo desenvolvedor. As anotações se chamam Docsprings. Você pode armazená-la em blocos de funções, o código fica organizado e limpo!
help(login)