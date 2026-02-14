class dogs:
    animal ="dogs"
    def __init__(self,breed,colour):
        self.breed = breed
        self.colour = colour
german_shepherd = dogs("german shepherd","black & Tan")
samoyed = dogs("samoyed","White")

print("the animals:",samoyed.animal,"\n")
print("german shepherds: ","\n","breed:",german_shepherd.breed,"\n","colour:",german_shepherd.colour,"\n")
print("samoyed: ","\n","breed:",samoyed.breed,"\n","colour:",samoyed.colour,"\n")