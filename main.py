class Kompyuter:
    def __init__(self, nomi):
        self.nomi = nomi

    def yoqish(self):
        print("Yoqildi", end="")

class Noutbuk(Kompyuter):
    def yoqish(self):
        super().yoqish()
        print(", Noutbuk ishga tushdi")


k1 = Kompyuter("Dell")
n1 = Noutbuk("HP")

k1.yoqish()
n1.yoqish()
