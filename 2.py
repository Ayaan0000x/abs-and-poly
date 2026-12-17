from abc import ABC, abstractmethod

class animal(ABC,):
    @abstractmethod

    def movement(self):
        pass


class dog(animal):
    def movement(self):
        print("I can bark")

class lion(animal):
    def movement(self):
        print("I can roar")


class snake(animal):
    def movement(self):
        print("I can bite")


object=dog()
object1=lion()
object2=snake()

object.movement()
object1.movement()
object2.movement()




       




