# TOON (Token-Oriented Object Notation)
Medium Article : [link](https://medium.com/@axithchoudhary18/the-hidden-cost-of-json-in-llm-workflows-and-how-toon-solves-it-0c09a92e9556)

A Python library that optimizes JSON data for Large Language Model (LLM) prompts by reducing token usage by up to 43% for uniform, flat data structures.
## Why TOON?
When working with LLMs, every token counts. Tokens directly impact:
- **Cost**: You pay per token for both input and output
- **Context limits**: Limited space for your prompts and responses
- **Latency**: More tokens = slower processing
JSON is great for APIs and storage, but it's inefficient for LLM prompts due to repetitive field names, excessive punctuation, and verbose syntax.
TOON solves this by using a tabular format that declares field names once and then lists values in rows.
## Performance
Based on real-world testing with Gemini 2.5 Pro:
<table style="border-collapse: collapse; width: 100%; max-width: 850px;">
  <caption style="caption-side: bottom; text-align: left; font-size: 0.9em; color: #555;">
    Token counts measured using <code>count_tokens_gemini()</code> before and after TOON encoding.
  </caption>
  <thead>
    <tr>
      <th style="border: 1px solid #ddd; padding: 8px; text-align: left; background:#f6f8fa;">Data Type</th>
      <th style="border: 1px solid #ddd; padding: 8px; text-align: right; background:#f6f8fa;">Before Encoding (JSON Tokens)</th>
      <th style="border: 1px solid #ddd; padding: 8px; text-align: right; background:#f6f8fa;">After Encoding (TOON Tokens)</th>
      <th style="border: 1px solid #ddd; padding: 8px; text-align: right; background:#f6f8fa;">Token Reduction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="border: 1px solid #eee; padding: 8px;">Simple flat data</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">81</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">55</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right; font-weight: 600;">32.10%</td>
    </tr>
    <tr>
      <td style="border: 1px solid #eee; padding: 8px;">Bigger JSON (10 nested objects)</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">401</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">224</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right; font-weight: 600;">44.14%</td>
    </tr>
    <tr>
      <td style="border: 1px solid #eee; padding: 8px;">Complex nested data</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">558</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right;">667</td>
      <td style="border: 1px solid #eee; padding: 8px; text-align: right; font-weight: 600;">-19.53%</td>
    </tr>
  </tbody>
</table>

**Key insight**: TOON excels with uniform, flat data structures but offers minimal benefit for deeply nested or irregular data.
## Installation
```bash
pip install python-toon
```
## Quick Start
### Basic Usage
```python
from toon import encode
import json
# Your typical JSON data
users = [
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
# Convert to TOON format
toon_data = encode(users)
print(toon_data)
```
**Output:**
```
[2,]{id,name,age,email,city}:
1,John Doe,28,john.doe@example.com,New York
2,Jane Smith,32,jane.smith@example.com,Los Angeles
```
### Using with LLM Prompts
```python
from toon import encode
# Your database query returns JSON
user_data = database.query("SELECT * FROM users LIMIT 100")
# Convert to TOON before building your prompt
toon_data = encode(user_data)
# Build your LLM prompt
prompt = f"""
Here is the user context:
{toon_data}
Based on this information, answer the following question: {user_question}
"""
# Send to your LLM
response = llm.generate(prompt)
```
## When to Use TOON
### Use TOON when you have:
- Uniform data structures (all records share the same fields)
- Flat or mostly flat data
- Many records of the same type
- Database query results, user lists, product catalogs
- Tight token budgets
### Stick with JSON when you have:
- Deeply nested structures with multiple levels
- Irregular data where items have different fields
- Complex hierarchical data
- Small datasets where optimization doesn't matter
- APIs or storage that require standard JSON
## Real-World Example: RAG System
```python
from toon import encode
from openai import OpenAI
client = OpenAI()
# Retrieve relevant documents from vector store
documents = vector_store.similarity_search(query, k=50)
# Convert to TOON to save tokens
context = encode([{
"title": doc.title,
"content": doc.content,
"relevance": doc.score
} for doc in documents])
# Build prompt with more context in fewer tokens
response = client.chat.completions.create(
model="gpt-4",
messages=[{
"role": "user",
"content": f"Context:\n{context}\n\nQuestion: {user_query}"
}]
)
```
## Token Counting Example
```python
from toon import encode
import tiktoken
# Sample data
data = [{"id": i, "name": f"User {i}", "email": f"user{i}@example.com"}
for i in range(100)]
# Count tokens for JSON
json_str = str(data)
encoding = tiktoken.encoding_for_model("gpt-4")
json_tokens = len(encoding.encode(json_str))
# Count tokens for TOON
toon_str = encode(data)
toon_tokens = len(encoding.encode(toon_str))
print(f"JSON: {json_tokens} tokens")
print(f"TOON: {toon_tokens} tokens")
print(f"Savings: {((json_tokens - toon_tokens) / json_tokens * 100):.1f}%")
```
## Best Practices
1. **Keep JSON for storage and APIs** - Don't change your backend systems
2. **Convert at prompt time** - Add TOON encoding right before building LLM prompts
3. **Test your data** - Run token counts on your actual data to verify savings
4. **Know your data structure** - Use TOON for tabular data, JSON for complex nested structures
5. **Monitor your savings** - Track token usage before and after to measure impact
## How It Works
TOON reduces tokens by:
- Declaring field names once instead of repeating them
- Minimizing punctuation (fewer braces, quotes, commas)
- Using a row-based format similar to CSV but LLM-friendly
- Maintaining readability while optimizing for token efficiency
Traditional JSON repeats structure with every record:
```json
[{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
```
TOON declares structure once:
```
[2,]{id,name}: 1,Alice 2,Bob
```

## Learn More
For a detailed explanation of why TOON matters and the performance testing methodology, check out the [full article] <link>.

## Credits
TOON is designed specifically for optimizing structured data in LLM prompts. It's not a replacement for JSON in general use, but a specialized tool for a specific problem: reducing token costs when feeding data to language models.