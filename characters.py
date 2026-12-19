class Character:
    def __init__(self, name, age, gender, height, weight, position, biography):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.position = position
        self.biography = biography
        
    def __str__(self):
        return (
            f"Name: {self.name}\n" 
            f"Age: {self.age}\n" 
            f"Gender: {self.gender}\n"
            f"Height: {self.height} cm\n"
            f"Weight: {self.weight} kg\n" 
            f"Position: {self.position}\n"
            
            f"biography: {self.biography}\n"
        )      