def heal(hp, potion, max_hp):
    if potion <= 0:
        return hp
    if hp + potion > max_hp:
        return max_hp
    if hp <= 0:
        return 0
    return hp + potion

print(heal(40, 30, 100))
print(heal(90, 30, 100))
print(heal(140, 30, 200))
print(heal(0, 30, 100))