"""@@@."""
from pathlib import Path
import typer
from typing_extensions import Annotated
from .download_handler import download
from .word_handler import split_words
from .sentence_handler import build_sentence

app = typer.Typer()


@app.command()
def run(
    input: Annotated[
        int, typer.Option(prompt="Path to configuration file.")]) -> None:
    """_summary_. I'm a docstring documenting this function."""
    # @@@TODO: Add functionality here.
    words = []
    while len(words)<=input:
        downwords = download()
        for word in downwords:
            if split_words(word):
                words.append(word)
    build_sentence(words)
    ...


if __name__ == "__main__":
    app()