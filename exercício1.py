'''
1. A Ficha do Aventureiro (Alinhamento e Preenchimento com f-strings) 
Crie um programa que leia o nome de um personagem de RPG, sua classe e seu nível. O programa deve exibir uma ficha resumida onde os textos fiquem alinhados à esquerda (ocupando 20 espaços preenchidos com pontos) e o nível fique alinhado à direita (ocupando 5 espaços). 

Exemplo de Entrada: 
Nome: Thrall 
Classe: Xamã 
Nível: 85 

Exemplo de Saída:
Nome................Thrall 
Classe..............Xamã 
Nível...................85
'''

nome = 'Thrall'
classe = 'Xamã'
nivel = 85

#Sem alinhamento
print('Nome' + '.' * 20 + nome)
print('Classe' + '.' * 20 + classe)
print('Nível' + '.' * 20 + str(nivel))
print()
#Com alinhamento, usando o format
print('{:.<20}{}'.format('Nome', nome))
print('{:.<20}{}'.format('Classe', classe))
print('{:.<20}{}'.format('Nível', nivel))