# 基于OpenAI API的简单对话Demo
import openai

# 替换为你的OpenAI API密钥（注册后获取）
openai.api_key = "your_api_key"

def chat_with_ai(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# 测试交互
if __name__ == "__main__":
    user_input = input("你：")
    ai_reply = chat_with_ai(user_input)
    print(f"AI：{ai_reply}")
