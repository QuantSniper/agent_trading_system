class SignalEngine:
    def detect_signal(self, tick):
        return {
            "symbol": tick.symbol,
            "side": "BUY" if tick.volume > 100 else "NONE",
            "strength": round(tick.volume / 100, 2),
        }
