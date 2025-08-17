from guard import LLMGuard

guard = LLMGuard()

print("🚀 LLM-GUARD Started... Type 'exit' to quit")

while True:
    user_input = input(">> ")
    if user_input.lower() == "exit":
        break
    result = guard.process_prompt(user_input, user="test_user")
    print(result)
