# Sriviamo codice che modelli un semplice gestione aziendale
# Dovremmo prevedere la possibilità di definire entità che modellano i prodotti, i clienti,
# offrire interfacce per caloclare i prezzi, eventualmente scontate

class Prodotto:

    aliquota_iva = 0.22 # Variabile di classe --> Ogni prodotto la possiede, è la stessa per tutte le istanze che verranno create, tutti i hanno iva uguale

    def __init__(self, name : str, price : float, quantity : int, supplier : str):
        self.name = name
        self._price = None # in questo modo la variabile vera e propria è inizializzata e il setter guarda la condizione
        self.price = price
        self.quantity = quantity
        self.supplier = supplier
    
    def valore_netto(self): # metodi normali 
        return self.quantity * self._price
    
    def valore_lordo(self):
        netto = self.valore_netto()
        lordo = netto*(1*self.aliquota_iva)
        return lordo
    
    @classmethod # decoratore --> viene messo prima di un metodo e sta ad indicare che quel metodo è di classe non di istanza 
    def costruttore_con_quantita_uno(cls, name, price, supplier): # i metodi di classe non prendono come input self ma prendono come input cls perche non sono un metodo dell'istanza self ma dell'istanza cls
        cls(name, price, 1, supplier)
    
    @staticmethod # essendo un metodo statico non devo passare ne cls ne self, non sono associati a un istanza 
    def applica_sconto(prezzo, percentuale):
        return prezzo*(1 - percentuale)

    @property #ogni volta che metto @ cambio il contenuto semantico
    def price(self): # Getter
        return self._price
    @price.setter # posso definirlo solo se ho definito un getter
    def price(self, valore):
        if valore < 0:
            raise ValueError("Valore Negativo")
        self._price = valore





my_product1 = Prodotto(name = "Laptop", price = 1200, quantity = 12, supplier = "ABC")

print(f"Nome prodotto : {my_product1.name}") # Attributi pubblici, posso accederci direttamente
print(f"Prezzo prodotto {my_product1.price}") # Attributi pubblici, posso accederci direttamente

# Posso stampare in due modi diversi 

print(my_product1.valore_netto())
print(Prodotto.valore_netto(my_product1))

my_product2 = Prodotto(name="Mouse", price=10,quantity= 25, supplier="CDE")

print(f"Il totale lordo di myProduct1 è : {my_product1.valore_lordo()}") # uso metodo di istanza
p3 = Prodotto.costruttore_con_quantita_uno("Auricolari", 200.0, "ABC")

print(f"Prezzo scontato di myProduct1 {Prodotto.applica_sconto(my_product1.price, 0.15)}") # Metodo di classe

print("----------------------------")

print(f"valore lordo di myproduct 1: {my_product1.valore_lordo()}")
Prodotto.aliquota_iva = 0.26
print(f"valore lordo di myproduct 1: {my_product1.valore_lordo()}")

# Classe cliente con campi : nome, mail, categoria (gold, silver o bronze)
# Deve avere un metodo chiamato descrizione che deve restituire una stringa formattata come: 
# Cliente Fulvio Bianchi (gold) - fulvio@google.com

class Cliente:
    def __init__(self, name : str, mail : str, category : str):
        self.name = name
        self.mail = mail
        self._category = None
        self.category = category

    @property
    def category(self): return self._category
    @category.setter
    def category(self, valore):
        categorei_valide = {"Gold", "Silver", "Bronze"}
        if valore not in categorei_valide:
            raise ValueError("Categoria non valida")
        self._category = valore

    def descrizione(self):
        return f"Cliente {self.name} ({self.category}) - {self.mail}"
    
cliente1 = Cliente(name = "Fulvio Bianchi", mail="fulvio@google.com", category="gold")

cliente2 = Cliente(name = "Carlo Masone", mail="carlo.masone@google.com", category="Platinum") # Non va
print(cliente1.descrizione())




