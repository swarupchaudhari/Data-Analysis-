import datetime

class Player:
    def __init__(self, fname, lname, birth_year):
        self.first_name = fname
        self.last_name = lname
        self.birth_year = birth_year

    def get_age(self):
        now = datetime.datetime.now()     # fixed spelling: datatime → datetime
        return now.year - self.birth_year


class TennisPlayer(Player):
    def __init__(self, fname, lname, birth_year):
        super().__init__(fname, lname, birth_year)
        self.aces = []

    def get_average_aces_per_match(self):
        if len(self.aces) == 0:
            return 0
        return sum(self.aces) / len(self.aces)


class CricketPlayer(Player):
    def __init__(self, fname, lname, birth_year, team):
        super().__init__(fname, lname, birth_year)  # fixed wrong super() call
        self.team = team                             # fixed missing argument
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def get_average_score(self):
        if len(self.scores) == 0:
            return 0
        return sum(self.scores) / len(self.scores)


# ---- Using the classes ----

virat = CricketPlayer('Virat', 'Kohli', 1988, 'India')
virat.add_score(37)
virat.add_score(100)
virat.add_score(23)

print("Age of Virat Kohli:", virat.get_age())
print("Average score of Virat Kohli:", virat.get_average_score())

roger = TennisPlayer('Roger', 'Federer', 1981)
print("Age of Roger Federer:", roger.get_age())
