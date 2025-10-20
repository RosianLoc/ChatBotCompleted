from openai import OpenAI

# ====== CẤU HÌNH OPENAI CLIENT ======
client = OpenAI(
    api_key="REMOVEDproj-jhaxlTsrC38K12ujVUt-ecS-zDEQSbKvln7XALXLWF7iKF-62fRkfWc6dXkwxO8MkfSKo2jl8wT3BlbkFJ0bpua4_OFfoHPnfASj8KwBphwQ6n5nVwvHdb_NtoowE2A7fZlwB3xNTYloyMio_kX1kkVDE1QA"
)

# ====== HÀM HỎI BOT ======
def ask_bot(question: str) -> str:
    """Gửi câu hỏi lên OpenAI và trả về câu trả lời"""
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers briefly."},
                {"role": "user", "content": question},
            ],
            temperature=0.7,
            max_tokens=100,
        )

        # In phản hồi ra terminal (debug)
        answer = completion.choices[0].message.content.strip()
        print(f"User: {question}")
        print(f"Bot: {answer}\n")

        return answer

    except Exception as e:
        print("❌ Error calling OpenAI:", e)
        return "Sorry, I cannot answer right now."


# ---- TEST LOCAL ----
# print("Bot:", ask_bot("Hello, who are you?"))
