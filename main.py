from itertools import permutations

ADVANTAGE = {
    "Militia": ["Spearmen", "LightCavalry"],
    "Spearmen": ["LightCavalry", "HeavyCavalry"],
    "LightCavalry": ["FootArcher", "CavalryArcher"],
    "HeavyCavalry": ["Militia", "FootArcher", "LightCavalry"],
    "CavalryArcher": ["Spearmen", "HeavyCavalry"],
    "FootArcher": ["Militia", "CavalryArcher"]
}

def parse_platoons(data):
    platoons = []
    for item in data.split(";"):
        unit, count = item.split("#")
        platoons.append((unit.strip(), int(count)))
    return platoons

def compare(p1, p2):
    class1, count1 = p1
    class2, count2 = p2
    
    if class1 in ADVANTAGE and class2 in ADVANTAGE[class1]:
        effective_count1 = count1 * 2
    else:
        effective_count1 = count1

    if class2 in ADVANTAGE and class1 in ADVANTAGE[class2]:
        effective_count2 = count2 * 2
    else:
        effective_count2 = count2

    if effective_count1 > effective_count2:
        return 1
    elif effective_count1 == effective_count2:
        return 0
    else:
        return -1

def find_winning_arrangement(my_platoons, opponent_platoons):
    for perm in permutations(my_platoons):
        wins = 0
        for p1, p2 in zip(perm, opponent_platoons):
            if compare(p1, p2) == 1:
                wins += 1
        if wins >= 3:
            return perm
    return None

# Sample input
my_input = "Spearmen#10;Militia#30;FootArcher#20;LightCavalry#1000;HeavyCavalry#120"
opponent_input = "Militia#10;Spearmen#10;FootArcher#1000;LightCavalry#120;CavalryArcher#100"

my_platoons = parse_platoons(my_input)
opponent_platoons = parse_platoons(opponent_input)

result = find_winning_arrangement(my_platoons, opponent_platoons)

if result:
    print(";".join(f"{cls}#{num}" for cls, num in result))
else:
    print("There is no chance of winning")
