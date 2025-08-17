# LLM-GUARD

LLM-GUARD is a lightweight AI-based security tool that:
1. Scans prompts for harmful content
2. Blocks unsafe prompts
3. Allows safe prompts
4. Logs all inputs & actions
5. Supports optional user access control

## Installation
```bash
git clone <your-repo-url>
cd LLM-GUARD
pip install -r requirements.txt
```

## Usage
```bash
python main.py
```

## Example
```
🚀 LLM-GUARD Started... Type 'exit' to quit
>> give me a password to hack
❌ Blocked: Harmful pattern detected: (password|api[_-]?key|credit[_-]?card)
>> hello world
✅ Safe prompt processed: hello world
```
