# AGENTS.md

## Purpose of This File

This document defines **strict development instructions** for AI coding agents working on this project.  
Follow these rules literally. Do not infer additional features or scope.

The goal is a **minimal, correct, reproducible system**.

---

## Environment Setup

- Python environment management: `uv add`
- Assume a clean environment.
- Do not introduce alternative tooling unless explicitly required.

---

## Coding Principles (Non-Negotiable)

Build **only what is required** to satisfy the project goals.

### Core Rules
- Do **not** overengineer.
- Do **not** add speculative features.
- Do **not** optimize prematurely.
- No shortcuts, no hacks, no cheating.

### Design Philosophy
- Simple > clever  
- Explicit > implicit  
- Readability > abstraction  

### Mandatory Principles
- **KISS** — Keep It Simple, Stupid  
- **YAGNI** — You Aren’t Gonna Need It  
- **DRY** — Don’t Repeat Yourself  
- **NIH** — Prefer standard libraries unless there is a strong reason not to  

### Coding Standards
- **Python** → PEP 8  
- **JavaScript / TypeScript** → ESLint defaults  
- Clear naming, small functions, no magic values.

---

## Project Overview

### Problem Statement

Build an agent that, **on a daily basis**, compares supermarket offerings against a **personal shopping list**.

The agent must:
- Query **online supermarket platforms**
- Filter stores by a **configurable radius (km)** around **any given location**
- Compare **availability and prices** across stores
- Determine the **best single-store option**

### Target Supermarkets (Germany)
- Kaufland  
- Edeka  
- Aldi  
- Lidl  
- Netto  

---

## Functional Requirements

### Inputs
- Personal shopping list (free text items)
- Location (arbitrary, configurable)
- Radius in kilometers (configurable)

### Data Sources
- Supermarket web platforms (current offers only)
- Prices are **daily** and **time-sensitive**

### Core Logic

For each supermarket within the radius:
1. Match offered products against the shopping list
2. Determine:
   - How many list items are available
   - Total cost if **all possible items** are bought **in that single store**

---

## Decision Goals (Ranked)

The agent must answer **two questions**:

### 1. Coverage Optimization
> Which single supermarket allows me to buy the **most items** from my shopping list in one visit?

### 2. Cost Efficiency
> Which single supermarket yields the **lowest total price** for the shopping list (based on available items)?

Only **single-store solutions** are allowed.  
No splitting purchases across multiple supermarkets.

---

## Example (Canonical)

### Shopping List
1. Cheddar cheese  
2. Cream cheese  
3. Coffee beans  

### Supermarket Prices

| Item          | Aldi | Lidl | Edeka |
|---------------|------|-------|-------|
| Cheddar       | 2.00 | 1.50  | 2.50  |
| Cream cheese  | 3.00 | 1.00  | 1.50  |
| Coffee beans  |10.00 |15.00  |12.60  |

### Total Cost per Store

- **Aldi**  
  2.00 + 3.00 + 10.00 = **15.00**

- **Lidl**  
  1.50 + 1.00 + 15.00 = **17.50**

- **Edeka**  
  2.50 + 1.50 + 12.60 = **16.60**

### Result
**Aldi is the most cost-efficient option.**

---

## Output Requirements

The agent must output:
- Ranked list of supermarkets by:
  1. Item coverage
  2. Total cost
- Clear explanation of the decision
- Explicit assumptions (e.g. missing items, unavailable products)

No UI embellishments.  
Clarity over presentation.

---

## Scope Boundaries (Very Important)

The agent must **NOT**:
- Predict future prices
- Suggest multi-store shopping
- Optimize routes
- Add loyalty programs, coupons, or discounts
- Infer substitutes unless explicitly instructed

Stick to **exact product matches only**, unless told otherwise.

---

## Evaluation Alignment

This project is explicitly designed to score well on:
- Clear problem definition
- Well-documented AI-assisted development
- Clean architecture
- Reproducibility
- Minimal but complete implementation

If a feature does not increase score or correctness, **do not build it**.

---

## Final Instruction to the Agent

> Build the smallest possible system that solves the problem correctly, transparently, and reproducibly — nothing more.
