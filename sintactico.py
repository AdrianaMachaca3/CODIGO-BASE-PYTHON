def emparejar(tokens, i, esperado):         
    if i < len(tokens) and tokens[i] == esperado:
        return True, i + 1
    return False, i

def secuencia(tokens, i, lista):            
    for esperado in lista:
        ok, i = emparejar(tokens, i, esperado)
        if not ok:
            return False, i
    return True, i

def expresion(tokens, i):
    if i < len(tokens) and tokens[i] in (100, 110, 120):
        return True, i + 1
    return False, i

def lectura(tokens, i):
    return secuencia(tokens, i, [400, 300, 100, 301, 302])

def mostrar(tokens, i):
    ok, i = secuencia(tokens, i, [410, 300])
    if not ok:
        return False, i
    ok, i = expresion(tokens, i)
    if not ok:
        return False, i
    while i < len(tokens) and tokens[i] == 303:
        ok, i = expresion(tokens, i + 1)
        if not ok:
            return False, i
    return secuencia(tokens, i, [301, 302])

def analizar(tokens):
    i = 0
    while i < len(tokens):
        if tokens[i] == 400:
            ok, i = lectura(tokens, i)
        elif tokens[i] == 410:
            ok, i = mostrar(tokens, i)
        else:
            ok = False
        if not ok:
            encontrado = tokens[i] if i < len(tokens) else "fin del texto"
            return f"Error sintáctico en la posición {i}: se encontró {encontrado}"
    return "Sintaxis correcta"

print(analizar([400, 300, 100, 301, 302]))                          # leer(a);
print(analizar([410, 300, 120, 303, 100, 301, 302]))                # imprimir("x", a);
print(analizar([400, 300, 100, 301, 302, 410, 300, 100, 301, 302])) # leer(a); imprimir(a);
print(analizar([400, 300, 100, 302]))                               # leer(a;
print(analizar([410, 300, 301, 302]))                               # imprimir();
print(analizar([400, 300, 100, 301]))                               