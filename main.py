from market_data import MarketDataEngine
from signal_engine import SignalEngine
from risk_engine import RiskEngine
from execution_engine import ExecutionEngine


class TradingAgent:
    def __init__(self):
        self.market = MarketDataEngine()
        self.signal = SignalEngine()
        self.risk = RiskEngine()
        self.execution = ExecutionEngine()

    def on_tick(self, raw_tick: dict):
        tick = self.market.normalize(raw_tick)
        signal = self.signal.detect_signal(tick)

        if self.risk.validate(signal):
            self.execution.execute(signal)


if __name__ == "__main__":
    agent = TradingAgent()

    sample_tick = {
        "symbol": "BTC",
        "price": 100000,
        "volume": 180,
        "timestamp": 1710000000,
    }

    agent.on_tick(sample_tick)
