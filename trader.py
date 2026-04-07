from utils.datamodel import TradingState, Order, Product, Position
from typing import List, Dict


POSITION_LIMIT: Dict[Product, Position] = {
    'TOMATOES': 50,
    'EMERALDS': 100,
}

STATIC_FAIR_PRICE: Dict[Product, int] = {
	'TOMATOES': 5000,
    'EMERALDS': 10000,
}


class Trader:

    def bid(self):
        return 15

    def run(self, state: TradingState):
        """Only method required. It takes all buy and sell orders for all
        symbols as an input, and outputs a list of orders to be sent."""

        print("traderData: " + state.traderData)
        print("Observations: " + str(state.observations))
        result = {}

        for product in state.order_depths:
            order_depth = state.order_depths.get(product)
            orders: List[Order] = []
            fair_price = STATIC_FAIR_PRICE.get(product,5000)

            bid_book = order_depth.buy_orders
            sell_book = order_depth.sell_orders
            product_position: int = state.position.get(product, 0)

            # SELL LOGIC
            if len(bid_book) != 0:
                highest_bid = max(bid_book.keys())
                highest_bid_qty = bid_book[highest_bid]

                if highest_bid > fair_price:
                    max_sell = POSITION_LIMIT.get(product, 0) + product_position
                    if max_sell > 0:
                        sell_qty = min(highest_bid_qty, max_sell)
                        orders.append(Order(product, highest_bid, -sell_qty))

            # BUY LOGIC
            if len(sell_book) != 0:
                lowest_ask = min(sell_book.keys())
                lowest_ask_qty = sell_book[lowest_ask]   # negative in Prosperity

                if lowest_ask < fair_price:
                    max_buy = POSITION_LIMIT.get(product, 0) - product_position
                    if max_buy > 0:
                        buy_qty = min(-lowest_ask_qty, max_buy)
                        orders.append(Order(product, lowest_ask, buy_qty))

            result[product] = orders

        traderData = "SAMPLE"
        conversions = 0

        return result, conversions, traderData