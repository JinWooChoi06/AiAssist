# AiAssist - Basic AI Coding Assistant
AI Coding Agent specifically for Python built with Python and Gemini API

## 📦 **Tech Stack**
- ```Python```
- ```google.genai library```
- ```gemini-2.0-flash-001```

## 💻 **Features** (WIP)
Here's what you can do with AiAssist
- **Get file content**: Read, comprehend and summarize text and .py files
- **Get files info**: Explore directories and get file sizes
- **Run python files**: Execute python files and return the results
- **Write to files (WIP)**: The agent can plan how it *would* write and create files but does not have the permissions to actually do those things as of now

## 📜 **The Process**
Planning & Design
- Decided on the core capabilities for a Python-focused AI coding agent: reading files, exploring directories, executing code, and planning file edits
- Chose Python for comfortability and Gemini API for AI reasoning

Environment Setup
- Installed google.genai library and accessed the gemini-2.0-flash-001 model
- Used a Python virtual environment

Implementation
- Built file exploration and content reading features first to let the agent understand codebases.
- Added Python code execution
- Started planning file writing as a WIP feature for future versions.

Testing & Iteration
- Made a mock directory with files to ensure behavior

Next Steps
- Enable full file writing/modification.
- Allow for user and AI loop instead of it being only able to handle single-shot tasks

## 💡 **Acknowledgements / Credit**
This project was inspired by https://www.freecodecamp.org/news/build-an-ai-coding-agent-with-python-and-gemini/  
Portions of the setup and workflow follow their tutorial for AI coding assistants

