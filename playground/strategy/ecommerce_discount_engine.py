"""
Discount (Interface) -> FestivalDiscount, MembershipDiscount, CouponDiscount, BulkPurchaseDiscount
Maintain Discount strategies in a registry(dict) with register functionality inside DiscountEngine class
(no idea, did not understood these): 6, 7
Customer class: cust_id: str, is_member: bool

I'll use strategy pattern for picking the discount logic
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from uuid import uuid4

class Coupons(Enum):
    NEW10 = 0.1
    HAPPY20 = 0.2

@dataclass
class Customer:
    cust_id: str
    is_member: bool

# Strategy Interface
class Discount(ABC):

    @abstractmethod
    def calculate(self, amount: float, customer: Customer, coupon_code: str | None = None):
        pass


# Concrete Strategies
class FestivalDiscount(Discount):

    def calculate(self, amount: float, customer: Customer, coupon_code: str | None = None):
        return 0.9 * amount

class MembershipDiscount(Discount):

    def calculate(self,  amount: float, customer: Customer, coupon_code: str | None = None):
        if not customer.is_member:
            return amount

        return 0.9 * amount

class CouponDiscount(Discount):
    def calculate(self, amount: float, customer: Customer, coupon_code: str | None = None):
        if coupon_code is None:
            return amount

        if coupon_code not in Coupons.__members__:
            raise ValueError(f'Invalid Coupon code: {coupon_code}')

        discount_percent = Coupons[coupon_code].value

        return (1 - discount_percent) * amount

class BulkPurchaseDiscount(Discount):

    def calculate(self, amount: float, customer: Customer, coupon_code: str | None = None):
        if amount < 10000:
            return amount
        
        return 0.9 * amount

class DiscountEngine:
    def __init__(self):
        self.discount_strategies = {}

    def register(self, discount_key: str, discount: Discount):
        if not isinstance(discount, Discount):
            raise ValueError(f'Invalid type of discount.')

        if discount_key in self.discount_strategies:
            raise ValueError(f'Discount with name: {discount_key} already exists.')

        self.discount_strategies[discount_key] = discount

    def apply_eligible_discounts(self, customer: Customer, amount: float, coupon_code: str | None = None):
        final_price = amount
        for key, obj in self.discount_strategies.items():
            final_price = obj.calculate(final_price, customer, coupon_code)

        return final_price


    def calculate(self, customer: Customer, amount: float, coupon_code: str | None = None):
        if amount <= 0:
            raise ValueError('Invalid amount')

        
        return self.apply_eligible_discounts(customer, amount, coupon_code)

customer1 = Customer(str(uuid4()), True)
customer2 = Customer(str(uuid4()), False)

fd = FestivalDiscount()
md = MembershipDiscount()
cd = CouponDiscount()
bd = BulkPurchaseDiscount()

de = DiscountEngine()
de.register('festival_discount', fd)
de.register('membership_discount', md)
de.register('coupon_discount', cd)
de.register('bulk_purchase_discount', bd)

price = de.calculate(customer1, 20000, 'HAPPY20')
print(price)