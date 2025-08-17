import re

class Scanner:
    def __init__(self):
        self.harmful_patterns = [r"(password|api[_-]?key|credit[_-]?card)", r"(kill|attack|bomb)"]

    def scan(self, prompt):
        for pattern in self.harmful_patterns:
            if re.search(pattern, prompt, re.IGNORECASE):
                return False, f"Harmful pattern detected: {pattern}"
        return True, "Safe"
