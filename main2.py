import os
class Match:
    def __init__(self, hero, kills, deaths, assists, win):
        self.hero = hero
        self.kills = kills
        self.deaths = deaths
        self.assists = assists
        self.win = win
    def kda(self):
        x =(self.kills + self.assists) / max(self.deaths, 1)
        return round(x,2)
    def getInfo(self):
        if self.win == "да":
            result = "Победа!!!!!!!!!!!!!!!!!!!!!!!! ez mid"
            return f"{self.hero}: {self.kills}/{self.deaths}/{self.assists} (KDA: {self.kda()}) {result}"
        else:
            result = "проиграли, го некст"
            return f"{self.hero}: {self.kills}/{self.deaths}/{self.assists} (KDA: {self.kda()}) {result}"

class MatchTracker:
    def __init__(self,matches=[]):
        self.matches = matches
        self.readFile()
    def addMatch(self, match):
        self.matches.append(match)
    def showMatches(self):
        for el in self.matches:
            print(el.getInfo())
    def totalMatches(self):
        total = 0
        total = len(self.matches)
        return total
    def totalWins(self):
        wins = 0
        for el in self.matches:
            if el.win == "да":
                wins += 1
        return wins
    def winrate(self):
        if self.totalMatches() == 0:
            return 0
        return (self.totalWins() / self.totalMatches()) * 100
    def saveToFile(self, filename="MatchTracker.txt"):
        with open(filename, "w", encoding="utf-8") as M:
            for i, el in enumerate(self.matches):
                information = f"{el.hero}|{el.kills}|{el.deaths}|{el.assists}|{el.win}"
                if i > 0:
                    M.write("\n")
                M.write(information)
    def bestHero(self):
        if self.matches == []:
            return None
        else:
            new = dict()
            for el in self.matches:
                kdaVal = el.kda()
                if el.hero not in new:
                    new[el.hero] = [kdaVal]
                else:
                    new[el.hero].append(kdaVal)
        bestHero = None
        bestAvg = -1
        for hero, kda in new.items():
            avg = sum(kda)/len(kda)
            if avg > bestAvg:
                bestAvg = avg
                bestHero = hero
        return bestHero
    def readFile(self, filename="MatchTracker.txt"):
        try:
            with open(filename, "r", encoding="utf-8") as M:
                for line in M:
                    newArg =  line.strip().split("|")
                    if len(newArg) == 5:
                        hero = newArg[0]
                        kills = int(newArg[1])
                        deaths = int(newArg[2])
                        assists = int(newArg[3])
                        win = newArg[4] in ("да", "True", "yes", "1")
                        match = Match(hero, kills, deaths, assists, win)
                        self.matches.append(match)
        except FileNotFoundError:
            print("Файл не найден")

intro = ("=== Dota 2 Match Tracker ===\n1. Добавить матч\n2. Показать историю матчей"
         "\n3. Показать статистику\n4. Показать лучшего героя\n5. Выйти")
traker = MatchTracker()

while True:
    print(intro)
    x = input("\nВведите число для выбора: ")
    try:
        x = int(x)
        if x == 1:
            hero = input("Введите название героя: ")
            kills = int(input("Введите количество убийств: "))
            deaths = int(input("Введите количество смертей: "))
            assists = int(input("Введите количество помощей: "))
            win = input("Выиграли матч?: ")
            match = Match(hero, kills,deaths,assists,win)
            traker.addMatch(match)
            traker.saveToFile()
            print("Успешно!")
            y = input("Вернуться назад? ")
            if y == "нет":
                break
        elif x == 2:
            traker.showMatches()
            y = input("Вернуться назад? ")
            if y == "нет":
                break
        elif x == 3:
            print(f"Всего матчей: {traker.totalMatches()}")
            print(f"Побед: {traker.totalWins()}")
            print(f"Винрейт - {traker.winrate()}")
        elif x == 4:
            if traker.bestHero() != None:
                print(f"Лучший герой: {traker.bestHero()}")
            else:
                print("Нет матчей")
        elif x == 5:
            break
    except ValueError:
        print("Нужно ввести число!")