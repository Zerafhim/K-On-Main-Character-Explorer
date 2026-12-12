class List:
    def __init__(self, name, age, gender, height, weight, position):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.position = position
        
    def __str__(self):
        return (f" | Name: {self.name} | Age: {self.age} | Gender: {self.gender} | "
                f"Height: {self.height} | Weight: {self.weight} | Position: {self.position} | ")
    
        