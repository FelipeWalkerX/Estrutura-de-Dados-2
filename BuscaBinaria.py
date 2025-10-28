'''
def buscaBinaria (arquivo, chave, registro):
inicio = 0
fim = numeroRegistros(arquivo) - 1
enquanto (inicio <= fim)
 meio = (inicio + fim)/2
 registro = lerRegistroComRRN(arquivo, meio)
 se registro.chave == chave return (True)
 se registro.chave < chave: fim = meio -1
 senão: inicio = meio + 1
return (False)
'''


def buscaBinaria(arquivo, chave, registro):
    inicio = 0
    fim = numeroRegistros(arquivo) - 1
    while(inicio <= fim):
        meio = (inicio + fim) / 2
        registro = lerRegistroComRRN(arquivo, meio)
        if registro.chave == chave:
            return True
        elif registro.chave < chave:
            fim = meio - 1
        else:
            inicio = meio + 1
        return False

    
def numeroRegistros(arquivo):
    
    
def lerRegistroComRRN():
