
#6-misol
class Ishchi:
    def __init__(self, fullname, oylik):
        self.fullname = fullname
        self.oylik = oylik
        self.__oylik = 0

    def oshirish(self, qiymat):
        self.__oylik += qiymat

    def kamaytir(self, qiymat):
        self.__oylik -= qiymat

    def info(self):
        print(f"ismi: {self.fullname}")
        print(f"oyligi: {self.__oylik}")

i1 = Ishchi("Aziza", "2mln")
i1.info()
