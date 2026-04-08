from transformers import pipeline

chatbot = pipeline("text-generation", model="distilgpt2")

print("Minimal Local Chatbot Ready!")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    response = chatbot(user_input, max_length=50, do_sample=True)[0]['generated_text']
    print("AI:", response)
