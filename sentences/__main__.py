"""@@@."""

from pathlib import Path
import typer
from typing_extensions import Annotated
from .download_handler import download, getHTMLdocument
from .word_handler import split_words
from .sentence_handler import build_sentence
import time
import random

app = typer.Typer()


@app.command()
def run(
    sentence_count: Annotated[int, typer.Option(prompt="Number of sentances.")],
    word_count: Annotated[int, typer.Option(prompt="Count of words to get.")] = 10,
    url: Annotated[
        str, typer.Option(prompt="Url for word source.")
    ] = "https://www.soybomb.com/tricks/words/",
) -> None:
    """_summary_. I'm a docstring documenting this function."""
    # @@@TODO: Add functionality here.
    words = []
    while len(words) <= word_count:
        print("request")
        downwords = download(getHTMLdocument(url))
        for word in downwords:
            if split_words(word):
                words.append(word)
        time.sleep(1)
    print("The list of sentences:")
    for i in range(sentence_count):
        print(build_sentence(words,random.randint(4, 12)))
    ...


if __name__ == "__main__":
    app()
