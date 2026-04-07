from utils.datamodel import Listing, OrderDepth, Trade, TradingState, Observation
from trader import Trader

timestamp = 100

listings = {
    "TOMATO": Listing(
        symbol="TOMATO",
        product="TOMATO",
        denomination="XIREC",
    ),
    "EMERALD": Listing(
        symbol="EMERALD",
        product="EMERALD",
        denomination="XIREC",
    ),
}

# Normal order book: highest buy < lowest sell
book1 = OrderDepth()
book1.buy_orders = {
    10: 12,
    9: 5,
}
book1.sell_orders = {
    11: -10,
    14: -12,
    18: -20,
}

book2 = OrderDepth()
book2.buy_orders = {
    132: 30,
    100: 20,
}
book2.sell_orders = {
    180: -30,
    200: -50,
}

order_depths = {
    "TOMATO": book1,
    "EMERALD": book2,
}

own_trades = {
    "TOMATO": [
        Trade(
            symbol="TOMATO",
            price=10,
            quantity=2,
            buyer="SUBMISSION",
            seller="",
            timestamp=95,
        )
    ],
    "EMERALD": [],
}
market_trades = {
    "TOMATO": [
        Trade(
            symbol="TOMATO",
            price=11,
            quantity=4,
            buyer="",
            seller="",
            timestamp=90,
        )
    ],
    "EMERALD": [],
}

position = {
    "TOMATO": 0,
    "EMERALD": 0,
}

observations = Observation(
    plainValueObservations={},
    conversionObservations={}
)

traderData = ""

state = TradingState(
    traderData=traderData,
    timestamp=timestamp,
    listings=listings,
    order_depths=order_depths,
    own_trades=own_trades,
    market_trades=market_trades,
    position=position,
    observations=observations,
)

trader = Trader()

result, conversions, new_traderData = trader.run(state=state)

print("RESULT:")
print(result)
print("CONVERSIONS:", conversions)
print("TRADERDATA:", new_traderData)