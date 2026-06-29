# AI Agent 

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Gemini](https://img.shields.io/badge/Gemini-2.5--flash-orange.svg)
![Status](https://img.shields.io/badge/status-learning%20project-yellow.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A lightweight Python AI agent built with Google's Gemini API that can
**call functions, use tools, and complete tasks**
like a basic coding assistant.

------------------------------------------------------------------------

## 🚀 Features

-   Uses Gemini (`gemini-2.5-flash`) with tool/function calling
-   Supports multi-step agent loops (not just single responses)
-   Can:
    -   Read files
    -   List directories
    -   Write files
    -   Execute Python files
-   Clean tool execution layer via `call_function.py`
-   Verbose mode for debugging agent decisions
-   Robust handling of tool responses and validation

------------------------------------------------------------------------

## 🧠 How It Works

The agent runs in a loop:

1.  User gives a prompt
2.  Gemini decides whether to call a tool
3.  Tool executes locally (filesystem / python runner)
4.  Result is fed back into the conversation
5.  Loop continues until a final answer is produced

This creates a simple **agentic workflow**:

User → Model → Tool → Result → Model → ... → Final Answer

------------------------------------------------------------------------

## 🛠️ Available Tools

| Tool              | Description                          |
|------------------|--------------------------------------|
| get_files_info    | Lists files in a directory           |
| get_file_content  | Reads a file                        |
| write_file        | Writes content to a file             |
| run_python_file   | Executes a Python file               |
------------------------------------------------------------------------

## 📦 Installation

``` bash
git clone https://github.com/your-username/ai-agent-python.git
cd ai-agent-python
uv sync
```

------------------------------------------------------------------------

## 🔐 Environment Setup

Create a `.env` file:

    GEMINI_API_KEY=your_api_key_here

------------------------------------------------------------------------

## ▶️ Usage

Run the agent:

``` bash
uv run main.py "your task here"
```

Example:

``` bash
uv run main.py "Fix the bug in calculator so 3 + 7 * 2 equals 17"
```

Verbose mode:

``` bash
uv run main.py "run tests.py" --verbose
```

------------------------------------------------------------------------

## 🧪 Example Behavior

Calling function: get_files_info\
Calling function: get_file_content\
Calling function: run_python_file\
-\> Ran 9 tests in 0.000s OK

------------------------------------------------------------------------

## ⚙️ Project Structure

    .
    ├── main.py
    ├── call_function.py
    ├── prompts.py
    ├── functions/
    │   ├── get_files_info.py
    │   ├── get_file_content.py
    │   ├── write_file.py
    │   └── run_python_file.py
    ├── calculator/
    │   └── pkg/
    │       └── calculator.py
    └── README.md

------------------------------------------------------------------------

## 🧹 Notes

-   No fallback system
-   Pure Gemini tool-calling agent
-   Built for learning how AI agents work

------------------------------------------------------------------------

## 🧩 Future Ideas

-   Memory system
-   Web search tool
-   Multi-agent collaboration
-   Streaming responses

------------------------------------------------------------------------

## 📜 License

MIT
