# PriceTool AI — Your First Tool-Using AI

A minimal Python assistant that uses a real language model to request a local product-price lookup. The application executes the function and returns its result to the model. The catalog contains fictional demo prices in INR, not live retail prices. No custom model is trained.

## Setup (Python 3.10+)

```bash
python -m venv .venv
```
Activate it: Windows PowerShell: `.venv\Scripts\Activate.ps1`; macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
```
Copy `.env.example` to `.env` and enter your own OpenAI API key from https://platform.openai.com/api-keys. API billing is separate from ChatGPT subscriptions. Never commit `.env`. The default model is `gpt-4.1-mini`; change `OPENAI_MODEL` if necessary to a Responses API model with function calling.

```bash
python app.py
```

## Tool-use loop, step by step

1. **User input:** The user asks a natural-language question, such as “How much is a keyboard?”
2. **Tool registration:** Python sends the prompt, instructions and JSON schema for `get_product_price` to the model. The schema specifies the function name and required string argument.
3. **Model decision:** The model decides whether to request the function. It returns a structured function call with arguments and a call ID, rather than executing Python itself.
4. **Local execution:** Python checks the function name, parses the arguments and invokes `get_product_price`. This reads `products.json` and returns a price or a not-found error.
5. **Return tool output:** Python appends the model's output and a `function_call_output` containing the matching call ID and serialized result to the conversation history.
6. **Final answer:** The model reads the result and generates a natural-language response. If another call is needed, the loop repeats, with a maximum of five model requests to avoid an infinite loop.

```mermaid
flowchart TD
 A[User question] --> B[AI model with tool schema]
 B --> C{Function requested?}
 C -->|Yes| D[Python validates and executes lookup]
 D --> E[Read products.json]
 E --> F[Return result with call ID]
 F --> B
 C -->|No| G[Final answer]
```

## Example output (illustrative, not a recorded API run)

```text
Ask a product price question: How much is a keyboard?
Tool requested: get_product_price {"product_name":"keyboard"}
Tool result: {"product_name": "keyboard", "price": 1499, "currency": "INR"}
AI: The keyboard costs ₹1,499.
```

## Tests

```bash
python -m unittest -v
```

Tests cover local lookup, missing products, the tool-call loop with mocked API responses, and a response without a tool call. The tests do not use API credits. Live API execution requires your key and has not been verified in the creation environment.

## Publish on GitHub

Create an empty repository at https://github.com/new named `price-tool-ai`. Run these commands in this project directory (replace YOUR_USERNAME):

```bash
 git init
 git add .
 git commit -m "Build first tool-using AI assistant"
 git branch -M main
 git remote add origin https://github.com/YOUR_USERNAME/price-tool-ai.git
 git push -u origin main
```

Verify the README appears on GitHub and run the live script before submitting the repository URL for the quest.

Reference: https://developers.openai.com/api/docs/guides/function-calling
