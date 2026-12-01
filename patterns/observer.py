from abc import ABC, abstractmethod

# Observer Interface
class Observer(ABC):

    @abstractmethod
    def update(self, message):
        ...

# Concreate observers
class EmailObserver(Observer):

    def update(self, message):
        print(f'Email: {message}')

class SMSObserver(Observer):

    def update(self, message):
        print(f'SMS: {message}')

# Subject
class YoutubeChannel:
    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def unsubscribe(self, observer):
        self._observers.remove(observer)

    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

    def upload_video(self, title):
        print(f'New view uploaded: {title}')
        self.notify(title)


channel = YoutubeChannel()

email = EmailObserver()
sms = SMSObserver()

channel.subscribe(email)
channel.subscribe(sms)

channel.upload_video('A day in my life!')

channel.unsubscribe(sms)

channel.upload_video('How I found a free cat?')