#/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():

        # Entradas
        nome = input("Digite o seu nome: ")
        media = float(input("Digite a sua média: "))

        # Estrutura de decisão para determinar aprovação
        if (media >= 50):
            aluno = {'nome':nome,
                     'media':media,
                     'situacao': 'AP'}
        else:
            aluno = {'nome': nome,
                     'media': media,
                     'situacao': 'RP'}

        # Saída
        print(aluno)

# Não funcionou no meu PyCharm sem isso então achei essa solução pesquisando, supostamente força a main a ser executada
if __name__ == "__main__":
    main()