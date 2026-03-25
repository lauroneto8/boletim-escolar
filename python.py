import pandas as pd
import matplotlib.pyplot as plt

# Passo 1: Criar o arquivo CSV
def criar_csv():
    data = {
        'Nome': ['Joao', 'Maria', 'Carlos', 'Ana'],
        'Matematica': [7.5, 9.0, 4.0, 8.5],
        'Portugues': [8.0, 7.5, 5.5, 9.0],
        'Ciencias': [6.5, 8.0, 6.0, 7.0],
        'Historia': [9.0, 6.0, 5.5, 8.0],
        'Geografia': [7.0, 8.5, 7.0, 6.5]
    }
    
    df = pd.DataFrame(data)
    df.to_csv('boletim.csv', index=False)
    print("Arquivo CSV criado com sucesso!")

# Passo 2: Ler o arquivo CSV
def ler_csv():
    df = pd.read_csv('boletim.csv')
    return df

# Passo 3: Exibir boletim de forma organizada
def exibir_boletim(df):
    print("\nBoletim Escolar:")
    print(df.to_string(index=False))

# Passo 4: Calcular a média de cada disciplina
def calcular_medias(df):
    df['Media'] = df[['Matematica', 'Portugues', 'Ciencias', 'Historia', 'Geografia']].mean(axis=1)
    return df

# Passo 5: Definir a situação de cada disciplina
def definir_situacao(df):
    def situacao(row):
        if row['Media'] >= 7:
            return 'Aprovado'
        elif row['Media'] >= 5:
            return 'Recuperação'
        else:
            return 'Reprovado'
    
    df['Situacao'] = df.apply(situacao, axis=1)
    return df

# Passo 6: Calcular estatísticas gerais
def estatisticas_gerais(df):
    media_geral = df['Media'].mean()
    aprovados = len(df[df['Situacao'] == 'Aprovado'])
    recuperacao = len(df[df['Situacao'] == 'Recuperação'])
    reprovados = len(df[df['Situacao'] == 'Reprovado'])

    print(f"\nMédia geral dos alunos: {media_geral:.2f}")
    print(f"Aprovados: {aprovados} | Recuperação: {recuperacao} | Reprovados: {reprovados}")

# Passo 7: Filtrar um aluno
def filtrar_aluno(df, nome):
    aluno = df[df['Nome'] == nome]
    if aluno.empty:
        print("\nAluno não encontrado!")
    else:
        print("\nDetalhes do aluno:")
        print(aluno)

# Passo 8: Criar um gráfico de barras com as médias por disciplina
def grafico_barras(df):
    medias_disciplinas = df[['Matematica', 'Portugues', 'Ciencias', 'Historia', 'Geografia']].mean()
    medias_disciplinas.plot(kind='bar', color='skyblue')
    plt.title('Média por Disciplina')
    plt.ylabel('Média')
    plt.xlabel('Disciplinas')
    plt.show()

# Passo 9: Criar um gráfico de pizza com as situações dos alunos
def grafico_pizza(df):
    situacoes = df['Situacao'].value_counts()
    situacoes.plot(kind='pie', autopct='%1.1f%%', colors=['lightgreen', 'orange', 'salmon'])
    plt.title('Distribuição das Situações dos Alunos')
    plt.ylabel('')
    plt.show()

# Passo 10: Menu interativo
def menu():
    # Criar CSV e ler
    criar_csv()
    df = ler_csv()

    while True:
        print("\nMenu:")
        print("1. Exibir Boletim")
        print("2. Calcular Médias e Situações")
        print("3. Calcular Estatísticas")
        print("4. Filtrar Aluno")
        print("5. Gráfico de Barras (Média por Disciplina)")
        print("6. Gráfico de Pizza (Situação dos Alunos)")
        print("0. Sair")
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            exibir_boletim(df)
        elif escolha == '2':
            df = calcular_medias(df)
            df = definir_situacao(df)
            print("\nMédias e Situações calculadas!")
        elif escolha == '3':
            estatisticas_gerais(df)
        elif escolha == '4':
            nome = input("Digite o nome do aluno: ")
            filtrar_aluno(df, nome)
        elif escolha == '5':
            grafico_barras(df)
        elif escolha == '6':
            grafico_pizza(df)
        elif escolha == '0':
            break
        else:
            print("Opção inválida! Tente novamente.")

# Rodar o menu
menu()