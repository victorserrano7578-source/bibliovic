class Material:
    def __init__(self, i, nom, costo, cat):
        self.i = i
        self.nom = nom
        self.costo = costo
        self.cat = cat
        self.disp = True

    def mostrar_detalle(self):
        return f"ID: {self.i} | {self.nom} (${self.costo}) - Cat: {self.cat}"


class Libro(Material):
    def __init__(self, i, nom, costo, cat, autor):
        Material.__init__(self, i, nom, costo, cat)
        self.autor = autor


class MatDigital(Material ):
    def __init__(self, i, nom, costo, cat, link):
        Material.__init__(self, i, nom, costo, cat)
        self.link = link


class Usuario:
    def __init__(self, apodo, pts):
        self.apodo = apodo
        self.pts = pts
        self.cosas_rentadas = []