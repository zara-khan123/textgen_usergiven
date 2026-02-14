from transformers import pipeline

gpt_ai = pipeline(
    "text-generation",
    model="gpt2"

    )

print("===GPT TEXT GENERATION SYSTEM===")
print("Type 'exit' to stop program")

while True:
    user_prompt = input("\nEnter your prompt: ")

    if user_prompt.lower() == "exit":
        print("Exiting GPT system...")
        break

    output = gpt_ai(
        user_prompt,
        max_length=80,
        temperature=0.7,
        top_k=50,
        top_p=0.9,
        num_return_sequences=1
        )
    
    generated_text = output[0]["generated_text"]

    print("Generated text:")
    print(generated_text)