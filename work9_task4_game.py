class Charatcher:
    def __init__(self, name, hp, damage, armor):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.armor = armor

    def take_damage(self, damage):
        self.hp = hit(self.hp, damage)

    def heal(self, potion):
        self.hp = heal(self.hp, potion)

def hit(hp, damage, armor):
    if armor >= damage:
        return hp
    if hp - (damage - armor) <= 0:
        return 0
    else:
        return hp - (damage - armor)

def heal(hp, potion, max_hp):
    if potion <= 0:
        return hp
    if hp + potion > max_hp:
        return max_hp
    if hp <= 0:
        return 0
    return hp + potion


player = Charatcher("Герой", 100, 25, 5)
boss = Charatcher("Босс", 80, 20, 10)

print(player.name, player.hp)
print(boss.name, boss.hp)

potions = 2

player_hp = player.hp
boss_hp = boss.hp
while player_hp > 0 and boss_hp > 0:
    action = input("1 - ударить, 2 - аптечку")

    if action == "1":
        boss_hp = hit(boss_hp, player.damage, boss.armor)
    elif action == "2" and potions > 0:
        player_hp = heal(player_hp, 30, player.hp)
        potions -= 1
    else:
        print("Действие недоступно")
        continue

    if boss_hp == 0:
        break

    player_hp = hit(player_hp, boss.damage, player.armor)
    print("Игрок:", player_hp, "Босс:", boss_hp, "Аптечки:", potions)


if boss_hp == 0:
    print("Победа!")
else:
    print("Поражение!")
