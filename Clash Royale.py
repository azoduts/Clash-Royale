import random

class Card:
    def __init__(self, name, damage, hp, cost):
        self.name = name
        self.damage = damage
        self.hp = hp
        self.cost = cost

    def attack(self):
        return self.damage

    def info(self):
        print(self.name, "| Damage:", self.damage, "| HP:", self.hp, "| Cost:", self.cost)


class Player:
    def __init__(self, nickname):
        self.nickname = nickname
        self.deck = []
        self.trophies = 1000
        self.diamonds = 0

    def show_deck(self):
        print("Deck of", self.nickname, ":")
        for card in self.deck:
            card.info()
        print()

    def win(self):
        self.trophies = self.trophies + 30

    def lose(self):
        self.trophies = self.trophies - 20


class Battle:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2

    def start_battle(self):
        damage1 = 0
        damage2 = 0

        for card in self.player1.deck:
            damage1 = damage1 + card.attack()

        for card in self.player2.deck:
            damage2 = damage2 + card.attack()

        if damage1 > damage2:
            print(self.player1.nickname, "won vs", self.player2.nickname)
            self.player1.win()
            self.player2.lose()
        else:
            print(self.player2.nickname, "won vs", self.player1.nickname)
            self.player2.win()
            self.player1.lose()


class Tournament:
    def __init__(self, players):
        self.players = players

    def give_diamonds(self):
        self.players.sort(key=lambda p: p.trophies, reverse=True)

        self.players[0].diamonds = 3
        self.players[1].diamonds = 2
        self.players[2].diamonds = 1


all_cards = [
    Card("Mini P.E.K.K.A", 300, 800, 4),
    Card("Hog Rider", 220, 1400, 4),
    Card("Elite Barbarians", 250, 970, 6),
    Card("Golem", 300, 4250, 8),
    Card("Mega Knight", 330, 3300, 7),
    Card("Goblin Gang", 150, 300, 3),
    Card("Wizard", 230, 720, 5),
    Card("Arrows", 180, 0, 3),
    Card("Fireball", 325, 0, 4),
    Card("Witch", 220, 840, 5),
    Card("Dart Goblin", 170, 260, 3),
    Card("Bandit", 160, 750, 3),
    Card("Tesla", 190, 800, 4),
    Card("Rage", 100, 0, 2),
    Card("Zap", 150, 0, 2),
    Card("Princess", 140, 280, 3),
    Card("Log", 290, 0, 2),
    Card("Elixir Golem", 210, 2800, 3),
    Card("Prince", 325, 1200, 5),
    Card("Dark Prince", 260, 1000, 4),
    Card("Skeleton Army", 160, 300, 3),
    Card("Valkyrie", 230, 1650, 4),
    Card("Musketeer", 218, 720, 4),
    Card("Skeleton Barrel", 180, 300, 3)
]

players = []
players.append(Player("Andrew"))
players.append(Player("Vasyl"))
players.append(Player("Stanislav"))

for player in players:
    player.deck = random.sample(all_cards, 8)
    player.show_deck()

print("Battles:")

i = 0
while i < len(players):
    j = i + 1
    while j < len(players):
        battle = Battle(players[i], players[j])
        battle.start_battle()
        j = j + 1
    i = i + 1

print()

tournament = Tournament(players)
tournament.give_diamonds()

print("Tournament results:")
place = 1
for player in players:
    print(place, "place:", player.nickname,
          "| Trophies:", player.trophies,
          "| Diamonds:", player.diamonds)
    place = place + 1
