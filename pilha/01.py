class Pilha:
    def __init__(self):
        self.dados = []

    def empilhe(self,x):
        self.dados.append(x)

    def desempilha(self):
        return self.dados.pop()

    def vazia(self):
        return self.dados == []

    def topo(self):
        return self.dados[-1]

    def mostrar(self):
        return print(self.dados)

    def tamanho(self):
        return len(self.dados)

def crescente(pilha):
    p2 = Pilha()

    while not pilha.vazia():
        p2.empilhe(pilha.desempilha())

    for i in range(p2.tamanho()-1):
        for j in range(p2.tamanho() - i -1):
            if p2.dados[j] > p2.dados[j+1]:
                aux = p2.dados[j]
                p2.dados[j] = p2.dados[j+1]
                p2.dados[j+1] = aux

    for item in p2.dados:
        pilha.empilhe(item)

def media(pilha):
    p1 = Pilha()
    soma = 0

    while not pilha.vazia():
        x = pilha.desempilha()
        soma = soma + x
        p1.empilhe(x)

    while not p1.vazia():
        pilha.empilhe(p1.desempilha())

    return print(soma / pilha.tamanho())

def contar_elemento(pilha):

    aux = Pilha()
    qnt = 0

    while not pilha.vazia():
        x = pilha.desempilha()
        qnt +=1
        aux.empilhe(x)

    while not aux.vazia():
        pilha.empilhe(aux.desempilha())

    return print(qnt)

def maior(pilha):

    maior = pilha.desempilha()
    aux = Pilha()
    aux.empilhe(maior)

    while not pilha.vazia():
        x = pilha.desempilha()
        aux.empilhe(x)

        if x > maior:
            maior = x

    while not aux.vazia():
        pilha.empilhe(aux.desempilha())

    return print(maior)

def menor(pilha):

    menor = pilha.desempilha()
    aux = Pilha()
    aux.empilhe(menor)

    while not pilha.vazia():
        x = pilha.desempilha()
        aux.empilhe(x)

        if x < menor:
            menor = x

    while not aux.vazia():
        y = aux.desempilha()
        pilha.empilhe(y)

    return print(menor)

def remover_par(pilha):

    aux = Pilha()

    while not pilha.vazia():
        x = pilha.desempilha()
        if x % 2 != 0:
            aux.empilhe(x)

    while not aux.vazia():
        y = aux.desempilha()
        pilha.empilhe(y)

    return print(pilha.dados)


p1 = Pilha()
p1.empilhe(1)
p1.empilhe(2)
p1.empilhe(7)
p1.empilhe(2)
p1.empilhe(9)
p1.mostrar()
media(p1)
p1.mostrar()
contar_elemento(p1)
p1.mostrar()
maior(p1)
menor(p1)
remover_par(p1)