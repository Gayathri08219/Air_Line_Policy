from config import client, SYSTEM_PROMPT, MODEL_NAME

def get_bot_reply(user_message: str) -> str:
    # Generate content
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=f"{SYSTEM_PROMPT}\nPassenger: {user_message}"
    )
    return response.text

if __name__ == "__main__":
    print("\n✈ Airline Policy Chatbot (CLI Version)")
    print("Type 'exit' to stop\n")
    while True:
        user_input = input("Passenger: ")
        if user_input.lower() == "exit":
            print("Chat ended.")
            break
        try:
            reply = get_bot_reply(user_input)
            print("Bot:", reply, "\n")
        except Exception as e:
            print("Error:", e)
