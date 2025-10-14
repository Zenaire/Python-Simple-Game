import os
import json
import random
import copy

# Pastikan file karakter.json ada
if not os.path.exists('karakter.json'):
    with open('karakter.json', 'w') as f:
        json.dump([], f)

# Pastikan file musuh.json ada
if not os.path.exists('musuh.json'):
    with open('musuh.json', 'w') as f:
        json.dump([], f)

# ================= CHARACTER FUNCTIONS =================
def create_character():
    name = input("Enter character name: ")
    base_attack = 125
    base_health = 500
    crit_rate = 5
    crit_damage = 50

    character = {
        "name": name,
        "level": 1,
        "attack": base_attack,
        "health": base_health,
        "max_health": base_health,
        "crit_rate": crit_rate,
        "crit_damage": crit_damage,
        "experience": 0,
        "energy": 0,
        "energy_cost": 100,

        # Scaling system
        "normal_scaling": 1.0,   # Normal = 100% ATK
        "skill_scaling": 2.0,    # Skill = 200% ATK
        "burst_scaling": 4.0,    # Burst = 400% ATK
        "skill_heal_ratio": 0.3  # Heal = 50% ATK
    }

    with open('karakter.json', 'r') as f:
        characters = json.load(f)
    characters.append(character)
    with open('karakter.json', 'w') as f:
        json.dump(characters, f, indent=4)
    print(f"Character {name} created successfully!")

def load_characters():
    with open('karakter.json', 'r') as f:
        characters = json.load(f)
    return characters

def build_character():
    characters = load_characters()
    if not characters:
        print("No characters available. Please create a character first.")
        return

    print("Available characters:")
    for idx, char in enumerate(characters):
        print(f"{idx + 1}. {char['name']} (Level {char['level']}, EXP: {char['experience']})")

    choice = int(input("Select a character to level up (by number): ")) - 1
    if choice < 0 or choice >= len(characters):
        print("Invalid choice.")
        return

    character = characters[choice]

    # Hitung kebutuhan exp
    required_exp = character['level'] * 1000
    if character['experience'] < required_exp:
        print(f"{character['name']} needs {required_exp} EXP to level up. (Current EXP: {character['experience']})")
        return

    # Level up
    character['level'] += 1
    character['experience'] -= required_exp
    print(f"{character['name']} leveled up to Level {character['level']}!")

    print("Choose an attribute to increase:")
    print("1. Attack")
    print("2. Health")
    print("3. Crit Rate")
    print("4. Crit Damage")
    print("5. Normal Attack Scaling")
    print("6. Skill Scaling (also increases heal)")
    print("7. Burst Scaling")
    attr_choice = int(input("Enter your choice (1-7): "))

    if attr_choice == 1:
        increase = int(character['attack'] * 0.5)
        character['attack'] += increase
        print(f"Attack increased by {increase}. New attack: {character['attack']}")
    elif attr_choice == 2:
        increase = int(character['health'] * 0.5)
        character['health'] += increase
        character['max_health'] += increase
        print(f"Health increased by {increase}. New max health: {character['max_health']}")
    elif attr_choice == 3:
        increase = 5
        character['crit_rate'] += increase
        print(f"Crit Rate increased by {increase}%. New Crit Rate: {character['crit_rate']}%")
    elif attr_choice == 4:
        increase = int(character['crit_damage'] * 0.5)
        character['crit_damage'] += increase
        print(f"Crit Damage increased by {increase}%. New Crit Damage: {character['crit_damage']}%")
    elif attr_choice == 5:
        character['normal_scaling'] += 0.2
        print(f"Normal attack scaling increased! Now {character['normal_scaling']}x ATK")
    elif attr_choice == 6:
        character['skill_scaling'] += 0.1
        character['skill_heal_ratio'] += 0.05
        print(f"Skill scaling increased! Now {character['skill_scaling']}x ATK, Heal: {character['skill_heal_ratio']}x ATK")
    elif attr_choice == 7:
        increase = int(character['burst_scaling'] * 0.5)
        character['burst_scaling'] += increase
        print(f"Burst scaling increased! Now {character['burst_scaling']}x ATK")
    else:
        print("Invalid choice.")
        return

    with open('karakter.json', 'w') as f:
        json.dump(characters, f, indent=4)
    print(f"{character['name']}'s attributes updated successfully!")

# ================= ENEMY FUNCTIONS =================


def load_enemies():
    with open('musuh.json', 'r') as f:
        enemies = json.load(f)
    return enemies

# ================= BATTLE FUNCTIONS =================
def calculate_damage(character, attack_type):
    if attack_type == "normal":
        base_damage = int(character['attack'] * character['normal_scaling'])
    elif attack_type == "skill":
        base_damage = int(character['attack'] * character['skill_scaling'])
    elif attack_type == "burst":
        base_damage = int(character['attack'] * character['burst_scaling'])
    else:
        base_damage = character['attack']

    crit_chance = random.randint(1, 100)
    if crit_chance <= character['crit_rate']:
        crit_multiplier = 1 + (character['crit_damage'] / 100)
        total_damage = int(base_damage * crit_multiplier)
        print(f"Critical Hit! {character['name']} deals {total_damage} damage with {attack_type}.")
    else:
        total_damage = base_damage
        print(f"{character['name']} deals {total_damage} damage with {attack_type}.")
    return total_damage

def battle():
    characters = load_characters()
    enemies = load_enemies()
    if not characters:
        print("No characters available. Please create a character first.")
        return
    if not enemies:
        print("No enemies available. Please add enemies manually to 'musuh.json'.")
        return

    # Pilih karakter
    print("Available characters:")
    for idx, char in enumerate(characters):
        print(f"{idx + 1}. {char['name']} (Level {char['level']}, HP: {char['health']}/{char['max_health']})")

    choice = int(input("Select a character to battle (by number): ")) - 1
    if choice < 0 or choice >= len(characters):
        print("Invalid choice.")
        return

    character = copy.deepcopy(characters[choice])

    # Pilih musuh
    print("\nAvailable enemies:")
    for idx, enemy in enumerate(enemies):
        print(f"{idx + 1}. {enemy['name']} (Level {enemy['level']}, HP: {enemy['health']}/{enemy['max_health']})")

    enemy_choice = int(input("Select an enemy to battle (by number): ")) - 1
    if enemy_choice < 0 or enemy_choice >= len(enemies):
        print("Invalid choice.")
        return

    enemy = copy.deepcopy(enemies[enemy_choice])
    print(f"\nA wild {enemy['name']} appears!")

    # Battle loop
    while character['health'] > 0 and enemy['health'] > 0:
        print(f"\n{character['name']} HP: {character['health']}/{character['max_health']} | Energy: {character['energy']} || {enemy['name']} HP: {enemy['health']}/{enemy['max_health']}")
        print("Choose your action:")
        print("1. Normal Attack (+20 Energy)")
        print("2. Skill Attack (+10 Energy & Heal based on ATK)")
        print(f"3. Burst Attack (Cost {character['energy_cost']} Energy)")
        action = int(input("Enter your choice (1-3): "))
        print('\n')

        if action == 1:
            damage = calculate_damage(character, 'normal')
            character['energy'] += 20
            enemy['health'] -= damage
        elif action == 2:
            damage = calculate_damage(character, 'skill')
            character['energy'] += 10
            enemy['health'] -= damage
            # Heal berdasarkan scaling
            heal_amount = int(character['max_health'] * character['skill_heal_ratio'])
            character['health'] = min(character['health'] + heal_amount, character['max_health'])
            print(f"{character['name']} healed {heal_amount} HP! Current HP: {character['health']}/{character['max_health']}")
        elif action == 3:
            if character['energy'] >= character['energy_cost']:
                damage = calculate_damage(character, 'burst')
                heal_amount = int(character['max_health'] * 0.8)  # heal 70% max HP
                character['health'] = min(character['health'] + heal_amount, character['max_health'])
                print(f"{character['name']} healed {heal_amount} HP with Burst!")
                enemy['health'] -= damage
                character['energy'] -= character['energy_cost']
            else:
                print("Not enough energy for Burst Attack!")
                continue
        else:
            print("Invalid action.")
            continue

        if enemy['health'] <= 0:
            print("\n====================")
            print(f"{enemy['name']} defeated!")
            exp_gain = enemy['level'] * 250
            characters[choice]['experience'] += exp_gain
            with open('karakter.json', 'w') as f:
                json.dump(characters, f, indent=4)
            print('\n')
            print(f"{characters[choice]['name']} gains {exp_gain} experience points.")
            break

        # Enemy's turn
        damage = calculate_damage(enemy, 'attack')
        character['health'] -= damage
        if character['health'] <= 0:
            print(f"{character['name']} has been defeated!")
            break

# ================= MAIN MENU =================
while True:
    print("\n=== Main Menu ===")
    print("1. Create Character")
    print("2. Build Character (Level Up)")
    print("3. Battle")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        create_character()
    elif choice == "2":
        build_character()
    elif choice == "3":
        battle()
    elif choice == "4":
        print("Exiting game... Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1-4.")
