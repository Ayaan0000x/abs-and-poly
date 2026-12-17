from abc import ABC, abstractmethod


class vehcile(ABC):
    @abstractmethod

    def speed(self,a):
        print("my speed is :")

    def colour(self,a):
        print("my colour is")


class car(vehcile):

    def speed(self,a):
        print(f"i am in abs func.")
    def colour(self,a):
        print(f"and my colour is{a}")



object=car()

object.speed(45)
object.colour("red")



    