# --- DIAGRAMAS DE CONWAY ---
# ( = 80
# or = 300
# and = 310
# termino = 100
# factor = 500
# not = 320
# True = 330
# False = 340
# ) = 85
def expresion_logica(tokens, i):
  if i < len(tokens) and tokens[i] == 80:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA EL SIMBOLO ('

  while i < len(tokens) and tokens[i] in (
      300,
      310,
      100,
  ):  # or, and, termino 
    i = i + 1

  i, error = termino(tokens, i)
  if error != '':
    return i, error

  while i < len(tokens) and tokens[i] in (310, 500):  
    i = i + 1

  while i < len(tokens) and tokens[i] in (320, 80, 330, 340):  
    i = i + 1
    if tokens[i - 1] == 80:
      i, error = expresion_logica(tokens, i)
      if error != '':
        return i, error
      if i < len(tokens) and tokens[i] == 85:
        i = i + 1
      else:
        return i, 'ERROR: SE ESPERABA EL SIMBOLO )'

  if i < len(tokens) and tokens[i] == 85:  # ')'
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA EL SIMBOLO )'
  return i, ''

# def = 400
# identificador =1000
# , = 50
# : = 55
#

def funcion_python(tokens, i):

  if i < len(tokens) and tokens[i] == 400:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA LA PALABRA RESERVADA def'

  i, error = identificador(tokens, i)  
  if error != '':
    return i, error
 #Para parametros entre paraentesis
  if i < len(tokens) and tokens[i] == 80:  
    i = i + 1
    if i < len(tokens) and tokens[i] == 1000: 
      i, error = identificador(tokens, i)
      if error != '':
        return i, error
      while i < len(tokens) and tokens[i] == 50:  
        i = i + 1
        i, error = identificador(tokens, i)
        if error != '':
          return i, error
    if i < len(tokens) and tokens[i] == 85:  
      i = i + 1
    else:
      return i, 'ERROR: SE ESPERABA EL SIMBOLO )'

  if i < len(tokens) and tokens[i] == 55:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA EL SIMBOLO :'

  
  if i < len(tokens) and tokens[i] == 410:  
    i = i + 1
  else:
    while i < len(tokens) and tokens[i] == 420:  
      i = i + 1
      
      while i < len(tokens) and tokens[i] == 430:  
        i = i + 1
  return i, ''

# for = 450
# in = 460
# else = 230
def bucle_for_python(tokens, i):
  if i < len(tokens) and tokens[i] == 450:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA LA PALABRA RESERVADA for'

  i, error = identificador(tokens, i)  
  if error != '':
    return i, error

  if i < len(tokens) and tokens[i] == 460:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA LA PALABRA RESERVADA in'

  i, error = expresion(tokens, i)  
  if error != '':
    return i, error

  if i < len(tokens) and tokens[i] == 55:  
    i = i + 1
  else:
    return i, 'ERROR: SE ESPERABA EL SIMBOLO :'

  if i < len(tokens) and tokens[i] == 410:  
    i = i + 1
  else:
    # suite y opcional else
    while i < len(tokens) and tokens[i] == 470:  
      i = i + 1
    if i < len(tokens) and tokens[i] == 230:  
      i = i + 1
      if i < len(tokens) and tokens[i] == 55:  
        i = i + 1
      if i < len(tokens) and tokens[i] == 480:  
        i = i + 1
  return i, ''
