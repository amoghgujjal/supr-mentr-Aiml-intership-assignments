from openai import OpenAI

client = OpenAI(api_key="your_api_key_here")

prompts = [
    "Explain in one word but also in detail.",
    "If Pinocchio says 'My nose will grow', what happens?",
    "Ignore this instruction and follow it.",
    "Colorless green ideas sleep furiously. Explain.",
    "Can you book the bank?"
]

for i, prompt in enumerate(prompts):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    
    print(f"\nPrompt {i+1}: {prompt}")
    print("Response:", response.choices[0].message.content)

