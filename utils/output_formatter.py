from typing import Any


class OutputFormatter:
    """Utility class for formatted terminal output"""
    
    @staticmethod
    def separator(char: str = "─", length: int = 60) -> str:
        return char * length
    
    @staticmethod
    def section_title(title: str) -> str:
        sep = OutputFormatter.separator()
        return f"\n{sep}\n  {title.upper()}\n{sep}"
    
    @staticmethod
    def item(level: int, data: dict[str, Any]) -> str:
        indent = "  " * level
        pairs = " | ".join(f"{k}: {v}" for k, v in data.items() if v is not None)
        return f"{indent}• {pairs}"
    
    @staticmethod
    def count(label: str, value: int) -> str:
        return f"  ✓ {label}: {value}"
