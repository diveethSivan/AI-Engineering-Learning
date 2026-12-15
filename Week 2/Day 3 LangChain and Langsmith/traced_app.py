from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model_name="gpt-4o-mini")

prompts = ["What is Artificial Intelligence? Explain in two sentences.",

    "Explain five applications of Artificial Intelligence in everyday life with examples.",

    "Explain how Artificial Intelligence is transforming healthcare, education, banking and transportation. Include practical examples, benefits, challenges and future opportunities for each industry."]

for prompt in prompts:
    response = llm.invoke(prompt)
    print(f"Prompt: {prompt}\n")
    print(f"Response: {response.content}\n")
    print(f"Input tokens: {response.usage_metadata['input_tokens']}")
    print(f"Output tokens: {response.usage_metadata['output_tokens']}")
    print(f"Total tokens: {response.usage_metadata['total_tokens']}")
    print(f"Model name: {response.response_metadata['model_name']}")
    print(f"Finish reason: {response.response_metadata['finish_reason']}")
    print("=" * 80)