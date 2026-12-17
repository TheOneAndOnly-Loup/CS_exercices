from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, message):
        pass


class bla(Observer):
    def nope():
        print("nah")

class observer2:
    def update(self, message):
        pass

class bla2(observer2):
    def update(self, message):
        return super().update(message)

bla.nope()