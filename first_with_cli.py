from langchain.tools import tool
import subprocess
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`."""
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`."""
    return a + b

@tool
def divide(a: int, b: int) -> float:
    """Divide `a` and `b`."""
    return a / b

# Claude CLI ile prompt gönderme fonksiyonu
def claude_cli_invoke(prompt: str) -> str:
    CLI_COMMAND = "claude.cmd"  # veya "claude" (senin sistemine göre)
    try:
        process = subprocess.run(
            [CLI_COMMAND, '-p', '-', '--output-format', 'text'],
            input=prompt.encode('utf-8'),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        output = process.stdout.decode('utf-8', errors='replace')
        error = process.stderr.decode('utf-8', errors='replace')
        if process.returncode != 0:
            raise RuntimeError(error.strip() or "Unknown CLI error")
        return output.strip()
        if process.returncode != 0:
            raise RuntimeError(process.stderr.strip() or "Unknown CLI error")
        return process.stdout.strip()
    except FileNotFoundError:
        raise RuntimeError(f"Command '{CLI_COMMAND}' not found. Is it installed and in your PATH?")
    except Exception as e:
        raise RuntimeError(str(e))

if __name__ == "__main__":
    print("Model (CLI) ve araçlar başarıyla yüklendi.")
    prompt = "2 ile 3'ü çarp"
    print("Claude CLI ile gönderiliyor:", prompt)
    response = claude_cli_invoke(prompt)
    print("Claude CLI cevabı:", response)
