# Base class: Superhero
class Superhero:
    def __init__(self, name, power, health=100):
        self.name = name
        self.power = power
        self.__health = health   # Encapsulation (private attribute)

    def introduce(self):
        return f"🦸 I am {self.name}, my power is {self.power}!"

    def attack(self, enemy):
        if self.__health > 0:
            return f"{self.name} attacks {enemy} with {self.power}!"
        else:
            return f"{self.name} is too weak to fight."

    def take_damage(self, amount):
        self.__health = max(0, self.__health - amount)
        return f"{self.name} took {amount} damage! Health now: {self.__health}%"

    def heal(self, amount):
        self.__health = min(100, self.__health + amount)
        return f"{self.name} heals by {amount}! Health now: {self.__health}%"

    def get_health(self):
        return f"❤️ {self.name}'s health: {self.__health}%"


# Subclass: FlyingHero
class FlyingHero(Superhero):
    def __init__(self, name, power, health=100, flight_speed=200):
        super().__init__(name, power, health)
        self.flight_speed = flight_speed

    # Polymorphism: override attack
    def attack(self, enemy):
        return f"🕊️ {self.name} dives from the sky at {enemy} with {self.power}!"


# Subclass: Speedster
class Speedster(Superhero):
    def __init__(self, name, power, health=100, speed=300):
        super().__init__(name, power, health)
        self.speed = speed

    # Polymorphism: override attack
    def attack(self, enemy):
        return f"⚡ {self.name} strikes {enemy} with super speed using {self.power}!"

    def run_fast(self):
        return f"🏃 {self.name} runs at {self.speed} km/h!"


# ---- Example Usage ----
hero1 = Superhero("Generic Hero", "Bravery")
flyer = FlyingHero("Skyhawk", "Wind Slash")
speedy = Speedster("Flashfire", "Lightning Punch")

print(hero1.introduce())
print(hero1.attack("Villain"))
print(hero1.take_damage(30))
print(hero1.get_health())

print(flyer.introduce())
print(flyer.attack("Evil Robot"))  # Polymorphic attack
print(flyer.heal(20))

print(speedy.introduce())
print(speedy.attack("Dark Shadow"))  # Polymorphic attack
print(speedy.run_fast())
