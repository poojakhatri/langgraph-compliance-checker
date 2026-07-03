# Automated Compliance Checker (LangGraph + Ollama + ChromaDB)

An Agentic AI prototype that validates internal company policies against newly introduced regulations using **LangGraph**, **Ollama**, **ChromaDB**, and **LangSmith**.

This project was developed as part of an Agentic AI compliance assignment.

---

# Problem Statement

Organizations often have existing internal policies that may become non-compliant when new regulations are introduced.

The objective of this project is to:

- Store company policies in a Vector Database
- Retrieve relevant policies for a regulation
- Evaluate compliance using an LLM
- Return a structured audit response
- Trace the entire execution using LangSmith

---

# Architecture

```text
             Regulation
                 │
                 ▼

        ┌──────────────────┐
        │ Retriever Agent  │
        │   (ChromaDB)     │
        └──────────────────┘
                 │
                 ▼

       Relevant Policies

                 │
                 ▼

       ┌─────────────────┐
       │ Auditor Agent   │
       │  Ollama LLM     │
       └─────────────────┘
                 │

                 ▼

      Structured Compliance JSON

                 │

                 ▼

          LangSmith Tracing
```

---

# Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Ollama |
| Model | llama3.2 |
| Embeddings | nomic-embed-text |
| Agent Framework | LangGraph |
| Vector Database | ChromaDB |
| Orchestration | LangChain |
| Validation | Pydantic |
| Observability | LangSmith |
| Testing | Pytest |

---

# Project Structure

```text
compliance_checker/

├── app/
│
├── agents/
│   ├── retriever.py
│   └── auditor.py
│
├── data/
│   ├── policies.py
│   └── regulations.py
│
├── graph/
│   └── compliance_graph.py
│
├── llm/
│   └── ollama_model.py
│
├── schemas/
│   └── response_schema.py
│
├── vectorstore/
│   └── chroma_store.py
│
├── tests/
│   ├── test_vectorstore.py
│   ├── test_retriever.py
│   ├── test_auditor.py
│   └── test_graph.py
│
├── main.py
│
├── requirements.txt
│
├── pytest.ini
│
└── README.md
```

---

# Features

✔ Chroma Vector Store

✔ Semantic Search

✔ LangGraph Workflow

✔ Ollama Integration

✔ Structured JSON Response

✔ LangSmith Tracing

✔ Unit Testing

✔ Open Source Stack

---

# Assignment Requirements Mapping

| Requirement | Implementation |
|-------------|----------------|
| Vector Setup | ChromaDB |
| Agentic Workflow | LangGraph |
| Retrieval Step | Retriever Agent |
| Auditor Step | Ollama |
| JSON Output | Pydantic |
| Observability | LangSmith |
| Testing | Pytest |

---

# Installation

Clone repository

```bash
git clone <repo-url>

cd compliance_checker
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Mac/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama

https://ollama.com/

Verify installation

```bash
ollama --version
```

Pull model

```bash
ollama pull llama3.2
```

Pull embedding model

```bash
ollama pull nomic-embed-text
```

Verify

```bash
ollama list
```

Expected output

```text
llama3.2

nomic-embed-text
```

---

# LangSmith Setup

Create `.env`

```text
LANGCHAIN_TRACING_V2=true

LANGCHAIN_API_KEY=xxxxxxxx

LANGCHAIN_PROJECT=compliance-checker
```

LangSmith Dashboard

https://smith.langchain.com

---

# Running Project

Run application

```bash
python -m app.main
```

or

```bash
python app/main.py
```

---

# Execution Flow

```text
START

↓

Regulation Input

↓

Retriever Agent

↓

ChromaDB Search

↓

Relevant Policies

↓

Auditor Agent

↓

Ollama LLM

↓

Compliance Evaluation

↓

JSON Output

↓

LangSmith Trace

↓

END
```

---

# Sample Regulation

```text
REG_2026_PR_COMPLIANCE

All external public communications,
social media updates,
or technical publications
regarding active company projects
must receive explicit documented
pre-approval from the PR Compliance Committee.
```

---

# Sample Output

```json
{
  "target_regulation":"REG_2026_PR_COMPLIANCE",

  "conflict_detected":true,

  "conflicting_policies":[
      {
         "policy_id":"policy_001",

         "reason":"Policy allows public communication without PR approval."
      }
  ],

  "recommended_action":
  "Update policy_001 to require documented PR approval.",

  "trace_id":
  "3fda51a2-f2c7-4fd4-b1e1-01ab39e7d991"
}
```

---

# Running Tests

Execute all tests

```bash
pytest -v
```

Expected

```text
test_vectorstore.py PASSED

test_retriever.py PASSED

test_auditor.py PASSED

test_graph.py PASSED
```

---

# LangGraph Workflow

```text
Retrieve Node
      │

      ▼

Auditor Node

      │

      ▼

Finish
```

Implemented using:

```python
builder.add_node()

builder.add_edge()

builder.set_entry_point()

builder.compile()
```

---

# Observability

This project integrates LangSmith for execution tracing.

Captured traces include:

- Graph execution
- Retriever execution
- Chroma retrieval
- Ollama calls
- Latency metrics
- Inputs
- Outputs

Dashboard:

https://smith.langchain.com/

---

# Future Improvements

- Multi-Regulation Support

- LangFuse Integration

- Policy Upload API

- FastAPI Endpoint

- Persistent Chroma Storage

- Streaming Responses

- Human-in-the-loop Approval

- Multi-Agent Architecture

---

# Testing Coverage

Current test coverage includes:

✔ Retriever

✔ Vector Search

✔ Auditor

✔ LangGraph Workflow

---

# Author

Pooja Khatri

Python Developer | GenAI Engineer

Tech Stack:

Python • LangChain • LangGraph • Ollama • ChromaDB • LangSmith • FastAPI • AWS
