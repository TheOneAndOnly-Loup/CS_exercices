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
    @staticmethod
    def send():
        print("Sending SMS")

class Email:
    @staticmethod
    def send():
        print("Sending Email")

NotificationFactory.create_notification("SMS").send()
NotificationFactory.create_notification("Email").send()
