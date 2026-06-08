import pandas as pd 

cargos = []
salarios = []

qtd = int(input('Quantos cargos deseja cadastrar: '))

for i in range(qtd):
    print(f'Cadastro {i+1}: ')
    cargo = input('Digite o cargo: ')
    salario = float(input('Digite o salário: '))
    cargos.append(cargo)
    salarios.append(salario)

dados = {
    'cargos': cargos,
    'salarios': salarios
}

dados_inf = pd.DataFrame(dados)
dados_inf.index += 1
print(f'Tabela de Cargos e salários\n {dados_inf}')