import random

#1.1

# Abre o ficheiro de texto e devolve uma lista de strings
# onde cada elemento é uma linha
def ler_linhas(nome):
    with open(nome,"r",encoding = "utf-8") as f:
        return f.read().split("\n")

# Procura as marcas Start e End, para ignorar as linhas iniciais e finais
# devolvendo apenas as linhas do conteúdo
def extrair_corpo(linhas):
    inicio = 0
    fim = len(linhas)
    for i, linha in enumerate(linhas):
        if linha[0:12] == "*** START OF": # se os primeiros 12 caracteres da linha for ...
            inicio = i + 1           
        if linha[:10] == "*** END OF": # se os últimos 10 caracteres da linha for ...
            fim = i
    return linhas[inicio:fim]

def info(linhas):
    i=len(linhas)
    c=0
    for linha in linhas:
        linha=linha.split(" ")
        for l in linha: #VERIFICAR SE É PARA CONTAR ESPAÇOS OU NAO
            c+=len(l)
    return print(f"{i} linhas e {c} caractéres")

#1.2

fim = (".", "!", "?", ",")
def tokenizar(texto):
    texto = texto.lower() # em minúsculas
    tokens = [] # lista onde vai guardar os tokens finais
    palavra = "" # vai acumulando as letras da palavra atual
    for i in range(len(texto)):
        if texto[i].isalpha(): # se o carácter atual pertencer ao alfabeto
            palavra += texto[i] # acrescenta à palavra
        elif texto[i] in ("-", "'") and palavra != "" and i + 1 < len(texto) and texto[i + 1].isalpha():
            palavra += texto[i] # adiciona a letra à palavra quando o caracter atual é um hifen ou apostrofe e a palavra não está vazia (para garantir que estes simbolos estão no meio da palavra) e o próximo é uma letra
        else: # qualquer outro carácter termina a palavra
            if palavra != "": # limpa a variável e guarda na lista
                tokens.append(palavra) # adiciona à lista
                palavra = ""
            if texto[i] in fim: # se for um ponto, virgula, exclamação, ...
                if len(tokens) == 0 or tokens[-1] not in fim: # se estiver vazia ou se o último não for um sinal
                    tokens.append(texto[i]) # adiciona à lista
    if palavra != "": # se terminar numa letra, guarda a última palavra
        tokens.append(palavra)
    
    return tokens


#1.3

def contar_frequencias(tokens):
    frequencias = {}
    for token in tokens:
        if token in frequencias:
            frequencias[token]+=1 # se existe incrementa a contagem
        else:
            frequencias[token]=1 # se não existe cria no dicionário
    return frequencias

#1.4

def top_n(freqs, n):
    copia = freqs.copy() # Criar dicionário independente para puder apagar à vontade
    res = []
    for _ in range(min(n ,len(freqs))): # verifica se n é maior que o tam do dicionário
        max_i = None
        for i in copia:
            if max_i is None or copia[i] > copia[max_i]:
                max_i = i # se ainda não existe ou se o valor atual é maior que o maximo, guarda o token
        res.append((max_i ,copia[max_i])) # juntar o tuplo à lista resultado
        del(copia[max_i])# apaga para que no próximo ciclo não seja considerado
    return res

#início do 2

#2.1

def construir_bigramas(tokens):
    big={}
    for i in range(len(tokens)-1): # pois não pode contar o último token, pois não tem sucessor
        palavra = tokens[i]
        seguinte = tokens[i+1]
        if palavra not in big: # se a palavra ainda não esta no principal criamos o sub
            big[palavra] = {}
        sub_dic = big[palavra]
        if seguinte in sub_dic: # contar frequencia do token seguinte
            sub_dic[seguinte] += 1
        else:
            sub_dic[seguinte] = 1
    return big

#2.2

def probabilidade(modelo,a,b): # recebe o dict e duas strings
    # se a não tiver no modelo ou b não tiver no sub dicionário
    if a not in modelo or b not in modelo[a]: # a = palavra
        return 0.0                            # b = segunda palavra
    
    total_sucessores = sum(modelo[a].values()) # extrai apenas os valores
    
    return modelo[a][b] / total_sucessores

#2.3

def escolher_proxima(sucessores): # dicionário interior de uma palavra e sorteia a próxima, com base na contagem de cada uma
    acumulado=0
    total = sum(sucessores.values()) # soma todas as contagens
    r = random.randint(1,total) # sorteia entre 1 e total
    for palavra, contagem in sucessores.items():
        acumulado += contagem
        if acumulado >= r:
            return palavra

#2.4

def gerar_frase(modelo, max_tokens = 30):
    if "." not in modelo or not modelo["."]: # se não existir ponto ou se o dicionário do ponto estiver vazio
        return ""
    
    primeira_palavra = escolher_proxima(modelo["."]) # sorteia a primeira palavra --> a seguir a ponto
    frase = [primeira_palavra] # colocar numa lista para ir adicionando as palavras seguintes
    
    while len(frase) < max_tokens and frase[-1] not in fim: # garante que a frase nunca ultrapassa o limite de tokens e que termina com um pontuação
        palavra_atual = frase[-1] # a palavra atual é a última da lista
        if palavra_atual not in modelo or not modelo[palavra_atual]:
            break
        seguinte = escolher_proxima(modelo[palavra_atual])
        frase.append(seguinte)
    
    return frase

#2.5

def formatar(tokens):
    resultado = ""
    inicio_frase = True
    
    for token in tokens:
        if token in fim: # se for um sinal de pontuação
            resultado += token
            inicio_frase = True # a próxima palavra será o início de uma frase
        elif inicio_frase: # se for o início de uma frase
            if resultado != "":
                resultado += " " # adiciona espaço antes da palavra, se não for a primeira
            resultado += token.capitalize() # coloca a primeira letra em maiúscula
            inicio_frase = False
        else:
            resultado += " " + token # adiciona espaço antes da palavra
            
    return resultado

def gerar_texto(modelo)
        
        
def main():
    print(info(extrair_corpo(ler_linhas("texto.txt"))))
    print(top_n(contar_frequencias(tokenizar("O gato come.\nO gato dorme.\nO cão dorme.")),2))


if __name__ == "__main__":
    main()