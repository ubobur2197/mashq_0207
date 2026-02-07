# 1
class Kitob:
    def __init__(self, nom, muallif, narx):
        self.nom = nom
        self.muallif = muallif
        self.narx = narx

    def malumot(self):
        return f"Nom: {self.nom}, Muallif: {self.muallif}, Narx: {self.narx}"

    def narx_ozgartir(self, yangi_narx):
        if yangi_narx > 0:
            self.narx = yangi_narx


# 2
class Talaba:
    def __init__(self, ism, kurs, baholar):
        self.ism = ism
        self.kurs = kurs
        self.baholar = baholar

    def malumot(self):
        return f"Ism: {self.ism}, Kurs: {self.kurs}, Baholar: {self.baholar}"

    def orta_baho(self):
        if self.baholar:
            return sum(self.baholar) / len(self.baholar)
        return 0


# 3
class Avtomobil:
    def __init__(self, model, yil, tezlik=0):
        self.model = model
        self.yil = yil
        self.tezlik = tezlik

    def malumot(self):
        return f"Model: {self.model}, Yil: {self.yil}, Tezlik: {self.tezlik}"

    def tezlik_oshir(self, qiymat):
        self.tezlik += qiymat


# 4
class BankHisob:
    def __init__(self, egasi, balans=0):
        self.egasi = egasi
        self.__balans = balans

    def balansni_kor(self):
        return self.__balans

    def pul_qosh(self, summa):
        if summa > 0:
            self.__balans += summa


# 5
class Mahsulot:
    def __init__(self, nom, narx, miqdor):
        self.nom = nom
        self.narx = narx
        self.miqdor = miqdor


class Dokon:
    def __init__(self):
        self.mahsulotlar = []

    def mahsulot_qosh(self, mahsulot):
        self.mahsulotlar.append(mahsulot)

    def umumiy_qiymat(self):
        return sum(m.narx * m.miqdor for m in self.mahsulotlar)
