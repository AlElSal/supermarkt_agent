# AI-Assisted System Development

## Role of AI in This Project

Artificial Intelligence is used as a **development support tool**, not as an autonomous decision-maker.

The AI assists with:
- translating problem requirements into structured system components,
- generating boilerplate code following strict design constraints,
- ensuring consistency across documentation, API contracts, and implementation,
- supporting architectural decisions under explicit human guidance.

All functional decisions and scope boundaries are defined by the human author.

---

## Prompt-Based Development Workflow

The system is developed using a **structured, prompt-driven workflow**.

Development is guided by multiple clearly separated prompts, each with a specific responsibility, including:
- problem definition,
- system architecture,
- API contract,
- backend implementation,
- frontend implementation,
- DevOps and reproducibility.

This separation allows individual prompts to be modified or replaced without affecting the entire system.

---

## AGENTS.md as a Control Mechanism

An `AGENTS.md` file defines **binding rules** for AI-generated code and documentation.

These rules include:
- prohibiting overengineering and speculative features,
- enforcing simplicity and readability (KISS, YAGNI, DRY),
- requiring explicit clarification in case of ambiguity,
- allowing demo data providers to ensure reproducibility.

All AI-generated outputs must comply with the constraints defined in `AGENTS.md`.

---

## Use of Model Context Protocol (MCP)

The project conceptually follows the principles of the **Model Context Protocol (MCP)**:

- responsibilities are clearly separated between system instructions, task-specific prompts, and execution context,
- tools and data sources are treated as explicit, interchangeable components,
- prompts act as structured context boundaries for the AI system.

A full MCP server implementation is **not required** for this project.  
The focus is on applying MCP principles to ensure clarity, modularity, and controlled AI behavior.

---

## Human-in-the-Loop Principle

All AI-assisted outputs are:
- reviewed,
- adjusted,
- and approved by the human author.

Critical decisions such as:
- feature scope,
- supported supermarkets,
- pricing logic,
- and substitute handling

remain under explicit human control.

---

## Outcome

This approach ensures that AI is used transparently, responsibly, and reproducibly, while maintaining full control over system behavior and evaluation-relevant decisions.
