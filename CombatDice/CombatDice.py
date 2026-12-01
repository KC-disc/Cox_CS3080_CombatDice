#Kieran Cox
#CS 3080
#Tuesday Thursday 0305PM-0420PM
#Semester code project: Dice Simulator

import random

class Dice:
    def __init__(self, sides):
        self.sides = sides
    def roll(self):
        return random.randint(1, self.sides)
    def roll_multiple(self, number):
        results = []
        for i in range(number):
            results.append(self.roll())
        return results

class CombatDice(Dice):
    def __init__(self):
        super().__init__(10000)
    def roll_percent(self):
        return (self.roll() - 1) / 100

class CombatSimulator:
    def __init__(self, level, min_damage, max_damage, speed, attack_power, miss, hit, crit, armor):

        self.level = level
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.speed = speed
        self.attack_power = attack_power
        self.miss = miss
        self.hit = hit
        self.crit = crit
        self.armor = armor

        self.dice = CombatDice()

    def attack_table(self):
        miss = max(0, self.miss - self.hit)
        crit = min(self.crit, 100 - miss)
        normal = 100 - miss - crit

        return miss, crit, normal

    def armor_reduction(self):
        reduction = self.armor / (self.armor + 400 + 85 * self.level)

        return min(reduction, 0.75)

    def attack(self):
        miss, crit, normal = self.attack_table()
        roll = self.dice.roll_percent()

        print("\n   --- Simulation Result ---\n")
        print(f"Combat roll:            {roll:.2f}")

        if roll < miss:
            print("Outcome: MISS")
            print("Final Damage: 0")
            print("\n  --- Simulation Summary ---")
            print(f"You rolled a {roll:.2f} out of 100,")
            print(f"This landed in the miss range of 0-{miss:.2f}.")
            print("This simulation would result in no damage being dealt")

            return

        elif roll < miss + crit:
            outcome = "CRITICAL STRIKE"
            multiplier = 2
            lower = miss
            upper = miss + crit

        else:
            outcome = "Normal Hit"
            multiplier = 1
            lower = miss + crit
            upper = 100

        damage_range = self.max_damage - self.min_damage + 1
        damage_dice = Dice(damage_range)
        damage_roll = damage_dice.roll()

        weapon_damage = self.min_damage + damage_roll -1
        ap_damage = (self.attack_power / 14) * self.speed
        base_damage = weapon_damage + ap_damage
        raw_damage = base_damage * multiplier

        reduction = self.armor_reduction()

        final_damage = raw_damage * (1 - reduction)

        print(f"Outcome:                {outcome}")
        print(f"Weapon damage:          {weapon_damage:.2f}")
        print(f"AP contributor:         {ap_damage:.2f}")
        print(f"Base damage:            {base_damage:.2f}")
        print(f"Critical multiplier:    x{multiplier}")
        print(f"Raw damage:             {raw_damage:.2f}")
        print(f"Armor reduction:        {reduction:.2%}")
        print(f"Final damage:           {final_damage:.0f}\n")

        # add plain english summary?

def standard_mode():
    print("\n\n=====================================")
    print("         Standard Dice Mode    ")
    print("=====================================")

    sides = int(input("\nEnter the number of sides on the dice: "))
    number = int(input("Enter the number of times it will be rolled: "))

    if sides < 1 or number < 1:
        print("Entries must be positive.")
        return
    dice = Dice(sides)
    results = dice.roll_multiple(number)

    print(f"\nRolls: {results}")
    print(f"Sum of rolls: {sum(results)}")

def combat_mode():
    print("\n\n=====================================")
    print("     Role Playing Game Dice Mode    ")
    print("=====================================")
    print("\nEnter the following attributes from your character sheet")
    print("to simulate a combat roll and view results:")
    level = int(input("\nCharacter level: "))
    min_damage = int(input("Minimum weapon damage: "))
    max_damage = int(input("Maximum weapon damage: "))
    speed = float(input("Weapon speed: "))
    attack_power = int(input("Attack power: "))
    miss = float(input("Base miss chance (%): "))
    hit = float(input("Bonus hit chance (%): "))
    crit = float(input("Critical strike chance (%): "))
    armor = int(input("Target armor: "))

    #validate attributes

    if (level < 1 or min_damage < 0 
        or max_damage < min_damage
        or attack_power < 0 
        or not 0 <= miss <= 100
        or not 0 <= hit <= 100
        or not 0 <= crit <= 100
        or armor < 0):
            print("Invalid attributes.")
            return

    combat = CombatSimulator(level, min_damage, max_damage, speed, attack_power, miss, hit, crit, armor)

    miss, crit, normal = combat.attack_table()

    print("\n   --- Attack Table ---\n")
    print(f"Miss:                   {miss:.2f}%")
    print(f"Critical Strike:        {crit:.2f}%")
    print(f"Normal Hit:             {normal:.2f}%\n")

    while True:
        combat.attack()

        again = input("\nAttack again? (y/n): ")
        if again.lower() != "y":
            break

def main():
    while True:
        print("\n=====================================")
        print("      BOARD GAME DICE SIMULATOR    ")
        print("              MAIN MENU    ")
        print("=====================================")
        print("\n1. Launch standard dice simulator")
        print("2. Launch RPG dice simulator")
        print("3. Exit")

        choice = input("\nSelect mode: ")

        try:
            if choice == "1":
                standard_mode()
            elif choice == "2":
                combat_mode()
            elif choice == "3":
                break
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    main()