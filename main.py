from abc import ABC, abstractmethod

class Absclass(ABC):

    def print(self,x):
        print("Passed value: ", x)


    @abstractmethod
    def room(self):
        print("We are inside Absclass room")

class exam_hall(Absclass):

    def room(self):
        print("We are inside exam_hall room")

exam_obj = exam_hall()
exam_obj.room()
exam_obj.print(100)