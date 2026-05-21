class Students:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Students("Anokhi Parihar" , 10)
s1.display()

s2 = Students("Divisha CHoudhary" , 11)
s2.display()

s3 = Students("Prathmesh Yadav" , 10)
s3.display()

