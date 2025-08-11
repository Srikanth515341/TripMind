import click
import logging
from .cache import Cache
from .api import call_ai_api
from .config import CACHE_PATH, CACHE_TTL_SECONDS
from .logging_config import setup_logging

@click.command(context_settings=dict(help_option_names=["-h", "--help"]))
@click.argument("question", required=False)
def main(question: str | None) -> None:
    """
    TripMind – Ask a travel question.

    Examples:
      python -m tripmind
      python -m tripmind "Best hidden beaches in Mexico?"
    """
    setup_logging(logging.INFO)

    if not question:
        question = click.prompt("Ask a travel question")

    cache = Cache(CACHE_PATH)
    cached = cache.get(question, CACHE_TTL_SECONDS)
    if cached is not None:
        click.echo("[cache] hit")
        click.echo(f"Answer: {cached}")
        return

    click.echo("[cache] miss → calling API…")
    ok, result = call_ai_api(question)
    if ok:
        cache.set(question, result)
        click.echo(f"Answer: {result}")
        return

    # API failed; try stale cache as graceful fallback
    stale = cache.get_stale(question)
    if stale:
        click.echo("[warning] API failed. Returning stale cached answer.")
        click.echo(f"Answer: {stale}")
    else:
        click.echo(f"[error] {result}")

if __name__ == "__main__":
    main()
