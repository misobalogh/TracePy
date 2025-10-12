import subprocess
from rich.console import Console
from rich.panel import Panel

console = Console()


def run_and_capture(script_path: str, output_dir: str = "traces"):
    try:
        result = subprocess.run(["python", script_path], capture_output=True, text=True)

        trace_output = result.stderr.strip()
        output_file = (
            f"{output_dir}/{script_path.split('/')[-1].replace('.py', '_trace.txt')}"
        )
        if trace_output:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(trace_output)
            console.print(
                f"[bold green][✓] Trace saved[/bold green] to [cyan]{output_file}[/cyan]"
            )
        else:
            console.print("[yellow][-] No error occurred — no trace to save.[/yellow]")

    except Exception as e:
        console.print(
            Panel(
                f"[red bold][!] Failed to run script:[/red bold] {e}",
                title="Error",
                border_style="red",
            )
        )


if __name__ == "__main__":
    import os

    error_dir = "examples/errors/"
    output_dir = "examples/traces"

    for error_script in os.listdir(error_dir):
        if error_script.endswith(".py"):
            run_and_capture(
                os.path.join(error_dir, error_script), output_dir=output_dir
            )
