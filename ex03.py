import pandas as pd 

nomes = []
prova1s = []
prova2s = []
prova3s = []
medias = []
situacoes = []

qtd = int(input('Quantos alunos deseja cadastrar: '))

for i in range(qtd):
    print(f'Cadastro {i+1}: ')
    nome = input('Digite o nome: ')
    prova1 = float(input('Digite a nota da prova 1: '))
    prova2 = float(input('Digite a nota da prova 2: '))
    prova3 = float(input('Digite a nota da prova 3: '))
    media = float(round((prova1 + prova2 + prova3)/ 3, 2))
    if media >= 7:
        situacao = 'Aprovado'
    elif media >= 5:
        situacao = 'Recuperação'
    else:
        situacao = 'Reprovado'


    nomes.append(nome)
    prova1s.append(prova1)
    prova2s.append(prova2)
    prova3s.append(prova3)
    medias.append(media)
    situacoes.append(situacao)
    

dados = {
    'nome': nomes,
    'prova 1': prova1s,
    'prova 2': prova2s,
    'prova 3': prova3s,
    'média': medias,
    'situação': situacoes
}

dados= pd.DataFrame(dados)
dados.index += 1
print(f'\n   Tabela de Alunos \n {dados}')