from dataclasses import dataclass

@dataclass
class Tick:
    symbol: str
    price: float
    volume: float
    timestamp: int


class MarketDataEngine:
    def normalize(self, raw_tick: dict) -> Tick:
        return Tick(
            symbol=raw_tick["symbol"],
            price=float(raw_tick["price"]),
            volume=float(raw_tick["volume"]),
            timestamp=int(raw_tick["timestamp"]),
        )
