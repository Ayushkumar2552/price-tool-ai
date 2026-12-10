
# PriceTool AI

An LLM-powered product price assistant that demonstrates real-world AI function calling using Python, Groq API, GPT-OSS 20B, and a local JSON database.

## Project Overview

PriceTool AI demonstrates how Large Language Models (LLMs) can interact with external tools and retrieve structured information instead of relying entirely on their internal knowledge.

The application accepts a natural language query, allows the LLM to request a Python function, retrieves the relevant product price from a local JSON database, and generates a contextual response using the retrieved information.

This project was developed as part of the "Your First Tool-Using AI" learning quest.

## Features

- Natural language query processing
- Real LLM integration using Groq API
- Structured AI function calling
- Local JSON database integration
- Dynamic product price retrieval
- Case-insensitive product search
- Unknown product handling
- Secure API key management
- Automated unit testing
- Bounded function-calling loop

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Groq API | LLM inference |
| GPT-OSS 20B | Language model |
| OpenAI Python SDK | API communication |
| JSON | Local product database |
| Python-dotenv | Environment variable management |
| Unittest | Automated testing |

## System Architecture

```mermaid
flowchart TD
    A[User Query] --> B[Groq LLM]
    B --> C{Function Call Required?}
    C -->|Yes| D[Python Function]
    D --> E[Local JSON Database]
    E --> F[Return Product Information]
    F --> B
    C -->|No| G[Final AI Response]
```

## How Function Calling Works

1. The user enters a natural language question.
2. The application sends the question and available function definitions to the LLM.
3. The model identifies whether an external function is required.
4. The model generates a structured function call containing the product name.
5. Python executes the requested function.
6. The function retrieves the product price from the local JSON database.
7. The retrieved information is returned to the LLM.
8. The LLM generates a final response using the retrieved information.

The model does not directly execute Python code. The application manages function execution and returns the results to the model.

## Project Structure

```text
price-tool-ai/
├── app.py
├── products.json
├── requirements.txt
├── test_app.py
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ayushkumar2552/price-tool-ai.git
cd price-tool-ai
```

Alternatively, download the repository as a ZIP file and extract it.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the API Key

Create a Groq API key from:

https://console.groq.com/keys

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_groq_api_key_here
OPENAI_MODEL=openai/gpt-oss-20b
```

The application uses the OpenAI Python SDK with Groq's compatible API endpoint.

Never upload your actual API key to GitHub.

### 5. Run the Application

```bash
python app.py
```

## Example Execution

The following is an illustrative example of the application's output:

```text
Ask a product price question: What is the price of a keyboard?

Tool requested: get_product_price {"product_name":"keyboard"}

Tool result: {"product_name":"keyboard","price":1499,"currency":"INR"}

AI: The keyboard costs ₹1,499.
```

## Sample Product Database

| Product | Price (INR) |
|---|---:|
| Keyboard | ₹1,499 |
| Mouse | ₹599 |
| Monitor | ₹12,999 |
| Headphones | ₹1,999 |
| Webcam | ₹2,499 |

## Automated Testing

Run the unit tests using:

```bash
python -m unittest -v
```

The tests cover:

- Successful product retrieval
- Unknown product handling
- Function-calling workflow
- Responses that do not require function execution

The tests use mocked API responses where necessary and do not consume API credits.

## Key Learning Outcomes

Through this project, I explored:

- LLM function-calling architecture
- External tool integration with language models
- Structured JSON schema definitions
- API-based LLM inference
- Dynamic data retrieval
- AI tool execution workflows
- Secure credential management
- Automated testing of AI applications

## Limitations

- The product catalog contains fictional demonstration prices.
- Prices are retrieved from a local database rather than live e-commerce platforms.
- Internet connectivity and a valid Groq API key are required for live AI inference.
- API usage is subject to provider limits.

## Future Enhancements

- Real-time product price retrieval through external APIs
- PostgreSQL or Supabase database integration
- Multiple tool support
- Conversational memory
- Streamlit-based user interface
- Product comparison and recommendation system
- Cloud deployment

## Important Note

This project is not a newly trained or fine-tuned AI model. It uses an existing Large Language Model and demonstrates how function calling enables AI systems to interact with external tools and structured data sources.

## Author

**Ayush Kumar**

- GitHub: https://github.com/Ayushkumar2552
- LinkedIn: https://www.linkedin.com/in/ayushkumar2552

---

Built to explore the transition from traditional conversational AI to tool-enabled AI systems.
