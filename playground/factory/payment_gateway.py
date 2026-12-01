"""
Problem statement

Design a Payment Processing System supporting multiple payment gateways:
1. Razorpay
2. Stripe
3. PayPal
The application should create the appropriate payment gateway based on the client's request.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from uuid import uuid4
from decimal import Decimal

@dataclass
class PaymentResponse:
    status: bool
    message: str
    txn_id: str

@dataclass
class PaymentConfig:
    key_id: str | None = None
    key_secret: str | None = None
    api_key: str | None = None
    client_id: str | None = None
    client_secret: str | None = None
    environment: str | None = None


# Strategy Interface
class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount: Decimal, currency: str, config: PaymentConfig):
        ...

    @abstractmethod
    def refund_payment(self, transaction_id: str):
        ...

# Concrete strategies
class RazorpayPayment(Payment):

    def process_payment(self, amount: Decimal, currency: str, config: PaymentConfig):
        if config.key_id is None or config.key_secret is None:
            raise ValueError(f'Config needs not null values for key_id and key_secret.')
        
        return PaymentResponse(
            status=True,
            message=f'Payment of {amount} {currency} is successful.',
            txn_id=str(uuid4())
        ) 

    def refund_payment(self, transaction_id: str):
        return PaymentResponse(
            status=True,
            message=f'Refund of {transaction_id} is successful',
            txn_id=transaction_id
        )

class StripePayment(Payment):

    def process_payment(self, amount: Decimal, currency: str, config: PaymentConfig):
        if config.api_key is None:
            raise ValueError(f'Config needs not null values for api_key.')
        
        return PaymentResponse(
            status=True,
            message=f'Payment of {amount} {currency} is successful.',
            txn_id=str(uuid4())
        ) 

    def refund_payment(self, transaction_id: str):
        return PaymentResponse(
            status=True,
            message=f'Refund of {transaction_id} is successful',
            txn_id=transaction_id
        )

class PayPalPayment(Payment):

    def process_payment(self, amount: Decimal, currency: str, config: PaymentConfig):
        if config.client_id is None or config.client_secret is None or config.environment is None:
            raise ValueError(f'Config needs not null values for client_id, client_secret, environment.')
        
        return PaymentResponse(
            status=True,
            message=f'Payment of {amount} {currency} is successful.',
            txn_id=str(uuid4())
        ) 

    def refund_payment(self, transaction_id):
        return PaymentResponse(
            status=True,
            message=f'Refund of {transaction_id} is successful',
            txn_id=transaction_id
        )

class PaymentFactory:
    def __init__(self):
        self._strategies = {}

    def register(self, payment_type: str, payment_cls: type[Payment]):
        if payment_type in self._strategies:
            raise ValueError(f'Payment type: {payment_type} already registered.')

        if not issubclass(payment_cls, Payment):
            raise ValueError(f'Payment is not of the required type.')

        self._strategies[payment_type] = payment_cls

    def create(self, payment_type):
        payment = self._strategies.get(payment_type)

        if payment is None:
            raise ValueError(f'Payment type: {payment_type} is not registered.')

        return payment()

class PaymentService:
    def __init__(self, factory):
        self._factory = factory
        self._payments = {}

    def process_payment(self, payment_type: str, amount: Decimal, currency: str, config: PaymentConfig):
        payment = self._factory.create(payment_type)
        result = payment.process_payment(amount, currency, config)

        if result.status:
            self._payments[result.txn_id] = payment

        return result

    def refund_payment(self, transaction_id):
        payment = self._payments.get(transaction_id)
        if payment is None:
            raise ValueError(f'Transaction id: {transaction_id} does not exist.')
        
        return payment.refund_payment(transaction_id)

factory = PaymentFactory()
factory.register('razorpay', RazorpayPayment)
factory.register('stripe', StripePayment)
factory.register('paypal', PayPalPayment)

payment = PaymentService(factory)
result = payment.process_payment('razorpay', Decimal('200'), 'usd', PaymentConfig(key_id='cneiucneiufn', key_secret='fnceirunr'))
print(result)
result = payment.refund_payment(transaction_id=result.txn_id)
print(result)