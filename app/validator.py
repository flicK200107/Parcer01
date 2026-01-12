from typing import Dict, Any

class Validator:
    def __init__(self):
        pass

    def validate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate extracted data and calculate confidence/issues."""
        issues = []
        confidence = data.get("confidence", 1.0)

        # Rule 1: Area must be positive
        if data.get("area", 0) <= 0:
            issues.append("Invalid area value")
            confidence -= 0.2

        # Rule 2: Price must be in a reasonable range (example rule)
        if data.get("price_sqm", 0) > 100 or data.get("price_sqm", 0) < 5:
            issues.append("Unusual price_sqm detected")
            confidence -= 0.1

        # Rule 3: Address should contain a city (German cities for NAI Apollo)
        german_cities = ["München", "Munich", "Berlin", "Hamburg", "Frankfurt", "Download"]
        if not any(city.lower() in data.get("address", "").lower() for city in german_cities):
            issues.append("City not recognized in address")
            confidence -= 0.1

        return {
            "is_valid": len(issues) == 0,
            "issues": issues,
            "confidence": max(0.0, confidence)
        }
