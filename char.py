class Char:
    def __init__(self, name, age, gender, height, weight, position):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.position = position
        
    def get_member(self, member, attribute):
        return getattr(member, attribute)
    
    def set_member(self, member, attribute):
        if (member and attribute >=0):
            self._member = member
            self._attribute = attribute 
        else:
            print("")
        