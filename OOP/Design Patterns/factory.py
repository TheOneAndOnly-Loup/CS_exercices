# The factory pattern is a creational design pattern that provides an interface for creating objects without specifying their exact implementations within the classes. 
class NotificationFactory:
    @staticmethod
    def create_notification(notification_type):
        if notification_type == "SMS":
            return SMS()
        elif notification_type == "Email":
            return Email()
        else:
            raise ValueError("Invalid notification type")

class SMS:
    def send(self):
        print("Sending SMS")

class Email:
    def send(self):
        print("Sending Email")

notifier = NotificationFactory.create_notification("SMS")
notifier.send()
NotificationFactory.create_notification("Email").send()
