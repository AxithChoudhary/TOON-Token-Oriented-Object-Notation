# Are You Wasting Money on LLMs? Why JSON is Costing You (And What TOON Is)

**Blog Post**
**Topic:** LLMs, Token Efficiency, JSON, TOON

---

## 💡 First, What Are Tokens and Why Do They Matter?

Before we dive into data formats, we need to understand the single most important unit of measurement for Large Language Models (LLMs): the **token**.

### What is a Token?

A token is the basic unit of text that an LLM processes. It's not quite a character and not always a full word. Think of tokens as the "pieces" of text the model "sees."

* Common words like "the" or "is" might be **one token**.
* Longer or less common words might be broken down. For example, the word "tokenization" could be split into tokens like `token`, `iza`, and `tion`.
* Punctuation (like `{`, `"`, or `,`) almost always counts as its own token.


### Why Do Tokens Matter? (Cost, Speed, and Context)

Tokens are the currency of LLMs. Everything revolves around them:

1.  **💰 Cost:** Most commercial LLM APIs (from OpenAI, Anthropic, Google, etc.) charge you **per token**. This includes both the tokens you send in your prompt (input tokens) and the tokens the model generates (output tokens). **More tokens = more money.**
2.  **🧠 Context Window:** Every LLM has a "context window," which is its short-term memory (e.g., 4,000 tokens, 32,000 tokens, or more). This is the *maximum* number of tokens the model can consider at one time. If your input prompt is 3,000 tokens, the model only has 1,000 tokens left for its answer in a 4k window.
3.  **⏱️ Latency (Speed):** Processing more tokens takes more computational power and time. Larger prompts mean slower responses from the model.

### The Core Problem with LLMs (And Your Data)

This brings us to the fundamental challenges of working with LLMs:

* **Limited Context:** You can't just feed an LLM an entire database or a 500-page document. You are *always* fighting the context window limit.
* **High Cost:** If your prompts are inefficient, you are literally throwing money away by paying for "junk" tokens (like repetitive syntax) that don't add value.
* **Signal vs. Noise:** You want to fill your prompt with as much useful information ("signal") as possible, while minimizing the formatting overhead ("noise").

This is exactly why your choice of data format matters.

---

## 📦 What is JSON? (And Why We Love It)

JSON (JavaScript Object Notation) is a well-known data serialization format. It’s human-readable, easy to parse, and supports nested objects, arrays, strings, numbers, and booleans.

It’s ubiquitous: APIs return JSON, databases export JSON, and config files use JSON. So far so good.

**Example:**
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "age": 28,
    "email": "john.doe@example.com",
    "city": "New York"
  },
  {
    "id": 2,
    "name": "Jane Smith",
    "age": 32,
    "email": "jane.smith@example.com",
    "city": "Los Angeles"
  }
]
```

## The Problem: JSON vs. LLMs
When you integrate JSON as part of prompts or structured data input to an LLM, several problems appear:

Token / Context Overhead LLMs work with tokens. Every single character—braces {}, quotes ", commas ,, and especially repeated field names—gets tokenized. JSON is verbose. When you pass large arrays of structured data (like retrieval context or database output), that verbosity becomes a meaningful cost. Converting a large list of user records to JSON can eat up thousands of tokens purely for the syntax overhead.

Cost & Latency Implications Since input tokens cost money and affect how much context you can carry, the wasted tokens from JSON syntax reduce how much "useful" data you can send and directly increase your bill. More tokens also means more compute, which means more latency.

Risk of Hitting Context Window If you’re using JSON for large data dumps, you might hit the model’s context window limit or have to trim useful content just because the "format overhead" is so large.

Structural Redundancy In JSON arrays of uniform objects, you repeat the same field keys over and over (“id”, “name”, “age”, etc.). This is incredibly wasteful for the model, which could infer this structure just once.

In short: JSON is great for APIs and storage, but it is not optimized for feeding structured data into LLMs at scale.

## Introducing TOON: The Token-Saving Solution
TOON stands for Token-Oriented Object Notation. It’s designed specifically to optimize structured data for LLM input.

Its key advantage is reducing the token count by omitting redundant syntax: fewer braces, quotes, and repeated keys. It uses a tabular style for uniform arrays of objects: you declare the field names once, then just list the rows.

TOON Example:

Code snippet
```
[2,]{id,name,age,email,city}:
  1,John Doe,28,john.doe@example.com,New York
  2,Jane Smith,32,jane.smith@example.com,Los Angeles
```

JSON Equivalent (for comparison):

JSON
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "age": 28,
    "email": "john.doe@example.com",
    "city": "New York"
  },
  {
    "id": 2,
    "name": "Jane Smith",
    "age": 32,
    "email": "jane.smith@example.com",
    "city": "Los Angeles"
  }
]
```

For this simple example, the savings are clear. For larger datasets, developers report token savings around 30-60% compared to JSON.

## How TOON Helps Your RAG/SQL Workflow
Given your work with RAG systems, LLM prompts, and structured context (pulling data from a vector store or DB to feed the model), here’s how TOON can help:

Pack More Data: When you have lists of similar records (e.g., search results, retrieved document metadata, table rows) and you want to include many entries in a prompt, converting them to TOON means you send more useful data per token.

Save Money & Gain Headroom: If you’re hitting token limits or paying a lot for input tokens, using TOON gives you headroom. You can pack more content for the same price.

Improve Prompt Efficiency: You're sending less noise (format overhead) and more signal (actual data).

The best practice: Your internal system can (and should) remain JSON. Then, at the "translation layer" just before building the final prompt, convert your JSON data to TOON.

Example: You have 100 rows of user data.

JSON version: Might be ~2000 tokens.

TOON version: Might be ~800 tokens.

That means you can include 2-3x as many rows for the same cost and context window budget.

🤔 When to Use TOON (And When Not To)
✅ Use TOON when...
You have uniform arrays of objects (many items, same set of fields) to feed into an LLM prompt.

Token budget is a concern (either cost or context-window limit).

You need a readable but compact structure.

The dataset is relatively "flat" and values are simple (strings, numbers).

❌ Avoid or be cautious when...
Your data is deeply nested or very hierarchical. In these cases, TOON may not offer savings and might become less readable.

Your arrays are irregular (items don’t share the same fields). TOON’s tabular model works best with uniform data.

You’re using JSON for storage, interchange, or APIs where tooling expects standard JSON. (Keep JSON there, and only convert to TOON at prompt time).

The cost/benefit is negligible (e.g., a tiny payload where token savings are minimal).

# Final Verdict
If you’re still feeding raw JSON into your LLM prompts (especially with bulk data), you’re leaving money and efficiency on the table. You should adopt a format like TOON for the “feed to model” part, while keeping JSON for your backend.

That simple separation gives you much better token-efficiency, reduces cost, and lets you include more signal in the same budget.