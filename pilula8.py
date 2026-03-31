def calcular_media(prod, qual, pont):
    return ( prod + qual + pont) / 3 

def classificar(media):
    if media >= 8:
        return 'Excelente'
    if media >= 6:
        return 'Bom'
    if media <= 6:
        return 'Crítico'

def avaliarfun():
    total = 0
    exc = 0
    bom = 0 
    crit = 0
    melhor_nome = ''
    melhor_media = -1
    while True:
        nome = input('Nome:')
        if nome == 'Fim':
            break
        prod = float(input('Produtividade:')) 
        qual = float(input('Qualidade:'))
        pont = float(input('Pontualidade:'))

        melhor_media = calcular_media(prod, qual, pont)
        categoria = classificar(calcular_media)
        print(f'{nome}, media {calcular_media}, {categoria}')

        total += 1
        if categoria == 'Excelente':
            exc += 1
        elif categoria == 'Bom':
            bom += 1
        else:
            crit += 1 

        if calcular_media > melhor_media:
            melhor_media = calcular_media
            melhor_nome = nome

        if total == 0:
            print ('Nada para calcular')
            return
        print("-" * 50)
        print('Relatório' ) 
        print("-" * 50)
        print(f'Total de func:{total}')
        print(f'Excelente: {exc}')
        print(f'Bom: {bom}')
        print(f'Crítico: {crit}')
        print(f'Melhor func: {melhor_nome}')
        print(f'Melhor Média: {melhor_media}')

avaliarfun()