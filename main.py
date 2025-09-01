def main():
    texto = input("Digite uma mensagem: ")
    textoCompactado = ""
    palavras = texto.split()

    for i in range(len(palavras)):
        textoCompactado = textoCompactado + compactString(palavras[i])
    print(textoCompactado)

def compactString(string):
    
    #Caso a string seja muito curta devolvemos ela
    if len(string) <= 2:
        return string

    #Iniciando a função principal
    contagem = 1
    stringComprimida = ""

    #Iterando pela string
    for i in range(1, len(string)):
        curLetter = string[i]
        pastLetter = string[i-1]

        #Verificando se as letras são iguais e se for somamos um a contagem
        if pastLetter == curLetter:
            contagem += 1
        #Se as letras forem diferentes concatenamos ela e resetamos a contagem
        else:
            stringComprimida = stringComprimida + pastLetter + str(contagem)
            contagem = 1
    #Adicionando a ultima letra pois ela não é lida pelo looping
    stringComprimida = stringComprimida + string[int(len(string)) - 1] + str(contagem)

    #Analisando qual é a menor e devolvendo ela
    if len(stringComprimida) < len(string):
        return stringComprimida
    else:
        return string

main()