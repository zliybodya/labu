class laba8:
    def __init__(self, filename:str) -> None:
        self.filename = filename
        self.data = []
        self.bad_rows = 0
        self.idlist = []
        self.read()
        self.main()
    def main(self):
        a = -1
        print(
            "1. Show all records\n2. Add record\n3. Search by category\n4. Delete record by id\n5. Statistics\n6. <назва особливої операції варіанта>\n7. Save report to report.txt\n0. Save and exit1")

        while True:

            if a == -1:
                a = int(input())
            elif a == 6:
                self.idk()
                a = -1
            elif a == 2:
                self.addrow()
                a = -1
            elif a == 4:
                self.removerow()
                a = -1
            elif self.data == []:
                print("No data found in the file.")
                a = -1
            elif a == 1:
                self.pokazaty()
                a = -1

            elif a == 3:
                self.search_by_cat()
                a = -1

            elif a == 5:
                self.pokazaty_stat()
                a = -1
            elif a == 7:
                self.report()
                a = -1
            elif a == 0:
                break
    def idk(self):
        a = 0
        for i in self.data:
            if i[3] < 10:
                print(f"{i[0]}, {i[1]} need {10-i[3]}")
                a += i[4] * (10-i[3])
        print(f"Total cost: {a}")
    def read(self) -> None:
        self.bad_rows = 0
        with open(self.filename, 'r') as file:
            a = file.readlines()
            for line in a[1:]:
                line = line.strip().split(",")
                try:
                    line = [int(line[0]), line[1], line[2], int(line[3]), float(line[4])]
                except:
                    None
                    continue
                if self.check(line):
                    self.data.append(line)
                    self.idlist.append(line[0])
                else:
                    self.bad_rows += 1
    def check(self, line:list) -> bool:
        durnuchia = ["paper", "writing", "office"]
        if (
            len(line) == 5 and
            line[0] not in self.idlist and
            type(line[0]) == int and
            line[0] > 0 and
            type(line[1]) == str and
            line[1] != "" and
            line[2] in durnuchia and
            type(line[3]) == int and
            line[3] > -1 and
            type(line[4]) == float and
            line[4] > 0
            ):
            return True
        return False

    def pokazaty(self):
        self.read()
        print("Поганих рядків:", self.bad_rows)
        print("\n".join(str(row) for row in self.data))
    def addrow(self):
        while True:
            a = input("впишіть будь ласка новий товар через кому без пробілів у форматі id,name,category,quantity,price:")
            a = a.split(",")
            try:
                a = [int(a[0]), a[1], a[2], int(a[3]), float(a[4])]
            except:
                None
            if self.check(a):
                self.data.append(a)
                self.idlist.append(a[0])
                with open(self.filename, "a") as f:
                    f.write("\n")
                    f.write(",".join(str(i) for i in a))
                break

    def removerow(self):
        try:
            a = int(input("шо видалити:"))
        except ValueError:
            print("id має бути числом")
            return
        if a not in self.idlist:
            print("такого id нема")
            return

        self.idlist.remove(a)
        self.data = [row for row in self.data if row[0] != a]

        with open(self.filename, "r") as f:
            header = f.readline()  # зберігаємо шапку
        with open(self.filename, "w") as f:
            f.write(header)
            for row in self.data:
                f.write(",".join(str(j) for j in row) + "\n")
    def search_by_cat(self):
        a = input("впишіть категорію:")
        for row in self.data:
            if row[2] == a:
                print(row)

    def statistic(self):
        a = 0
        b = 0
        paper = 0
        writing = 0
        office = 0
        for i in self.data:
            a += i[3]
            b += i[3] * i[4]
            if i[2] == "paper":
                paper += i[4] * i[3]
            if i[2] == "writing":
                writing += i[4] * i[3]
            if i[2] == "office":
                office += i[4] * i[3]
        numbers = {"paper": paper, "writing": writing, "office": office}
        c = max(numbers, key=numbers.get)

        return f"товарів {len(self.data)}\nвсього товарів {a}\nціна всього {b}\nнайбільш дорогі в сумі у категорії {c}({numbers[c]})"

    def pokazaty_stat(self):
        print(self.statistic())

    def report(self):
        with open("report.txt", "w") as f:
            f.write(self.statistic() + "\n")
            f.write("\nтреба докупити:\n")
            for row in self.data:
                if row[3] < 10:
                    f.write(f"{row[0]} | {row[1]} | {row[2]} | залишилось {row[3]}\n")
        print("збережено в report.txt")

ob = laba8("task.csv")











