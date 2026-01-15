# Main parent class
class Athlete:
    def __init__(self, name):
        if not name:
            raise ValueError("Name cannot be empty")
        self.name = name

# Inherit parent class attribute & methods
class Taekwondo(Athlete):
    def __init__(self, name, belt_rank):
        # Initialize with parent's name rule
        super().__init__(name)
        self._belt_rank = belt_rank
    # Local method
    def kick(self):
        print(f"{self.name} performing 180 sidekick kick!")

# Inherit parent class attribute & methods
class Football(Athlete):
    def __init__(self, name, position):
        # Initialize with parent's name rule
        super().__init__(name)
        self._position = position
    # Local method
    def shoot(self):
        print(f"{self.name} curving the ball to the top corner!")

def main():
    poomsaePlayer = Taekwondo("Jooyoung", "Black Belt")
    poomsaePlayer.kick()
    footballer = Football("Beckham", "Striker")
    footballer.shoot()

if __name__ == "__main__":
    main()