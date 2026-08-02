from ollama import Options, chat
from ollama import ChatResponse


def send_message(message_history: list[dict]) -> str:
    response: ChatResponse = chat(
        model="qwen3:0.6b",
        messages=message_history,
        options=Options(num_gpu=99, low_vram=False),
    )
    print(f"Response: {response.message.content}")
    return response.message.content


def main() -> None:
    message_history: list[dict] = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Answer concisely and correctly.",
        },
    ]

    while True:
        user_input = input("Input: ")
        if user_input == "end":
            for msg in message_history:
                print(msg)
            break

        message_history.append({"role": "user", "content": user_input})

        response = send_message(message_history=message_history)

        message_history.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()