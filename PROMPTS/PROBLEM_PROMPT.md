# Problem Description

## Context

Grocery shopping decisions are increasingly complex due to:
- fragmented online supermarket platforms,
- varying prices for identical or comparable products,
- differing availability across nearby stores,
- misleading price impressions caused by different package sizes.

Consumers often want to complete their shopping in **one single store** to save time and effort, but lack a transparent, comparable overview.

---

## Problem Statement

The problem is to determine **which single supermarket** is the best choice for a given shopping list, based on:
1. **Product availability** and
2. **Total cost efficiency**,

within a configurable geographic radius around a user-defined location.

---

## System Goal

The system provides **decision support** by comparing daily supermarket offers against a personal shopping list and answering two core questions:

1. **Coverage Question**  
   Which single supermarket allows the user to buy the **largest number of items** from the shopping list in one visit?

2. **Cost Question**  
   Among supermarkets with comparable coverage, which one offers the **lowest total cost**?

The system prioritizes **single-store optimization**.  
Splitting purchases across multiple supermarkets is explicitly out of scope.

---

## Inputs

The system accepts:
- A free-text shopping list
- A user-defined location, provided either as:
  - a full postal address (street, house number, postal code, city), or
  - geographic coordinates (latitude and longitude) as a fallback
- A configurable radius in kilometers
- A selectable subset of supported supermarket chains

---

## Supported Supermarkets

The system evaluates a **predefined set of supported supermarket chains**.  
The user may select which of these supermarkets are included in the comparison.

The set of supported supermarkets is fixed per system version but designed to be extendable.

---

## Outputs

The system returns:
- A ranked list of supermarkets based on:
  1. Item coverage
  2. Total cost
- For each supermarket:
  - Store address and distance from the user
  - A list of matched shopping list items, including for each item:
    - product name as listed by the supermarket,
    - quantity and unit (e.g. kg, g, package),
    - price used for calculation (base price or package price),
  - Missing shopping list items
  - Optional substitute suggestions

---

## Pricing Assumptions

- If available, **legally required base prices** (€/kg or €/L) are used for cost comparison.
- Package prices are used **only if no base price is provided**.
- Prices are evaluated **per single supermarket only**.

---

## Constraints and Assumptions

- The system compares **daily available offers**.
- Exact product matches are used by default.
- Substitute products may be suggested but are included in calculations **only after explicit user acceptance**.

---

## Out of Scope

The system does **not**:
- Predict future prices
- Optimize routes or travel time
- Apply discounts, coupons, or loyalty programs
- Automatically replace missing products without user approval

---

## Expected Outcome

The result is a transparent, reproducible recommendation that helps users decide **where to shop** based on clear criteria, without hidden assumptions or automated trade-offs.