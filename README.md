# 🔍 Deep Search — Multi-Agent AI Research System

An autonomous, multi-agent research system that transforms complex research questions into structured, evidence-based reports using **OpenAI Agents SDK, Ollama, and asynchronous Python**.

The system orchestrates specialized AI agents to plan research, search the web, synthesize findings, evaluate report quality, and iteratively improve the final output.

## 🎯 Project Overview

Traditional LLM applications often rely on a single model call, which can lead to outdated information, incomplete answers, and unsupported claims.

Deep Search addresses these limitations by decomposing complex research tasks into specialized stages, combining LLM reasoning with deterministic code-based orchestration.

The system runs with local LLMs through Ollama, reducing dependency on paid LLM APIs.

## ✨ Key Features

- **Multi-Agent Architecture:** Specialized agents with clearly defined responsibilities.
- **Automated Research Planning:** Decomposes complex questions into targeted search queries.
- **Real-Time Web Search:** Retrieves information from online sources.
- **Parallel Research Execution:** Executes independent search tasks concurrently using `asyncio`.
- **Structured Outputs:** Uses Pydantic models for validated, machine-readable outputs.
- **Automated Report Generation:** Produces organized Markdown reports with source references.
- **Evaluator-Optimizer Loop:** Reviews and iteratively improves research reports.
- **Local LLM Integration:** Supports Ollama through an OpenAI-compatible API.
- **Modular Architecture:** Designed for maintainability and extensibility.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Research Query] --> B[Planner Agent]
    B --> C[Structured Search Plan]

    C --> D1[Search Task 1]
    C --> D2[Search Task 2]
    C --> D3[Search Task 3]

    D1 --> E[Aggregated Research Findings]
    D2 --> E
    D3 --> E

    E --> F[Writer Agent]
    F --> G[Evaluator Agent]

    G --> H{Quality Check}

    H -->|Approved| I[Final Research Report]
    H -->|Revision Required| J{Revision Limit Reached?}

    J -->|No| F
    J -->|Yes| K[Report with Evaluation Status]
```

## 🤖 Agent Responsibilities

| Agent | Responsibility | Output |
|---|---|---|
| Planner Agent | Decomposes research questions into targeted search queries | Structured search plan |
| Search Agent | Retrieves and summarizes relevant web search results | Research findings |
| Writer Agent | Synthesizes findings into a comprehensive report | Structured Markdown report |
| Evaluator Agent | Assesses report quality and provides actionable feedback | Evaluation score and feedback |

The **Research Manager** coordinates the entire workflow using code-based orchestration, controlling execution order, concurrency, and revision limits.

## 🧠 Engineering Patterns

| Pattern | Implementation |
|---|---|
| Code-Based Orchestration | Centralized workflow management |
| Sequential Chaining | Planning, searching, writing, and evaluation |
| Parallel Execution | Concurrent research tasks using `asyncio.gather()` |
| Structured Outputs | Schema-based communication using Pydantic |
| Tool Calling | Custom web search function tools |
| Evaluator-Optimizer | Iterative report generation and refinement |
| Separation of Concerns | Independent agents, tools, and orchestration layers |
| Bounded Iteration | Maximum revision limit to prevent infinite loops |

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenAI Agents SDK | Agent development and orchestration |
| Ollama | Local LLM inference |
| OpenAI Python SDK | OpenAI-compatible model integration |
| Pydantic | Structured outputs and data validation |
| Asyncio | Asynchronous and concurrent execution |
| DDGS | Web search integration |
| Python-dotenv | Environment configuration |
| Markdown | Research report formatting |

## 📁 Project Structure

```text
Deep-Search-MultiAgents/
│
├── research_agents/
│   ├── __init__.py
│   ├── planner_agent.py
│   ├── search_agent.py
│   ├── writer_agent.py
│   └── evaluator_agent.py
│
├── tools/
│   ├── __init__.py
│   └── web_search.py
│
├── config.py
├── research_manager.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- Ollama installed and running
- A local LLM supporting tool calling and structured outputs
- Internet connection for web research

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Deep-Search-MultiAgents
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download a Local Model

For example:

```bash
ollama pull qwen3:8b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=qwen3:8b
```

The model can be replaced with another compatible Ollama model depending on hardware capabilities and research requirements.

### 6. Run the Application

```bash
python main.py
```

## 💡 Example Usage

Enter a research question:

```text
What are the advantages and limitations of modern AI agent frameworks?
```

The system will:

1. Analyze the research question.
2. Generate multiple targeted search queries.
3. Execute independent research tasks concurrently.
4. Aggregate relevant information and source references.
5. Generate a structured research report.
6. Evaluate and refine the report.
7. Save the final output as `report.md`.

## 📊 Structured Research Output

Each generated report contains:

- Research title
- Executive summary
- Detailed Markdown report
- Source URLs
- Suggested follow-up research questions

The evaluation stage additionally provides a quality score, approval status, and improvement feedback.

## ⚙️ Design Decisions

### Why Multi-Agent Architecture?

Specialized agents provide modularity, focused instructions, independent responsibilities, and easier testing compared with a single general-purpose agent.

### Why Code-Based Orchestration?

The research workflow follows a predictable sequence. Managing this sequence through Python provides greater control over execution, resource consumption, and termination conditions.

### Why Local LLMs?

Ollama enables local inference, model flexibility, and reduced dependency on external LLM providers. Web search still requires external network access.

### Why an Evaluator-Optimizer Loop?

A single generation step may produce incomplete or inconsistent results. An evaluation stage provides a feedback mechanism for improving report quality within a bounded number of revisions.

## ⚠️ Current Limitations

- Research currently relies primarily on web search snippets rather than full-page content.
- Research quality depends on the selected LLM and available search results.
- Source attribution does not guarantee factual accuracy.
- Evaluation scores are generated by an LLM rather than an independent factual verification system.
- Local inference performance depends on available hardware.
- Web search providers may impose rate limits or experience temporary failures.
 

## 🎓 Learning Objectives

This project demonstrates practical AI engineering concepts, including:

- Agentic AI system design
- Multi-agent orchestration
- Local LLM integration
- Function calling and tool development
- Structured LLM outputs
- Asynchronous programming
- Automated evaluation and iterative refinement
- Modular software architecture

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to open an issue or submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

**Deep Search — Turning complex questions into structured research through intelligent agent collaboration.**