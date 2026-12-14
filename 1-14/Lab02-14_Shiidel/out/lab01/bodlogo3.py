# Бодлого 3. Утас цэнэглэх
class Utas:
    def tsenegleh(self, huvi):
        self.tseneg = self.tseneg + huvi      # одоогийн цэнэг дээр нэмнэ
        print(f"{huvi}% цэнэглэлээ. Одоо {self.tseneg}%")


bat = Utas()
bat.tseneg = 20
saraa = Utas()
saraa.tseneg = 50
print("Батын утас: ", end="")
bat.tsenegleh(30)
print("Сараагийн утас: ", end="")
saraa.tsenegleh(10)
print(bat.tseneg, saraa.tseneg)   # хоёр утас тусдаа
