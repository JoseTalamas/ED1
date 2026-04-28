from model.stack_node import Pila

class BraceCheckerModel:
    def __init__(self):
        self.pares = {')': '(', ']': '[', '}': '{'} #validacion de paréntesis

    def is_balanced(self, texto):
        pila = Pila()

        for caracter in texto:
            if caracter in self.pares.values():  
                pila.apilar(caracter)
            elif caracter in self.pares:  
                if pila.esta_vacia() or pila.cima() != self.pares[caracter]:
                    return False
                pila.desapilar()

        return pila.esta_vacia()