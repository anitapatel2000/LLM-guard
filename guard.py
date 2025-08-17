from scanner import Scanner
from logger import Logger

class LLMGuard:
    def __init__(self):
        self.scanner = Scanner()
        self.logger = Logger()

    def process_prompt(self, prompt, user="anonymous"):
        safe, msg = self.scanner.scan(prompt)
        if not safe:
            self.logger.log(prompt, "BLOCKED", user)
            return f"❌ Blocked: {msg}"
        else:
            self.logger.log(prompt, "ALLOWED", user)
            return f"✅ Safe prompt processed: {prompt}"
