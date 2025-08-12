class User:
    def __init__(self, name, age, weight, height):
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height

    def calculate_imc(self):
        if self.altura <= 0:
            raise ValueError("Altura deve ser maior que zero.") #Verificar se vai poder ter esse error aqui
        altura_metros = self.altura / 100  
        imc = self.peso / (altura_metros ** 2)
        return round(imc, 2)
    
    def calculate_tmb(self):
        if self.idade <= 0 or self.peso <= 0 or self.altura <= 0:
            raise ValueError("Idade, peso e altura devem ser maiores que zero.")
        tmb = 10 * self.peso + 6.25 * self.altura - 5 * self.idade + 5
        return round(tmb, 2)