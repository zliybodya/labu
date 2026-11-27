class wseDliaLaby():
    def __init__(self, filename:str|None = None, number:list[float] | None = None) -> None:
        self.filename = filename
        self.number = number
    def read_number(self):
        with open(self.filename) as f:
            self.number = list(map(float, f.read().splitlines()))
    def avarage(self):
        if self.number == []:
            return 0.0
        else:
            return sum(self.number) / len(self.number)
    def count_above(self, limit:float) -> int:
        a = []
        for ii in self.number:
            if ii > limit: a.append(ii)
        return len(a)
    def write_report(self):
        self.read_number()
        if self.number == []:
            days = 0
        else:
            days = len(self.number)

        with open("report.txt", "w") as f:
            f.write(f"Days: {days}\nAvarage: {self.avarage()}\nAbove avarage: {self.count_above(self.avarage())}\n ")



print(wseDliaLaby(number=[2,4,6]).avarage())
print(wseDliaLaby(number=[]).avarage())
print(wseDliaLaby(number=[1.5,2.5]).avarage())
print(wseDliaLaby(number=[1,5,7,3]).count_above(4))
print(wseDliaLaby(number=[1,5,7,3]).count_above(7))
print(wseDliaLaby(number=[]).count_above(0))
wseDliaLaby(filename = "temperatures.txt").write_report()