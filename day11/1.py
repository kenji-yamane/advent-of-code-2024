def change(stone):
    stone_str = str(stone)
    if stone == 0:
        return [1]
    elif len(stone_str)%2 == 0:
        return [int(stone_str[:len(stone_str)//2]), int(stone_str[len(stone_str)//2:])]
    else:
        return [stone*2024]

def blink(stones):
    after_blink = []
    for stone in stones:
        changed = change(stone)
        for el in changed:
            after_blink.append(el)
    return after_blink

stones = input().strip().split(' ')
stones = [int(el) for el in stones]
for _ in range(25):
    stones = blink(stones)
print(len(stones))

