
import os
import asyncio
import sys

from dotenv import load_dotenv
 # TAVILY_API_KEY는 .env에서 자동으로 로드됨
from openai import AsyncOpenAI
from agents import set_tracing_disabled
set_tracing_disabled(disabled=True)
from openai import OpenAI
from agents import Runner

from transformers import AutoTokenizer, AutoModelForCausalLM
from transformers import BitsAndBytesConfig
import torch


def main():
    load_dotenv()

    from huggingface_hub import login
    hf_token = os.environ.get("HUGGINGFACE_HF_TOKEN", "")
    if hf_token:
        login(token=hf_token)

    model_name = "google/gemma-3-270m"
    tokenizer = AutoTokenizer.from_pretrained(model_name)

    # Use 4-bit quantization only if CUDA is available; otherwise load standard FP32 on CPU
    if torch.cuda.is_available():
        quant_config = BitsAndBytesConfig(load_in_4bit=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            quantization_config=quant_config,
            device_map="auto",
        )
    else:
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,
        )
    model.eval()

    if len(sys.argv) > 1:
        input_text = " ".join(sys.argv[1:])
    else:
        input_text = input("프롬프트를 입력하세요: ")

    # Character-length policy: default 200 chars; shorter for short queries
    char_limit = 200
    if len(input_text.strip()) <= 30:
        char_limit = 60
    inputs = tokenizer(input_text, return_tensors="pt").to(model.device)

    with torch.no_grad():
        # Use greedy decoding to avoid sampling on potentially unstable logits
        outputs = model.generate(**inputs, max_new_tokens=200, do_sample=False)

    # Decode only the generated continuation (exclude the prompt tokens)
    gen_tokens = outputs[0][inputs["input_ids"].shape[1]:]
    response = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()

    # Enforce the character limit
    if len(response) > char_limit:
        response = response[:char_limit].rstrip()

    print(response)


if __name__ == "__main__":
    main()
