class RiskEngine:
    def validate(self, signal: dict) -> bool:
        if signal["side"] == "NONE":
            return False
        if signal["strength"] < 1.2:
            return False
        return True
