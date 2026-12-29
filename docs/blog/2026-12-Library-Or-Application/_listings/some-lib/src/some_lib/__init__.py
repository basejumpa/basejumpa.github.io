from rich.text import Text


def greet(name: str) -> str:
    return Text.from_markup(f"[bold]Hello {name}[/bold]").plain
