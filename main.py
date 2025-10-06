from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

# Load fine-tuned model and tokenizer
model_path = "./trained_model"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSeq2SeqLM.from_pretrained(model_path)

test_cases = [input("Your sentence: ")]
for sentence in test_cases:
    input_text = f"classify: {sentence}"
    inputs = tokenizer(input_text, return_tensors="pt").to(model.device)
    output_ids = model.generate(**inputs, max_new_tokens=10, num_beams=4, early_stopping=True)
    output = tokenizer.decode(output_ids[0], skip_special_tokens=True).strip()
    print(f"Input: {input_text} -> Sentiment: {output}")