#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():
    # Inicialização
    quant = int(input("Insira o número de pessoas a serem inseridas: "))
    pessoas = []
    soma = 0.0
    contador = 0

    # Repetição O(n) que preencher o vetor, soma idades e conta o número de mulheres < 20 anos
    for i in range(0, quant):
        #Entradas
        nome = input("Insira o nome: ")
        idade = int(input("Insira o idade: "))
        soma += idade
        sexo = input("Insira o sexo: ")
        if sexo == 'F' and idade < 20:
            contador += 1
        pessoas.append([nome, idade, sexo])

    #Saídas
    print(pessoas)
    print (f"Média de idade:  {float(soma)/float(quant)}")
    print(f"Número de Mulheres abaixo de 20 anos: {contador}")

# Não funcionou no meu PyCharm sem isso então achei essa solução pesquisando, supostamente força a main a ser executada
if __name__ == "__main__":
    main()
