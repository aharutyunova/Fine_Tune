from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    Trainer,
    TrainingArguments,
    DataCollatorForSeq2Seq
)
from datasets import Dataset
from peft import get_peft_model, LoraConfig, TaskType
import torch
import train_data

# Step 1: Load and fix dataset input format
dataset = Dataset.from_dict({
    "input": [f"{item['input']}" for item in train_data.data],
    "output": [item["output"] for item in train_data.data]
})

# Step 2: Model & Tokenizer
model_name = "t5-base"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

# Step 3: Tokenization function
def tokenize(example):
    model_inputs = tokenizer(
        example["input"],
        truncation=True,
        padding="max_length",
        max_length=80
    )
    with tokenizer.as_target_tokenizer():
        labels = tokenizer(
            example["output"],
            truncation=True,
            padding="max_length",
            max_length=80
        )
    labels["input_ids"] = [
        (id if id != tokenizer.pad_token_id else -100)
        for id in labels["input_ids"]
    ]
    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

tokenized_dataset = dataset.map(tokenize, remove_columns=["input", "output"])

# Step 4: LoRA configuration
peft_config = LoraConfig(
    task_type=TaskType.SEQ_2_SEQ_LM,
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    bias="none",
    target_modules=["q", "v"]
)

model = get_peft_model(model, peft_config)
model.print_trainable_parameters()

# Step 5: Training arguments
training_args = TrainingArguments(
    output_dir="./results",
    per_device_train_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=3e-4,
    num_train_epochs=10,
    logging_steps=10,
    save_strategy="no",
    report_to="none",
    fp16=True if torch.cuda.is_available() else False
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=DataCollatorForSeq2Seq(tokenizer, model=model)
)

# Step 6: Test BEFORE fine-tuning
test_cases = [input("Your sentence: ")]
for sentence in test_cases:
    input_text = f"classify: {sentence}"
    inputs = tokenizer(input_text, return_tensors="pt").to(model.device)
    output_ids = model.generate(**inputs, max_new_tokens=10, num_beams=4, early_stopping=True)
    output = tokenizer.decode(output_ids[0], skip_special_tokens=True).strip()
    print(f"Input: {input_text} -> Sentiment: {output}")

# Step 7: Train
# trainer.train()

# # Step 8: Save model
# model.save_pretrained("./trained_model1")
# tokenizer.save_pretrained("./trained_model1")
