def liberarDinheiro (valor):
    for nota in (100, 50, 20, 10):
        qtd = valor // nota 
        valor = valor % nota 
        if qtd > 0:
            print(f'{qtd} Valor depositado com sucesso {nota}.')

valor = int(input('Valor depositado:'))
liberarDinheiro (valor)