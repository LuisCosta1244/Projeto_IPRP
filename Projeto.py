# ----------------------------------------------
# Introdução à Programa ção e Resolu ção de Problemas
# Mini-Projeto : Um Modelo de Linguagem Probabilístico
#
# Grupo :
# 2025218580
# 2022273027
# ----------------------------------------------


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
    FIM = len(linhas)
    for i, linha in enumerate(linhas):
        if linha[0:12] == "*** START OF": # se os primeiros 12 caracteres da linha for ...
            inicio = i + 1           
        if linha[:10] == "*** END OF": # se os últimos 10 caracteres da linha for ...
            FIM = i
    return linhas[inicio:FIM]

def info(linhas):
    i=len(linhas)
    c=0
    for linha in linhas:
        linha=linha.split(" ")
        for l in linha: #VERIFICAR SE É PARA CONTAR ESPAÇOS OU NAO
            c+=len(l)
    return print(f"{i} linhas e {c} caractéres")

#1.2

FIM = (".", "!", "?")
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
            if texto[i] in FIM: # se for um ponto, virgula, exclamação, ...
                if len(tokens) == 0 or tokens[-1] not in FIM: # se estiver vazia ou se o último não for um sinal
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

def gerar_frase(modelo, max_tokens=30):
    if "." not in modelo or not modelo["."]:
        return []
    
    primeira_palavra = escolher_proxima(modelo["."]) # sorteia a primeira palavra --> a seguir a ponto
    frase = [primeira_palavra] # colocar numa lista para ir adicionando as palavras seguintes
    
    while len(frase) < max_tokens and frase[-1] not in FIM: # garante que a frase nunca ultrapassa o limite de tokens e que termina com um pontuação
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
        if token in FIM: # se for um sinal de pontuação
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

def gerar_texto(modelo, n_frase):
    todos_tokens = []
    for i in range (n_frase):
        frase = gerar_frase(modelo)
        todos_tokens.extend(frase) # adiciona os tokens da frase à lista geral
    return formatar(todos_tokens) # formata a lista de tokens em uma string
        
        
# inicio do 3

#3.1

def construir_modelo(tokens, n):
    modelo = {}  # Dicionário principal: contexto -> tokens seguintes e respetivas contagens

    # Percorre as posições que ainda têm n tokens de contexto
    # e um token seguinte
    for i in range(len(tokens) - n):

        # Guarda os n tokens consecutivos como tuplo
        # Este tuplo será a chave do modelo
        contexto = tuple(tokens[i:i+n])

        # Obtém o token que aparece imediatamente depois do contexto
        seguinte = tokens[i+n]

        # Se o contexto ainda não existe, cria o seu dicionário de sucessores
        if contexto not in modelo:
            modelo[contexto] = {}

        # Se este token seguinte já apareceu para o contexto, soma 1
        if seguinte in modelo[contexto]:
            modelo[contexto][seguinte] += 1
        # Caso contrário, começa a contagem em 1
        else:
            modelo[contexto][seguinte] = 1

    # Devolve o modelo completo
    return modelo

#3.2

def gerar(modelo, max_tokens=40):
    possiveis = []
    for ctx in modelo: # procura no modelo todas as chaves (contextos) que começam com ponto
        if ctx[0] == ".": # e que não têm mais nenhum ponto no resto
            tem_FIM = False
            for tok in ctx[1:]:
                if tok in FIM:
                    tem_FIM = True
            if not tem_FIM:
                possiveis.append(ctx)

    # Caso não existam contextos iniciais no modelo, devolve lista vazia
    if not possiveis:
        return []

    # Sortear um contexto inicial e iniciar a frase sem o "." inicial
    contexto = random.choice(possiveis)
    frase = list(contexto[1:])

    # Gerar tokens até sair um sinal de FIM, atingir max_tokens
    # ou chegar a um contexto sem sucessores no modelo
    while (len(frase) == 0 or frase[-1] not in FIM) and len(frase) < max_tokens:
        if contexto not in modelo or not modelo[contexto]:
            break
        # Escolher o próximo token proporcionalmente às frequências
        novo = escolher_proxima(modelo[contexto])
        frase.append(novo)
        # remove o token mais antigo e junta o novo no FIM
        contexto = contexto[1:] + (novo,)

    return frase

#3.3

def gerar_texto_n(modelo, n_frases):
    todos_tokens = []
    for _ in range(n_frases):
        frase = gerar(modelo)
        todos_tokens.extend(frase)
    return formatar(todos_tokens)


# inicio do 4


#4.1
def distribuicao_temp(sucessores, T):
    # Calcula contagem ** (1/T) para cada palavra e a soma total
    pesos = {}
    soma = 0.0
    for palavra, contagem in sucessores.items():
        p = contagem ** (1 / T)
        pesos[palavra] = p
        soma += p

    # Normaliza cada peso pela soma para obter probabilidades (entre 0 e 1)
    dist = {}
    for palavra, p in pesos.items():
        dist[palavra] = p / soma
    return dist


def escolher_proxima_temp(sucessores, T):
    dist = distribuicao_temp(sucessores, T)
    r = random.random()  # Decimal aleatório entre 0.0 e 1.0
    acumulado = 0.0
    ultima = ""
    for palavra, prob in dist.items():
        ultima = palavra
        acumulado += prob
        if acumulado >= r:
            return palavra
    # Proteção caso a soma dos floats fique em 0.9999999999999999
    return ultima


def gerar_temp(modelo, T, max_tokens=40):
    # Mesma lógica do 3.2, mas usa escolher_proxima_temp em vez de escolher_proxima
    possiveis = []
    for ctx in modelo:
        if ctx[0] == ".":
            tem_FIM = False
            for tok in ctx[1:]:
                if tok in FIM:
                    tem_FIM = True
            if not tem_FIM:
                possiveis.append(ctx)

    if not possiveis:
        return []

    contexto = random.choice(possiveis)
    frase = list(contexto[1:])

    while (len(frase) == 0 or frase[-1] not in FIM) and len(frase) < max_tokens:
        if contexto not in modelo or not modelo[contexto]:
            break
        novo = escolher_proxima_temp(modelo[contexto], T)
        frase.append(novo)
        contexto = contexto[1:] + (novo,)

    return frase


#4.2
def guardar_texto(texto, nome):
    # Abre o ficheiro em modo de escrita ("w") com UTF-8 e grava a string
    with open(nome, "w", encoding="utf-8") as f:
        f.write(texto)


        
def main():
    linhas_ficheiro = ler_linhas("amor_de_perdicao.txt")
    linhas = extrair_corpo(linhas_ficheiro)

    total_caracteres = 0
    for linha in linhas:
        total_caracteres += len(linha)
    print("Número de linhas:", len(linhas))
    print("Número de caracteres:", total_caracteres)

    texto = " ".join(linhas)
    tokens = tokenizar(texto)
    print("Número de tokens:", len(tokens))

    freqs = contar_frequencias(tokens)
    print("10 palavras mais frequentes:", top_n(freqs, 10))

    modelo_bi = construir_bigramas(tokens)
    print("\nSucessores de 'mar':", modelo_bi.get("mar", {}))
    print("Probabilidade P('mar' | 'o'):", probabilidade(modelo_bi, "o", "mar"))

    vezes_gato = 0
    for _ in range(10000):
        if escolher_proxima({"gato": 3, "cão": 1}) == "gato":
            vezes_gato += 1
    print("Vezes que saiu 'gato' em 10000:", vezes_gato)

    print("\n--- 2.4: 5 frases (listas de tokens) ---")
    for _ in range(5):
        print(gerar_frase(modelo_bi))

    print("\n--- 2.5: Parágrafo de 5 frases ---")
    print(gerar_texto(modelo_bi, 5))

    for n in [1, 2, 3]:
        m = construir_modelo(tokens, n)
        for _ in range(100):
            frase = gerar(m)
            seq = ["."] + frase
            for i in range(len(seq) - n):
                ctx = tuple(seq[i:i + n])
                prox = seq[i + n]
                assert ctx in m and prox in m[ctx]
    print("\nTeste automático 3.2 passou com sucesso!")

    for n in [1, 2, 3, 4]:
        m = construir_modelo(tokens, n)
        print(f"\n--- 3.3: Modelo n={n} ---")
        print(gerar_texto_n(m, 5))

    modelo_2 = construir_modelo(tokens, 2)
    for temp in [0.3, 1, 2]:
        print(f"\n--- 4.1(d): Temperatura T={temp} (n=2) ---")
        for _ in range(3):
            print(formatar(gerar_temp(modelo_2, temp)))

    n_escolhido = 2
    temp_escolhida = 0.8
    modelo_final = construir_modelo(tokens, n_escolhido)

    tokens_finais = []
    for _ in range(10):
        tokens_finais.extend(gerar_temp(modelo_final, temp_escolhida))

    texto_final = formatar(tokens_finais)
    comentario = (
        f"\n\n# Parâmetros: n={n_escolhido}, T={temp_escolhida}. "
        "Apreciação: Com n=2 e T=0.8 o texto mantém boa fluidez sintática e o "
        "vocabulário de Camilo Castelo Branco, equilibrando coerência e originalidade "
        "sem copiar frases inteiras do livro."
    )
    guardar_texto(texto_final + comentario, "meu_texto.txt")
    print("\nFicheiro 'meu_texto.txt' guardado com sucesso!")


if __name__ == "__main__":
    main()