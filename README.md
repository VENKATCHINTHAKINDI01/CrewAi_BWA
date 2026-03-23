# CrewAI Tech Blog Generator

An automated AI-powered workflow that researches a given topic on YouTube and generates a comprehensive, well-structured blog post using CrewAI.

## ✨ Features
- **Automated YouTube Research**: Uses `YoutubeChannelSearchTool` to scan a specific YouTube channel for highly relevant videos on the provided topic.
- **Multi-Agent Collaboration**: Leverages a robust two-agent architecture (Researcher & Writer) working sequentially to transform video content into an article.
- **RAG & Context Awareness**: Generates contextually accurate outputs using Retrieval-Augmented Generation mapped to transcript data from YouTube.
- **File Output**: Automatically saves the final drafted blog post to `blog_post.md`.

## 🏗️ Architecture Design
The workflow is built into four modular parts:

1. **`tools.py`**: Connects to the YouTube channel using `crewai_tools`. By default, it retrieves content from a specified YouTube channel.
2. **`agents.py`**: Defines two tailored agents:
   - **Senior Blog Content Researcher**: Specializes in evaluating and extracting relevant YouTube video transcripts.
   - **Senior Blog Content Writer**: Specializes in crafting engaging, well-formatted blog posts using the researcher's extracted data.
3. **`tasks.py`**: Outlines the explicit instructions and expected outputs:
   - **Research Task**: Identify and understand video content related to the user's topic.
   - **Writing Task**: Take the final research and write out a beautiful blog post (saves to `blog_post.md`).
4. **`crew.py`**: The main execution engine. It groups the agents and tasks into a Crew and processes them sequentially with memory and caching enabled.

## 🚀 Setup & Installation

### 1. Prerequisites
- Python 3.10+
- A valid [OpenAI API Key](https://platform.openai.com/api-keys)

### 2. Environment Setup
Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On macOS/Linux
# .\venv\Scripts\activate  # On Windows
```

Install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
You must set up your OpenAI API key in order for the language models and embeddings to work properly. 

Create a `.env` file in the root directory:
```env
OPENAI_API_KEY="your-openai-api-key-here"
```

## 🎮 Usage

You can launch the AI crew by running the main executable script:

```bash
python crew.py
```

By default, the script kicks off with the topic: `"AI VS ML VS DL VS Data Science"`. 
To change the topic, modify the inputs in the `crew.py` file:
```python
result = crew.kickoff(inputs={"topic": "Your Custom Topic Here"})
```

Once execution is complete, you will find your newly generated post saved in `blog_post.md` in the project root.

## 🛠️ Stack
- **Framework:** [CrewAI](https://crewai.com/)
- **LLM:** OpenAI GPT-4o (`gpt-4o`)
- **Tools:** CrewAI Tools (`YoutubeChannelSearchTool`)
- **Vector DB:** ChromaDB (Under the hood for RAG)
