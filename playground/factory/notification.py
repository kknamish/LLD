"""
Problem statement
Design a Notification System that supports three notification channels:
1. Email
2. SMS
3. Push Notification
The application should create the appropriate notification object based on the notification type requested by the client.
"""

from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self, message):
        ...

    @staticmethod
    def is_valid_message(message):
        return len(message) > 0

class EmailNotification(Notification):

    def send(self, message):
        return f'Sending message: {message} via Email'

class SMSNotification(Notification):

    def send(self, message):
        return f'Sending message: {message} via SMS'

class PushNotification(Notification):

    def send(self, message):
        return f'Sending message: {message} via Push'

class NotificationFactory:
    def __init__(self):
        self._registry: dict[str, type[Notification]] = {}

    def register(self, notification_type: str, notification_cls: type[Notification]):
        if notification_type in self._registry:
            raise ValueError(f'Notification type: {notification_type} already exists.')

        if not issubclass(notification_cls, Notification):
            raise ValueError(f'Notification class is not of required type.')
        
        self._registry[notification_type] = notification_cls

    def create_notification(self, notification_type: str) -> Notification:
        strategy_cls = self._registry.get(notification_type)

        if strategy_cls is None:
            raise ValueError(f'Unknown notification type: {notification_type}')

        return strategy_cls()

class NotificationService:
    def __init__(self, factory):
        self._factory = factory

    def send(self, notification_type: str, message: str):
        if not Notification.is_valid_message(message):
            raise ValueError(f'Invalid message')

        notification = self._factory.create_notification(notification_type)
        return notification.send(message)

factory = NotificationFactory()
factory.register('sms', SMSNotification)
factory.register('email', EmailNotification)
factory.register('push', PushNotification)

notification = NotificationService(factory)
result = notification.send('sms', "Hi Namish!")
print(result)