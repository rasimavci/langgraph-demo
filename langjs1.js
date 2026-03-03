import { StateGraph, START, END } from "@langchain/langgraph";

// 1. Define the State Schema
const graphState = {
  messages: {
    value: (x, y) => x.concat(y),
    default: () => [],
  },
};

// 2. Define Node Functions
const inputNode = async (state) => {
  console.log("--- Executing Input Node ---");
  return { messages: ["User input received"] };
};

const processNode = async (state) => {
  console.log("--- Executing Process Node ---");
  return { messages: ["Processing complete"] };
};

// 3. Build the Graph
const workflow = new StateGraph({ channels: graphState })
  .addNode("input_node", inputNode)
  .addNode("process_node", processNode)
  .addEdge(START, "input_node")
  .addEdge("input_node", "process_node")
  .addEdge("process_node", END);

const app = workflow.compile();

// 4. Export Visualization (Mermaid)
const representation = await app.getGraph().drawMermaid();
console.log(representation);