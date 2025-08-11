# Fine-tuning Plan for LLaMA-3-8B-Instruct on Strategic Blueprint Data

## 1. Setup

To fine-tune the `LLaMA-3-8B-Instruct` model on our prepared instruction–context–response dataset, we will use the Hugging Face ecosystem with the following key Python libraries:

- **transformers** – Core library for loading, tokenizing, and training transformer models.
- **datasets** – For loading and processing `.jsonl` training data at scale.
- **trl** – Provides the `SFTTrainer` for supervised fine-tuning with instruction-style datasets.
- **peft** – Parameter-Efficient Fine-Tuning utilities, including LoRA and QLoRA integration.
- **bitsandbytes** – Enables 4-bit quantization for memory-efficient model loading.
- **accelerate** – Manages hardware abstraction, mixed precision, and distributed/multi-GPU setups.

## 2. Technique: Why QLoRA

We will use **QLoRA** because:
- It **loads the base model in 4-bit precision**, reducing memory requirements drastically (e.g., fitting 8B parameters on smaller GPUs).
- It **freezes the base model weights** and trains only small LoRA adapter layers (~0.2% of parameters), reducing compute cost and overfitting risk.
- It preserves **base model general knowledge** while specializing it on our marketing “re-expression” domain.

## 3. Hyperparameters (Initial)

| Parameter                | Value  | Rationale                                                                                     |
|--------------------------|--------|-----------------------------------------------------------------------------------------------|
| `lora_r`                 | 16     | Balanced adapter size for an 8B model, enough capacity without overfitting small domain data. |
| `lora_alpha`             | 32     | Scaling factor tuned to match `lora_r` and stabilize learning.                                |
| `lora_dropout`           | 0.05   | Prevents overfitting; small dropout.                                                          |
| `learning_rate`          | 2e-4   | Aggressive enough for LoRA layers, not so high to destabilize.                                |
| `num_train_epochs`       | 3      | Sufficient passes for small-to-medium domain datasets.                                        |
| `per_device_train_batch_size` | 4 | Balanced for an 8B model in 4-bit precision on a high-memory GPU (e.g. A100 40GB)..                          |
| `gradient_accumulation_steps` | 8 | Simulates larger batch size without memory blow-up.                                           |
| `max_seq_length`         | 1024   | Matches long marketing blueprint contexts.                                                    |
| `lr_scheduler_type`      | cosine | Smooth learning rate decay for stability.                                                     |

## 4. Evaluation

We will evaluate fine-tuning success through:

**Automatic metrics:**
- **ROUGE-L / BLEU** – Measures overlap with reference re-expressions.
- **BERTScore** – Embedding-based similarity for semantic closeness.

**LLM-based evaluation:**
- Use GPT-4 or another strong model to score outputs on dimensions like:
  - Relevance to instruction
  - Tone and style alignment
  - Marketing expertise

**Human evaluation:**
- Ask marketing domain experts to rate outputs on:
  - Persuasiveness
  - Tone authenticity
  - etc
  
**Further validation:**
- Blind A/B testing of model-generated copy vs human expert copy with target persona test groups.


## 5. Running the data preparation locally
To generate the training dataset from the Strategic Blueprint:

```bash
python scripts/prepare_data.py \
    --blueprint_path ../local_data/strategic_blueprint.json \
    --training_data_output_path ../local_data/training.jsonl
```
Note: You can also omit the arguments which will fall back to the default values, this assumes
the blueprint file exists under `local_data/strategic_blueprint.json` and 
produces the output training JSONL file under `local_data` as well.
