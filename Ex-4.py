#/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():
    # Entradas

    pessoas = {input('Digite o 1o nome: '): float(input('Digite o 1o peso: ')),
               input('Digite o 2o nome: '): float(input('Digite o 2o peso: ')),
               input('Digite o 3o nome: '): float(input('Digite o 3o peso: ')), }

    print(f"Pessoa mais pesada: {max(pessoas)}")
    print(f"Pessoa mais leve: {min(pessoas)}")

    # Saída

# Não funcionou no meu PyCharm sem isso então achei essa solução pesquisando, supostamente força a main a ser executada
if __name__ == "__main__":
    main()