from llm import ask_llm
# "qwen", "kt"
provider = "gemini"  # 본인이 연결한 제공사로 변경합니다.
prompt = "한국어로 짧게 답하세요. 질문: 서울맛집알려줘"
result = ask_llm(prompt, provider)
print("모델:", result["model"])
print("응답:", result["answer"])
