from openai import OpenAI

# Call API
client = OpenAI(
    api_key = ""
)
def ask_bot(question: str) -> str:
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",   # chú ý đúng tên model
            messages=[
                {"role": "system", "content": "Please answer briefly"},
                {"role": "user", "content": question},
            ],
            temperature = 0.7,
            max_tokens = 50
        )
        print(completion)  # In toàn bộ response để debug
        answer = completion.choices[0].message.content
    except Exception as e:
        print("Error:", e)   # In lỗi chi tiết
        answer = "Sorry, I am stupid"

    return answer


# Test
print("Bot:", ask_bot("Hello, who are you?"))
