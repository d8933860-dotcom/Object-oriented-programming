class Fruit:
    taste = "sweet"
    def __init__(self, name,color):
        self.name = name 
        self.color = color

apple = Fruit("Apple","Green")
banana = Fruit("Banana","Yellow")
print(apple.taste)
print("My", apple.color, apple.name, "was", Fruit.taste)
print("My", banana.color, banana.name, "was", Fruit.taste)