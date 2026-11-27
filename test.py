from abc import ABC, abstractmethod

class Observer(ABC):
    
    @abstractmethod
    def update(self, event):
        pass
    
class MobileAppObserver(Observer):
    
    def update(self, event):
        print(f'Mobile App: {event}')
        
class WebAppObserver(Observer):
    
    def update(self, event):
        print(f'Web App: {event}')
        
class TradingBotObserver(Observer):
    
    def update(self, event):
        print(f'Trading Bot: {event}')
        
class StockSubject:
    
    def __init__(self, symbol, price):
        self._observers = []
        self.symbol = symbol
        self.price = price
        
    def subscribe(self, observer: Observer):
        if observer not in self._observers:
            self._observers.append(observer)
        
    def unsubscribe(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)
        
    def set_price(self, price):
        self.price = price
        self.notify(price)
        
    def notify(self, event):
        for observer in self._observers:
            observer.update(event)
            

mo = MobileAppObserver()
wo = WebAppObserver()
to = TradingBotObserver()
        
ss = StockSubject('USD', 0)
ss.subscribe(mo)
ss.subscribe(wo)
ss.subscribe(to)

ss.unsubscribe(mo)

ss.set_price(200)
