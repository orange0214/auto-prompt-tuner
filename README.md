# 🚀 Self-Improving Summarization System  
### *A Feedback-Driven LLM Pipeline for Automatic Prompt Optimization*

## 📌 Overview
This project builds a **self-improving summarization pipeline** that automatically extracts online articles, generates summaries, evaluates their quality, and iteratively optimizes its own prompts through a feedback loop.

The result is a **meta-level AI system** capable of enhancing its summarization quality over time with minimal human intervention.

---

## 📂 Project Architecture

```
auto_prompt_tuner/
├── extraction/      # Jina AI integration for content fetching
├── summarization/   # LLM summarization logic
├── evaluation/      # LLM-as-a-Judge logic
├── optimization/    # Prompt optimization logic
├── storage/         # Database models and persistence
└── pipeline/        # Orchestration logic
```

### Modules
- **`extraction`**: Handles fetching articles from URLs and parsing them into clean text using Jina AI.
- **`summarization`**: Manages LLM interactions to generate summaries based on the current prompt version.
- **`evaluation`**: Implements the "Judge" that scores summaries against defined criteria (coverage, accuracy, etc.).
- **`optimization`**: Contains the logic to analyze evaluation scores and generate improved prompts.
- **`storage`**: Defines data models (Articles, Summaries, Evaluations) and handles database operations.
- **`pipeline`**: Orchestrates the entire flow from extraction to optimization.

---

## 🧠 Core Idea
Instead of using a static summarization prompt, the system performs:

1. **Content Extraction** (via Jina AI)
2. **LLM Summarization**
3. **LLM Evaluation (LLM-as-a-Judge)**
4. **Prompt Improvement using LLM**
5. **Iterative Feedback Loop**
6. **Human Verification**

A continuous cycle emerges:

> **Generate → Evaluate → Optimize → Repeat**

---



## 🏗️ System Pipeline

### Step 1. Fetch Articles from Hacker News
Retrieve article metadata + URLs using the Hacker News API.

---

### Step 2. AI-Based Content Extraction (Powered by Jina)
Use Jina AI Web Reader to extract clean article text:

- Title  
- Main content  
- Metadata  
- Cleaned, text-only body  

This ensures high-quality input for summarization.

---

### Step 3. First-Generation Summarization
Generate an initial summary using a baseline prompt:

> **prompt_v1 + article_content → summary_v1**

---

### Step 4. LLM-Based Evaluation (LLM-as-a-Judge)
Each summary is evaluated by an LLM based on:

- Coverage  
- Accuracy  
- Coherence  
- Conciseness  
- Faithfulness / Non-hallucination  
- Style  

The evaluator outputs:

- A numeric score  
- A qualitative explanation  

This reflects the **quality of the prompt** used for summarization.

---

### Step 5. Prompt Improvement (Self-Optimization Loop)
Based on:

- The generated summary  
- The evaluator’s score  
- Feedback from evaluation  
- The previous prompt  
- The original article  

An LLM generates an **improved summarization prompt** (prompt_v2, v3, …).

---

### Step 6. Large-Scale Evaluation (e.g., 1000 Cases)
Run the improved prompt across a large dataset:

- 1000+ Hacker News articles  
- Automatic summarization  
- Automatic scoring  
- Score aggregation  
- Quality trend tracking  

Ensures improvement is **statistically significant**.

---

### Step 7. Preventing Overfitting
To ensure robustness:

- Evaluate prompts on **different content types**  
- Use **randomized article sampling**  
- Validate on **unseen data**  
- Compare across versions  
- Detect degradation or drift  

---

### Step 8. Human Verification
Randomly sample ~10 cases per iteration:

- Humans check summary quality  
- Humans confirm evaluator correctness  
- Humans assign final scores  
- Human judgment determines when to **stop training**  

Provides a final safety mechanism.

---



## 🔁 Feedback Loop Summary

> **Extract → Summarize → Evaluate → Optimize Prompt → Re-evaluate → Improve Further**

---



## 🎯 Expected Outcomes

- A dynamically optimized and robust summarization prompt  
- A scalable feedback-driven pipeline  
- Reliable summary quality across diverse content  
- A hybrid AI + human verification system  
- Foundation for auto-prompting, auto-evaluation, or RLHF-style systems  

---



## 📚 Keywords  

`LLM-as-a-Judge` · `Prompt Optimization` · `Self-Refine` · `Meta Prompting` ·  
`Iterative Feedback` · `Summarization` · `Jina Extractor` · `Evaluation Pipeline`