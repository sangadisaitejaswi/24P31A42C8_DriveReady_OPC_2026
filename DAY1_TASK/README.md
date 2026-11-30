
# Day 1 Task - Agentic AI

## Overview
This project demonstrates a basic Agentic AI application using a Large Language Model (LLM). It creates an AI assistant for **Sweet Crumbs Home Bakery** that answers customer questions based on predefined instructions.

## Objectives
- Connect to the Groq LLM using LangChain.
- Configure an LLM with system instructions.
- Create a bakery customer-support assistant.
- Generate responses using user questions.
- Explore a Prompt Guard model for checking user prompts.

## Technologies Used
- Python
- Google Colab
- LangChain
- Groq API
- LLM - `openai/gpt-oss-120b`
- Prompt Guard - `meta-llama/llama-prompt-guard-2-22m`

## Installation
Install the required package:

```bash
pip install langchain_groq
```

## API Key Configuration
1. Create a Groq API key.
2. Open Google Colab.
3. Select the Secrets option from the left sidebar.
4. Add a secret named `GROQ_API_KEY`.
5. Use the API key to connect to the Groq model.

## Project Workflow
1. Import the `ChatGroq` library.
2. Configure the Groq API key.
3. Initialize the LLM with the selected model.
4. Define the system prompt for Sweet Crumbs Home Bakery.
5. Create an `ask()` function to receive customer questions.
6. Generate responses using the LLM.
7. Explore the Prompt Guard model with a sample prompt.

## Bakery Assistant Instructions
The AI assistant follows these rules:

- The bakery prepares cakes based on orders.
- Orders require 24 hours' notice.
- All cakes have eggless versions.
- The assistant should never promise delivery times.
- If information is unknown, it should clearly say so.
- Responses should be polite and under 60 words.

## Sample Question
**Input:**
Can I get my order tomorrow?

**Expected behavior:**
The assistant responds according to the bakery's 24-hour advance-order policy and does not promise a delivery time.

## How to Run
1. Open the notebook in Google Colab.
2. Install the required package.
3. Configure the Groq API key in Colab Secrets.
4. Execute the cells one by one.
5. Ask questions to test the bakery assistant.

## Conclusion
This task demonstrates how to build a basic AI-powered customer-support assistant using LangChain and Groq. It also introduces the use of a Prompt Guard model for prompt safety exploration.
