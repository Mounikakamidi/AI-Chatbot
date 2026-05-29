from transformers import pipeline

chatbot = pipeline(
    "text-generation",
    model="distilgpt2"
)

responses = {

    "python": "Python is a popular programming language.",

    "java": "Java is used for web, mobile, and enterprise applications.",

    "ai": "AI stands for Artificial Intelligence.",

    "hello": "Hello! Welcome to the chatbot.",

    "your name": "I am an AI chatbot created using Python."
}

print("AI Chatbot Started!")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ").lower()

    if question == "exit":
        print("Chatbot stopped.")
        break

    found = False

    for key in responses:

        if key in question:

            print("\nBot:", responses[key])
            print()

            found = True
            break

    # AI response if no rule matches
    if not found:

        response = chatbot(
            question,
            max_new_tokens=30,
            do_sample=True,
            temperature=0.7
        )

        answer = response[0]['generated_text']

        print("\nBot:", answer)
        print()