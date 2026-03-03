# LangGraph First Steps

A learning project exploring [LangGraph](https://langchain-ai.github.io/langgraph/) — a framework for building stateful, multi-step AI agent workflows as graphs.

## Project Structure

| File | Description |
|------|-------------|
| `langjs1.js` | Minimal LangGraph.js example: two-node linear graph with Mermaid visualization |
| `first.py` | Basic tool-augmented LLM setup (multiply, add, divide) using Claude via LangChain |
| `first_with_cli.py` | Same tool definitions but invokes Claude through the CLI instead of the API |
| `fullcode_with_cli.py` | Full LangGraph agent: state management, tool-calling loop, conditional routing, and graph visualization |

## Setup

### Python

```bash
pip install langchain langgraph langchain-anthropic
```

Set your API key:

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

### JavaScript / Node.js

```bash
npm init -y
npm install @langchain/langgraph @langchain/core
```

> **Note:** `langjs1.js` uses ES module imports (`import`). Make sure your `package.json` contains `"type": "module"` or rename the file to `.mjs`.

## What Each Example Covers

### 1. Simple Linear Graph (`langjs1.js`)

- Defining graph **state** with reducers
- Creating **nodes** (async functions that transform state)
- Connecting nodes with **edges** (`START -> A -> B -> END`)
- Exporting the graph as a **Mermaid** diagram

### 2. Tool-Augmented LLM (`first.py`)

- Defining **tools** with the `@tool` decorator
- Binding tools to a chat model (`model.bind_tools`)
- Invoking the model with a natural-language prompt

### 3. CLI-Based Invocation (`first_with_cli.py`)

- Calling Claude through the **Claude CLI** (`claude.cmd`) via `subprocess`
- Same tool definitions, different execution backend

### 4. Full ReAct Agent (`fullcode_with_cli.py`)

- Defining **typed state** (`MessagesState` with `messages` list and `llm_calls` counter)
- Building an **LLM node** that decides whether to call tools
- Building a **tool node** that executes tool calls and returns results
- Adding **conditional edges** (`should_continue`) to route between tool execution and termination
- Compiling and running the agent with `agent.invoke()`
- Visualizing the agent graph with `draw_mermaid_png()`

## Key LangGraph Concepts Demonstrated

| Concept | Where |
|---------|-------|
| `StateGraph` | `langjs1.js`, `fullcode_with_cli.py` |
| `START` / `END` | All graph examples |
| State channels & reducers | `langjs1.js` (JS), `fullcode_with_cli.py` (Python) |
| `addNode` / `add_node` | `langjs1.js`, `fullcode_with_cli.py` |
| `addEdge` / `add_edge` | `langjs1.js`, `fullcode_with_cli.py` |
| `add_conditional_edges` | `fullcode_with_cli.py` |
| Tool calling loop (ReAct pattern) | `fullcode_with_cli.py` |
| Mermaid visualization | `langjs1.js`, `fullcode_with_cli.py` |

## Next Steps

- [ ] Add **memory / persistence** with checkpointers (`MemorySaver`, `SqliteSaver`)
- [ ] Implement **human-in-the-loop** interrupts (`interrupt_before`, `interrupt_after`)
- [ ] Add **streaming** support (`astream_events`) for real-time token output
- [ ] Build a **multi-agent** system with subgraphs
- [ ] Add **error handling** and retry logic in tool nodes
- [ ] Integrate **external APIs** (web search, database queries) as tools
- [ ] Deploy with **LangGraph Platform** or **LangGraph Cloud**

# output
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
  mermaid.initialize({ startOnLoad: true });

  // This is the string you got from app.getGraph().drawMermaid()
  const graphDefinition = `
    graph TD;
      __start__ --> input_node;
      input_node --> process_node;
      process_node --> __end__;
  `;

  const element = document.querySelector('#graph-container');
  
  // Render the chart
  const { svg } = await mermaid.render('graph-svg', graphDefinition);
  element.innerHTML = svg;
</script>

<div id="graph-container"></div>

# notlar
langjs1.js dosyasında import kullanıyorsanız package.json'da "type": "commonjs"  i "module" olarak değiştirmek gerekiyor.