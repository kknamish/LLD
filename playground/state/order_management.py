from abc import ABC, abstractmethod

class OrderState(ABC):

    @abstractmethod
    def confirm(self, order):
        ...

    @abstractmethod
    def ship(self, order):
        ...

    @abstractmethod
    def deliver(self, order):
        ...

    @abstractmethod
    def cancel(self, order):
        ...

class CreatedState(OrderState):

    def confirm(self, order):
        print('Confirming order')
        order._state = ConfirmedState()

    def ship(self, order):
        print('Order not confirmed yet')

    def deliver(self, order):
        print('Order not confirmed yet')

    def cancel(self, order):
        print('Cancelling order')
        order._state = CancelledState()

class ConfirmedState(OrderState):

    def confirm(self, order):
        print('Order is already shipped')

    def ship(self, order):
        print('Shipping order')
        order._state = ShippedState()

    def deliver(self, order):
        print('Order is getting shipped, will be delivered there after')

    def cancel(self, order):
        print('Cancelling order')
        order._state = CancelledState()

class ShippedState(OrderState):

    def confirm(self, order):
        print('Order is already shipped')

    def ship(self, order):
        print('Order is already shipped')

    def deliver(self, order):
        print('Delivering order')
        order._state = DeliveredState()

    def cancel(self, order):
        print('Cancelling order')
        order._state = CancelledState()

class DeliveredState(OrderState):

    def confirm(self, order):
        print('Order is already delivered')

    def ship(self, order):
        print('Order is already delivered')

    def deliver(self, order):
        print('Order is already delivered')

    def cancel(self, order):
        print('Can not be cancelled. Order is already delivered')

class CancelledState(OrderState):

    def confirm(self, order):
        print('Order is already cancelled')

    def ship(self, order):
        print('Order is already cancelled')

    def deliver(self, order):
        print('Order is already cancelled')

    def cancel(self, order):
        print('Order is already cancelled')

class Order:
    def __init__(self):
        self._state = CreatedState()
        self._current_state = 'CREATED'

    def confirm(self):
        self._state.confirm(self)
        self._current_state = 'CONFIRMED'

    def ship(self):
        self._state.ship(self)
        self._current_state = 'SHIPPED'

    def deliver(self):
        self._state.deliver(self)
        self._current_state = 'DELIVERED'

    def cancel(self):
        self._state.cancel(self)
        self._current_state = 'CANCELLED'

    @property
    def current_state(self):
        return self._current_state

order = Order()

order.confirm()
order.ship()
order.deliver()

print(order.current_state)