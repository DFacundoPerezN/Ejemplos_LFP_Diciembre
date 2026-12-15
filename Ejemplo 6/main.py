
TK_SUMA = '+'
TK_RESTA = '-'
TK_DIVI = '/'
TK_MULTI = '*'

# [a_z][A_Z]+

# "e+g+e+h"

def analizadorLex(entrada:str):
    entrada = entrada.strip()
    salida = []
    id = ""

    for caracter in entrada:

        if caracter.isalpha():
            id += caracter
            continue
        
        if id != "":
            salida.append({"ID",id})  
            id = ""
        
        if caracter == TK_SUMA:
            salida.append({"TK_SUMA",'+'})

        elif caracter == TK_RESTA:
            salida.append({"TK_RESTA",'-'})
            
        elif caracter == TK_DIVI:
            salida.append({"TK_DIVI",'/'})

        elif caracter == TK_MULTI:
            salida.append({"TK_MULTI",'*'})

        else:
            print("Caracter no valido")
        
    if id != "":
        salida.append({"ID",id})  
    
    return salida

print(analizadorLex("numero+varible/constante*valor"))

def confirmarNum(entrada):
    decimal = False

    if entrada[0] == '.': return False

    for caracter in entrada:

        if 47 < ord(caracter) < 58:
            continue

        elif caracter == '.' and not(decimal):
            decimal = True

        else:
            return False

    if caracter == '.':
        return False
    
    return True

print(confirmarNum("1324678.9"))
print(confirmarNum("99."))
print(confirmarNum(".8"))

def confirmarWhile(entrada): # Entrada == while ?
    estadoAct = 0

    for caracter in entrada:

        match estadoAct:

            case 0:
                if caracter != 'w': 
                    return False
                estadoAct = 1

            case 1:
                if caracter != 'h': 
                    return False
                estadoAct = 2

            case 2:
                if caracter != 'i': 
                    return False
                estadoAct = 3

            case 3:
                if caracter != 'l': 
                    return False
                estadoAct = 4

            case 4:
                if caracter != 'e': 
                    return False
                estadoAct = 5

    if estadoAct != 5: #Si el estado actual no es el final devuelve Falso
        return False
    
    return True

print(confirmarWhile("while"))
print(confirmarWhile("whi"))
print(confirmarWhile("89"))