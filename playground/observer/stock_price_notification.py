"""
Problem statement
Design a Stock Price Monitoring System where multiple users subscribe to stock price updates.

When a stock's price changes, all its subscribers should automatically receive a notification.
"""

from abc import ABC, abstractmethod
from decimal import Decimal

# Observer Interface
class Observer(ABC):

    @abstractmethod
    def update(self, message: str):
        ...

# Concrete Observer implementations
class EmailAlert(Observer):

    def update(self, message):
        print(f'Email alert sent: {message}') 

class MobileAlert(Observer):

    def update(self, message):
        print(f'Mobile alert sent: {message}') 

class DashboardDisplay(Observer):

    def update(self, message):
        print(f'Dashboard display updated: {message}')


# Subject
class Stock:
    def __init__(self, symbol: str, price: Decimal):
        self._observers = []
        self.symbol = symbol
        self.price = price

    def subscribe(self, observer: Observer):
        if observer in self._observers:
            raise ValueError(f'Observer is already subscribed.')

        self._observers.append(observer)

    def unsubscribe(self, observer: Observer):
        if observer not in self._observers:
            raise ValueError(f'Observer is not subscribed.')

        self._observers.remove(observer)

    def notify(self):
        message = f'Price of {self.symbol} has reached {self.price}'

        for observer in self._observers.copy():
            observer.update(message)

    def update_price(self, price: Decimal):
        if price < 0:
            raise ValueError('Invalid price')

        if price == self.price:
            return
        
        self.price = price
        self.notify()

stock = Stock("AAPL", 100)

email = EmailAlert()
mobile = MobileAlert()
dashboard = DashboardDisplay()

stock.subscribe(email)
stock.subscribe(mobile)
stock.subscribe(dashboard)

stock.update_price(Decimal('150'))

stock.unsubscribe(mobile)

stock.update_price(Decimal('170'))