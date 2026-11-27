"""
Requirements:
1. Support 3 Routing strategies at run time
2. Common Interface for all 3 strategies
3. Each strategy returns { distance, eta, toll_cost }
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
import random

def get_random_eta():
    return random.randint(1, 100)

def get_random_distance():
    return random.uniform(0.1, 1000.0)

def get_random_toll_cost():
    SAMPLE_TOLL_PRICES = [0, 50, 100, 150, 200, 250, 300]

    return random.choice(SAMPLE_TOLL_PRICES)

@dataclass
class RoutingStrategyResponse:
    distance: float
    eta: int
    toll_cost: float

# Route interface
class RoutingStrategy(ABC):

    @abstractmethod
    def calculate(self, source, destination) -> RoutingStrategyResponse:
        pass

# Concrete Strategies
class FastestRoutingStrategy(RoutingStrategy):

    def calculate(self, source, destination) -> RoutingStrategyResponse:

        return RoutingStrategyResponse(
            distance=get_random_distance(),
            eta=get_random_eta(),
            toll_cost=get_random_toll_cost()
        )

class ShortestRoutingStrategy(RoutingStrategy):

    def calculate(self, source, destination) -> RoutingStrategyResponse:

        return RoutingStrategyResponse(
            distance=get_random_distance(),
            eta=get_random_eta(),
            toll_cost=get_random_toll_cost()
        )

class TollFreeRoutingStrategy(RoutingStrategy):

    def calculate(self, source, destination) -> RoutingStrategyResponse:

        return RoutingStrategyResponse(
            distance=get_random_distance(),
            eta=get_random_eta(),
            toll_cost=0
        )

class NavigationEngine:
    def __init__(self):
        self._navigation_strategies = {}

    def register(self, strategy_name: str, strategy: RoutingStrategy):
        if strategy_name in self._navigation_strategies:
            raise ValueError(f'Strategy Name: {strategy_name} already exists')

        if not isinstance(strategy, RoutingStrategy):
            raise ValueError(f'Strategy is not of the required type')

        self._navigation_strategies[strategy_name] = strategy

    def calculate(self, strategy_name: str, source, destination) -> RoutingStrategyResponse:
        strategy = self._navigation_strategies.get(strategy_name)

        if strategy is None:
            raise ValueError(f'Strategy: {strategy_name} doesn\'t exist.')

        return strategy.calculate(source, destination)

fr = FastestRoutingStrategy()
sr = ShortestRoutingStrategy()
tf = TollFreeRoutingStrategy()

ne = NavigationEngine()
ne.register('fastest_route', fr)
ne.register('shortest_route', sr)
ne.register('toll_free_route', tf)

result1 = ne.calculate('fastest_route', 'jingle bells street', 'namish palace')
result2 = ne.calculate('shortest_route', 'asdcs', 'ntrcyt')
result3 = ne.calculate('toll_free_route', 'Lollz st.', 'Habbybar')

print(result1)
print(result2)
print(result3)