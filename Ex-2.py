#/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():
    # Inicialização dos dados
    lojaa = {"S24","S24FE","S25", "S25+", "S25 Ultra","Iphone 16"}
    lojab = {"Iphone 16", "Iphone 16e"}

    # Cálculo da intercessão
    intersection = set(lojaa).intersection(lojab)

    # Saídas
    print(f"Modelos disponíveis na Super Loja A: {lojaa}")
    print(f"Modelos disponíveis na Loja B: {lojab}")
    print(f"Modelos disponíveis em ambas: {intersection}")

# Não funcionou no meu PyCharm sem isso então achei essa solução pesquisando, supostamente força a main a ser executada
if __name__ == "__main__":
    main()