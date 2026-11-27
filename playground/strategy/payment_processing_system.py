from abc import ABC, abstractmethod
from enum import Enum
from dataclasses import dataclass
from uuid import uuid4

"""
Payment(Abstract): pay() -> CreditCard, UPI, NetBanking
Checkout -> should have register a payment method
I'll use strategy pattern to switch between payment types in run time
"""

class PaymentType(Enum):
    CREDIT_CARD = 'credit_card'
    UPI = 'upi'
    NET_BANKING = 'net_banking'

@dataclass
class PaymentResult:
    success: bool
    txn_id: str
    message: str

class Payment(ABC):

    @staticmethod
    def validate_amount(amount):
        if amount <= 0:
            raise ValueError('Invalid Amount')

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):

    def pay(self, amount):
        self.validate_amount(amount)
        
        return PaymentResult(
            success=True,
            txn_id=uuid4(),
            message= f'Processed Credit Card Payment of {amount}'
        )

class UPI(Payment):

    def pay(self, amount):
        self.validate_amount(amount)

        if amount > 100000:
            raise ValueError('Exceeds daily limit of 1 lakh')

        return PaymentResult(
            success=True,
            txn_id=uuid4(),
            message= f'Processed UPI Payment of {amount}'
        )

class NetBanking(Payment):

    def pay(self, amount):
        self.validate_amount(amount)

        return PaymentResult(
            success=True,
            txn_id=uuid4(),
            message= f'Processed Net Banking Payment of {amount}'
        )

class Checkout:

    def __init__(self):
        self._payment_methods = {}

    def register_payment(self, key: PaymentType, payment: Payment):
        if key in self._payment_methods:
            raise ValueError(f'{key} is already registered.')

        self._payment_methods[key] = payment

    def pay(self, payment_type: PaymentType, amount: float):
        payment = self._payment_methods.get(payment_type)

        if payment is None:
            raise ValueError(f'Payment Method: {payment_type} is not supported.')
        
        return payment.pay(amount)

nb = NetBanking()
upi = UPI()
cc = CreditCard()

checkout = Checkout()
checkout.register_payment(PaymentType.NET_BANKING, nb)
checkout.register_payment(PaymentType.UPI, upi)
p1 = checkout.pay(PaymentType.NET_BANKING, 200)
p2 = checkout.pay(PaymentType.UPI, 5000)
