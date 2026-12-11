def fight(boss_hp, damage, armor):
    counter = 0
    while boss_hp != 0:
        counter += 1
        if armor >= damage:
            return counter
        boss_hp -= damage - armor
        if boss_hp < 0:
            return counter
    return counter

print(fight(55, 20, 5))   
print(fight(40, 20, 0)) 
print(fight(40, 20, 20)) 
print(fight(0, 20, 20)) 