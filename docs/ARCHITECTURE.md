# Finance Advisor – Architecture

## Agent roles and communication

```mermaid
flowchart TB
  subgraph crew["Crew (hierarchical)"]
    Client["Client Agent\nSimulated client\n(profile: age, risk, assets, goals)"]
    Advisor["Advisor Agent (Manager)\nOnly agent that interacts with\nboth Client and Analyst"]
    Analyst["Analyst Agent\nResearch: market data, knowledge, news, risk"]
  end

  Client <--> Advisor
  Analyst <--> Advisor

  Memory["Shared memory"]
  Advisor <--> Memory
```

- **Client**: Produces a simulated financial profile (age, risk, assets, investments, goals).
- **Advisor**: Manager; only agent that interacts with both Client and Analyst. Defines tasks and produces the final recommendation.
- **Analyst**: Runs research using tools; no direct interaction with the Client.
- **Memory**: Shared across the crew; context is stored and recalled between tasks.

---

## Task flow (sequence)

```mermaid
flowchart LR
  T1["1. Generate\nclient profile"] --> T2["2. Advisor\nplanning"] --> T3["3. Research\ninvestments"] --> T4["4. Provide\nadvice"]
```

| Step | Task                 | Agent   | Output                          |
|------|----------------------|---------|----------------------------------|
| 1    | Generate client profile | Client  | Structured financial profile     |
| 2    | Advisor planning      | Advisor | Research plan for the analyst    |
| 3    | Research investments  | Analyst | Market research report           |
| 4    | Provide advice        | Advisor | Final recommendation (JSON)     |

---

## Analyst tools

```mermaid
flowchart LR
  Analyst["Analyst Agent"] --> Web["Web search"]
  Analyst --> Knowledge["Financial knowledge base"]
  Analyst --> Yahoo["Yahoo Finance"]
  Analyst --> News["Market news"]
  Analyst --> Risk["Risk assessment"]
```

- **Web search** (Serper, optional): General web search.
- **Financial knowledge base**: In-app concepts (diversification, ETF, bonds, asset allocation, etc.).
- **Yahoo Finance**: Ticker data (price, sector, P/E, 52w range, volume).
- **Market news**: Latest financial headlines (RSS).
- **Risk assessment**: Age- and risk-preference-based allocation guidance.

---

## End-to-end data flow

```mermaid
flowchart LR
  A[Client profile] --> B[Research plan] --> C[Market research] --> D[Final recommendation]
  D --> E[JSON: portfolio_allocation + reasoning]
```

For a **nice visual diagram** (dark theme, full layout), open **`docs/architecture.html`** in a browser.
