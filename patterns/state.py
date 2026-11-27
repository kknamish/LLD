"""
    States: Idle, MoneyInserted, ProductSelected, Dispensed
"""

from abc import ABC, abstractmethod

class VendingMachineState(ABC):

    @abstractmethod
    def insert_money(self, machine):
        pass
    
    @abstractmethod
    def select_product(self, machine):
        pass
    
    @abstractmethod
    def dispense(self, machine):
        pass

    @abstractmethod
    def reset(self, machine):
        pass
    
class IdleState(VendingMachineState):

    def insert_money(self, machine):
        print('Inserting Money...')
        machine.state = MoneyInsertedState()

    def select_product(self, machine):
        raise ValueError('Product can\'t be selected before inserting money.')

    def dispense(self, machine):
        raise ValueError('Product can\'t be dispensed before inserting money')

    def reset(self, machine):
        raise ValueError('Already in Idle state')

class MoneyInsertedState(VendingMachineState):

    def insert_money(self, machine):
        raise ValueError('Money already inserted')

    def select_product(self, machine):
        print('Selecting product...')
        machine.state = ProductSelectedState()

    def dispense(self, machine):
        raise ValueError('Product can\'t be dispensed before selecting product')

    def reset(self, machine):
        print('Refunding...')
        machine.state = IdleState()


class ProductSelectedState(VendingMachineState):

    def insert_money(self, machine):
        raise ValueError('Money already inserted')

    def select_product(self, machine):
        raise ValueError('Product already selected.')

    def dispense(self, machine):
        print('Dispensing product')
        machine.state = DispensedState()

    def reset(self, machine):
        print('Resetting Machine')
        machine.state = IdleState()


class DispensedState(VendingMachineState):

    def insert_money(self, machine):
        raise ValueError('Money already inserted')

    def select_product(self, machine):
        raise ValueError('Product already selected.')

    def dispense(self, machine):
        raise ValueError('Product already dispensed.')

    def reset(self, machine):
        print('Resetting Machine')
        machine.state = IdleState()

class VendingMachine:

    def __init__(self):
        self.state = IdleState()

    def insert_money(self):
        self.state.insert_money(self)

    def select_product(self):
        self.state.select_product(self)

    def dispense(self):
        self.state.dispense(self)

    def reset(self):
        self.state.reset(self)

vm = VendingMachine()
vm.insert_money()
vm.select_product()
vm.dispense()
vm.reset()