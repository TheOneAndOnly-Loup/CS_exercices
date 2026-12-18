from abc import ABC, abstractmethod

class Channel:
    def __init__(self):
        self.__subscribers = []

    def subscribe(self, subscriber):
        self.__subscribers.append(subscriber)

    def unsubscribe(self, subscriber):
        self.__subscribers.remove(subscriber)

    def notify(self, message):
        for x in self.__subscribers:
            x.update(message)

class Subscriber:
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"New video called {message}!")

subscriber1 = Subscriber("Bob")
subscriber2 = Subscriber("Alice")

channel1 = Channel()

channel1.subscribe(subscriber1)
channel1.subscribe(subscriber2)

channel1.notify("Jimmy eating pringles")