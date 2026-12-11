def hit(hp, damage, armor):
    if armor >= damage:
        return hp
    if hp - (damage - armor) <= 0:
        return 0
    else:
        return hp - (damage - armor)
    
print(hit(100, 30, 10))
print(hit(100, 10, 30))
print(hit(15, 40, 5))