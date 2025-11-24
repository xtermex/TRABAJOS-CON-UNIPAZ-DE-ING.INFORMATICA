class avatar_medieval:

    def __init__(self, avatar, name, descripcion, color_cabello, orejas, color_tunica, arma_principal):
        self.avatar = avatar
        self.name = name
        self.descripcion = descripcion
        self.color_cabello = color_cabello
        self.orejas = orejas
        self.color_tunica = color_tunica
        self.arma_pricipal = arma_principal

    def hablar(self):
       print(f"{self.name}: ¡hola! soy un {self.avatar} del mundo de zelda; me llamo {self.name}.")

    def describir(self):
        print(f"{self.descripcion}: Un joven elfo de cabello {self.color_cabello}, orejas {self.orejas}, Usualmente viste una túnica de color {self.color_tunica}, Porta un arma que es la {self.arma_pricipal}.")
    
    def usar_arma(self):
        print(f"{self.name} saca su {self.arma_pricipal} y se prepara para luchar contra Ganon.")

avatar1 = avatar_medieval("GUERRERO", "XTERMEX", "HEROE", "RUBIO/CASTAÑO", "PUNTIAGUDAS", "VERDE", "ESPADA MAESTRA ZELDA")
print(f"avatar1 info:{avatar1.avatar},{avatar1.name}")
print(f"avatar1 descripcion:{avatar1.color_cabello},{avatar1.orejas},{avatar1.color_tunica},{avatar1.arma_pricipal}")

avatar1.hablar()
avatar1.describir()
avatar1.usar_arma()