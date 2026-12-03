from collections import Counter

with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

color = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

#part 1
def total_steps():
    current_pos = 0
    total_distance = 0

    for ch in text:
        target_pos = color[ch]
        step = (target_pos - current_pos) % 6
        if step == 0:
            step += 6
        total_distance += step
        current_pos = target_pos
        
    print("Total distance:", total_distance)


#part 2
def max_distance():
    remaining = Counter(text)
    current_pos = 0
    total_distance = 0

    for _ in range(len(text)):
        best_step = -1
        best_pos = None

        for letter, pos in color.items():
            if remaining[letter] > 0:
                step = (pos - current_pos) % 6
                if step == 0:
                    step += 6
                if step > best_step:
                    best_step = step
                    best_pos = pos

        total_distance += best_step
        remaining[next(letter for letter, pos in color.items() if pos == best_pos)] -= 1
        current_pos = best_pos

    print("Maximum distance:", total_distance)

total_steps()
max_distance()
