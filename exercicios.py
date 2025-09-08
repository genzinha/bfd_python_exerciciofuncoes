
#1. Crie uma função chamada saudacao que imprime na tela a mensagem "Olá, bem-vindo ao Python!". Em seguida, chame a função no programa.

def saudacao():
    print("Olá, bem-vindo ao Python!")

# 2. Crie uma função chamada dobro que recebe um número como parâmetro e retorna o dobro desse número. Teste chamando a função com diferentes valores.

def dobro(numero):
    return numero * 2

# 3. Crie uma função chamada soma que receba dois números e retorne a soma deles. Depois, use a função para somar 10 + 20.

def soma(a, b):
    return a + b

resultado = soma(10, 20)
print(f"A soma de 10 e 20 é: {resultado}")

# 4. Crie uma função chamada mensagem que receba um nome como parâmetro e exiba a mensagem: "Olá, [nome]!"
#Caso o nome não seja informado, mostre "Olá, visitante!".

def mensagem(nome=None):
    if nome:
        print(f"Olá, {nome}!")
    else:
        print("Olá, visitante!")

# 5. Crie uma função chamada operacoes que receba dois números e retorne a soma, a subtração e a multiplicação deles.

def operacoes(num1, num2):
    soma = num1 + num2
    subtracao = num1 - num2
    multiplicacao = num1 * num2
    return soma, subtracao, multiplicacao

s, sub, mult = operacoes(10, 5)

print(f"Soma: {s}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {mult}")

# 6. Crie uma função chamada media que receba uma quantidade variável de números e retorne a média deles. Teste com 3, 5 e 7 valores diferentes.

def media(*numeros):
    if not numeros:
        return 0  # Retorna 0 se não houver números
    total = sum(numeros)
    return total / len(numeros)

print(f"Média de 1, 2, 3: {media(1, 2, 3)}")
print(f"Média de 10, 20, 30, 40, 50: {media(10, 20, 30, 40, 50)}")
print(f"Média de 7, 8, 9, 10, 11, 12, 13: {media(7, 8, 9, 10, 11, 12, 13)}")

# 7. Crie uma função chamada dados_pessoais que receba informações de uma pessoa (nome, idade, cidade, etc.) usando **kwargs e imprima cada dado em uma linha. Exemplo de chamada: dados_pessoais(nome="Ana", idade=25, cidade="Recife")

def dados_pessoais(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave.replace('_', ' ').capitalize()}: {valor}")

dados_pessoais(nome="Ana", idade=25, cidade="Recife", profissao="Desenvolvedora")

# 8. Crie uma função chamada calculadora que tenha dentro dela outras funções (somar, subtrair, multiplicar, dividir). A função principal deve permitir escolher a operação e retornar o resultado.

def calculadora(operacao, num1, num2):
    def somar(a, b):
        return a + b
    
    def subtrair(a, b):
        return a - b
    
    def multiplicar(a, b):
        return a * b
    
    def dividir(a, b):
        if b == 0:
            return "Erro: Divisão por zero!"
        return a / b
    
    if operacao == 'somar':
        return somar(num1, num2)
    elif operacao == 'subtrair':
        return subtrair(num1, num2)
    elif operacao == 'multiplicar':
        return multiplicar(num1, num2)
    elif operacao == 'dividir':
        return dividir(num1, num2)
    else:
        return "Operação inválida!"

print(f"10 + 5 = {calculadora('somar', 10, 5)}")
print(f"10 - 5 = {calculadora('subtrair', 10, 5)}")
print(f"10 * 5 = {calculadora('multiplicar', 10, 5)}")
print(f"10 / 5 = {calculadora('dividir', 10, 5)}")

# 9. Crie uma função chamada aplicar_operacao que receba dois números e uma função como parâmetros. A função deve aplicar a operação recebida (ex: soma, multiplicação). Exemplo:
#  def soma(a, b): return a + b
#  aplicar_operacao(3, 4, soma)

def soma(a, b):
    return a + b

def multiplicacao(a, b):
    return a * b

def aplicar_operacao(num1, num2, operacao_funcao):
    return operacao_funcao(num1, num2)

resultado_soma = aplicar_operacao(3, 4, soma)
print(f"Resultado da soma: {resultado_soma}")

resultado_multiplicacao = aplicar_operacao(3, 4, multiplicacao)
print(f"Resultado da multiplicação: {resultado_multiplicacao}")