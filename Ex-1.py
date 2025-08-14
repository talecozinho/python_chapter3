#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():

    # Inicializando a lista, poderia usar entrada mas como o exercício deu a entender que era assim.
    podium = ['Barcelona','Cruzeiro','Corinthias','Botafogo','Flamengo']

    #Saídas
    print( podium[:3] ) # 3 Primeiros
    print(podium[3:])# 2 Últimos
    print(sorted(podium)) # Ordem Alfabética

    # Estrutura de decisão com try catch.
    try:
        index = podium.index("Barcelona") # Procura o Index do Barcelona.
        print(f"Barcelona encontrado na posição: {index+1}") # Retorna posição em um "Pódium" não da lista.
    except ValueError:
        print("Barcelona não encontrado.") # Retorna Mensagem de erro.

# Não funcionou no meu PyCharm sem isso então achei essa solução pesquisando, supostamente força a main a ser executada.
if __name__ == "__main__":
    main()
