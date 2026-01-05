# Dream Analysis API

## Overview
This project provides an API to analyze dreams using the OpenAI GPT-3.5 model. It takes a dream description and a set of questions answered by the dreamer as inputs. It returns a comprehensive analysis of the dream, including symbols, themes, emotional elements, and practical advice.

---

## Table of Contents
1. [Features](#features)
2. [Installation](#installation)
3. [Usage](#usage)
4. [Code Structure](#code-structure)

---

## Features

- **Dream Interpretation**: Interpretation of the dream based on its description and the dreamer's answers to a set of questions.
  
- **Questions Generation**: Generation of a list of questions based on the dream description for further clarification and detailed analysis.

---

## Installation

1. Setup Virtual Environment
  
2. Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```
    
3. Add your OpenAI API keys to `openai_key_list` in `openai_bot_console.py`.

---

## Usage

1. Start the Flask application:
    ```bash
    python app.py
    ```

2. Navigate to `http://127.0.0.1:5000/` in your web browser and follow the instructions on the page to input your dream and get an analysis.

---

## Code Structure

1. **Flask API (`app.py`)**: Contains all the Flask API routes.
    - `/`: Renders the index.html
    - `/get_questions`: Returns questions generated based on the dream description.
    - `/analyze_dream`: Returns the dream analysis.

2. **GPT-3.5 Interactions (`openai_bot_console.py`)**: Houses functions that interact with the GPT-3.5 model.
    - `chatgpt_response()`: Calls the GPT-3.5 model and gets a response.
    - `analyze_dream()`: Analyzes a dream description and returns its interpretation.
    - `generate_questions()`: Generates a set of questions based on the dream description.

---

For more details on each function and how the code works, please refer to inline comments within the codebase.

# Dream Analyzer – AI-Powered Web Application

An AI-driven web application that analyzes dreams using Large Language Models (LLMs).
Built with Flask, OpenAI API, and a dynamic human-in-the-loop interaction flow.

## Features
- Context-aware question generation
- Multi-step LLM reasoning
- Structured dream analysis
- Flask-based REST API
- Simple interactive frontend

## Tech Stack
- Python
- Flask
- OpenAI GPT-3.5 Turbo
- HTML / JavaScript / jQuery
- dotenv for environment management

## Architecture
Client → Flask API → OpenAI LLM → Structured Response → Client UI

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/dream-analyzer.git
cd dream-analyzer
