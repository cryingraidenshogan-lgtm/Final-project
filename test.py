import random
import time

# ================== ASCII PICTURE ==================
ABANDONED_PICTURE = r"""
⠀⠀⣶⣶⣶⣶⣶⣶⣶⣶⣶⣾⣻⣿⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣶⣾⠉⠳⠂⢲
⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠁
⠀⠀⣿⣿⣿⣿⣿⣿⡿⣿⡽⣿⣿⣿⣿⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀
⠀⢰⣿⣿⣿⡿⢷⣤⣙⣿⣿⣿⣹⣿⣿⣿⣿⢿⣿⣯⣿⣿⣿⣿⣿⢤⡎⠀⠀
⣴⣿⣟⠛⠋⣢⡤⣽⣿⣿⠯⠛⠟⠛⠏⠛⠣⡿⣿⡿⣿⣿⣿⣿⣿⢺⠇⠀⠀
⣿⣿⣿⡩⠽⣻⢿⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢿⣿⣾⣿⣿⣿⠸⠀⠀⠀
⣿⣿⣿⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠉⠙⣿⣿⣿⣿⡆⣆⠀⠀
⣿⣿⠛⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠂⢕⣂⣤⢤⣄⠀⠈⣟⣿⣿⣿⣿⡄⠀
⢻⣿⡙⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠉⠁⠈⠛⢧⡠⢜⣿⣿⣿⣿⣧⠀
⢸⣿⢡⣀⡀⠀⠀⠀⠀⢀⠀⢀⣴⣿⠟⣁⠄⠂⣁⣄⠀⠀⢣⢈⢿⣿⣿⣿⡉⠀
⠀⢹⡟⠉⠛⠻⠿⣶⣄⡀⠉⢰⠞⢁⣨⠖⢿⠿⠉⠉⠁⠀⠀⣇⠘⣿⠝⣻⣇⠀
⠀⠀⣧⠀⣀⣤⣴⣴⣢⢼⠀⠀⠓⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⡏⢆⠃⣿⡀
⠀⠀⣿⠐⢏⠨⠋⠁⠀⡞⡆⠀⠱⡈⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⢾⡇⠤⢠⣿⠁
⣠⣀⣿⠀⠀⠀⠀⠀⠀⢰⡇⠀⠀⠱⣀⠀⠀⠀⠀⠀⠀⠀⢁⡖⠀⣿⣶⣿⠋⠀
⣿⣿⣿⣇⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⢳⠀⠀⠀⠀⠀⢠⡟⠀⠀⣿⣿⣿⣶⡇
⣿⣿⣿⣿⣆⠀⠀⠀⠀⠰⣳⣴⠖⢉⠭⠊⠀⠀⠀⠀⠀⠈⠀⠀⠀⣿⣿⣿⣿⡇
⣿⣿⣿⣿⣿⣷⣦⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠄⠀⠀⠀⠀⢰⣻⡿⣿⣿⣷
⣿⣿⣿⣿⣿⣿⣿⣯⡢⡀⠀⢤⡐⢉⡉⢭⡤⠘⡁⡕⠀⠀⠀⢀⡞⡂⣷⡘⢿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⢯⠩⠑⠀⠁⠀⣀⠄⠄⠁⠀⠀⢀⣞⠚⠀⢸⣹⡘⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡗⠒⠒⠚⠉⠁⠀⠀⠀⠀⣠⢿⠁⠀⠀⠀⡏⡇⢩
⣿⣿⣿⣿⣿⣿⣿⣿⡿⡵⢁⢾⣄⠀⠀⠀⠀⠀⠀⠀⣰⠏⠄⠀⠀⠀⠀⠃⢠⠀
⣿⣿⣿⣿⣿⣿⢟⠟⡌⠘⢅⣾⢻⠢⢄⣀⣀⣀⡤⠞⠁⠀⠀⠀⠀⠀⠀⡄⠘⠀
"""

# ================== INTRO ==================
print("PRESENTING")
time.sleep(1)
print("NIGHT GUARD AT ALOS STREET")
time.sleep(1)

if input("Start? (Y/N): ").lower() not in ("y", "yes"):
    exit()

print("\n📓 Press N anytime to open your NOTEBOOK.")
print("Lose if 3 impostors get inside.")
time.sleep(2)

# ================== MAP ==================
width, height = 10, 10

def random_spawn():
    return random.randint(0, width - 1), random.randint(0, height - 1)

player_x, player_y = random_spawn()
building_x, building_y = random_spawn()

house_x = 0
house_y = height // 2

# ================== PEOPLE DATABASE ==================
people_data = {
    "Vicky": {"birthplace": "France", "age": 28, "id": "V-1934", "look": "Short brown hair, glasses"},
    "Loid": {"birthplace": "Germany", "age": 35, "id": "L-4821", "look": "Tall, formal posture"},
    "Ron": {"birthplace": "Canada", "age": 22, "id": "R-7720", "look": "Messy hair"},
    "Anna": {"birthplace": "Italy", "age": 30, "id": "A-6001", "look": "Quiet tone"},
    "Mark": {"birthplace": "USA", "age": 41, "id": "M-3309", "look": "Beard"},
    "Luna": {"birthplace": "Spain", "age": 26, "id": "L-9182", "look": "Tired eyes"},
    "Eli": {"birthplace": "Ireland", "age": 34, "id": "E-2055", "look": "Freckles"}
}

people = list(people_data.keys())
impostors = random.sample(people, random.randint(1, 3))

TOTAL_NIGHTS = 6
current_night = 1
impostors_inside = 0

# ================== FUNCTIONS ==================
def draw_map():
    print("\n" * 2)
    for y in range(height):
        for x in range(width):
            if (x, y) == (player_x, player_y):
                print("@", end=" ")
            elif (x, y) == (building_x, building_y):
                print("E", end=" ")
            elif current_night == 3 and (x, y) == (house_x, house_y):
                print("H", end=" ")
            else:
                print(".", end=" ")
        print()
    print("\nW/A/S/D move | E interact | N notebook | Q quit")

def open_notebook():
    print("\n📓 NOTEBOOK")
    for n, d in people_data.items():
        print(f"{n}: {d}")
    input("Press ENTER to close")

def generate_statement(name):
    data = people_data[name].copy()
    if name in impostors:
        key = random.choice(list(data.keys()))
        if key == "age":
            data[key] += random.choice([-1, 1])
        elif key == "birthplace":
            data[key] = random.choice([v["birthplace"] for v in people_data.values()])
        elif key == "id":
            data[key] = data[key][0] + "-" + str(random.randint(1000, 9999))
    return data

def talk_to_person():
    global impostors_inside
    person = random.choice(people)
    s = generate_statement(person)
    print(f"\n{person} says:")
    for k, v in s.items():
        print(f"  {k.capitalize()}: {v}")
    if input("Let them in? (y/n): ").lower() == "y":
        if person in impostors:
            impostors_inside += 1
            print("⚠️ That felt wrong...")
        else:
            print("✅ Allowed in.")

def abandoned_house_event():
    print("\nSeems like an abandoned store.")
    print("Maybe a good-looking shop keeper used to work here...")
    if input("Interact with the picture? (Y/N): ").lower() == "y":
        print(ABANDONED_PICTURE)
        input("Press ENTER to leave...")
    else:
        print("Not interesting. Guess I'll go to work.")
        time.sleep(1)

# ================== MAIN LOOP ==================
while current_night <= TOTAL_NIGHTS:
    print(f"\n🌙 NIGHT {current_night}")
    while True:
        draw_map()
        move = input("Action: ").lower()

        if move == "w" and player_y > 0: player_y -= 1
        elif move == "s" and player_y < height - 1: player_y += 1
        elif move == "a" and player_x > 0: player_x -= 1
        elif move == "d" and player_x < width - 1: player_x += 1
        elif move == "n": open_notebook()
        elif move == "e":
            if (player_x, player_y) == (building_x, building_y):
                talk_to_person()
                break
            elif current_night == 3 and (player_x, player_y) == (house_x, house_y):
                abandoned_house_event()
            else:
                print("Nothing here.")
        elif move == "q":
            exit()

    player_x, player_y = random_spawn()
    if impostors_inside >= 3:
        break
    current_night += 1

# ================== END ==================
print("\nSHIFT OVER")
print("Impostors inside:", impostors_inside)
print("YOU WIN!" if impostors_inside < 3 else "YOU LOST!")
