from langchain.tools import tool
from langchain.chat_models import init_chat_model
import sys
sys.stdout.reconfigure(encoding='utf-8')

model = init_chat_model(
    "claude-sonnet-4-5-20250929",
    temperature=0
)


# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a * b


@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a + b


@tool
def divide(a: int, b: int) -> float:
    """Divide `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a / b

# ...existing code...



# Augment the LLM with tools
tools = [add, multiply, divide]
tools_by_name = {tool.name: tool for tool in tools}
model_with_tools = model.bind_tools(tools)

if __name__ == "__main__":
    print("Model ve araçlar başarıyla yüklendi.")
    # Model ile örnek bir mesaj gönderelim
    response = model_with_tools.invoke("2 ile 3'ü çarp")
    print("Model cevabı:", response)