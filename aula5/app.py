from loja.loja import Loja

loja = Loja("Graffita")

loja.adicionar("Camiseta", 3)
loja.adicionar("Casaco", 5)

print(loja.total())