import random

class PasswordGenerator:
    def __init__(self, length=8):
        self.length = length
        self.lower = "abcdefghijklmnopqrstuvwxyz"
        self.upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.numbers = "0123456789"

    def generate(self):
        
        password = random.choice(self.lower) + random.choice(self.upper) + random.choice(self.numbers)
        
        
        all_chars = self.lower + self.upper + self.numbers
        for i in range(self.length - 3):
            password += random.choice(all_chars)
        
        password = ''.join(random.sample(password, len(password)))
        return password


generator = PasswordGenerator(8)
print("Random Password:", generator.generate())