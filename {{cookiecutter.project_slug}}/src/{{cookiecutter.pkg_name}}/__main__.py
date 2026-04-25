import logging

import typer
from deps_el_chyn.messaging import run_message_dispatcher

from {{ cookiecutter.pkg_name }}.document_extractor import DocumentExtractor
from {{ cookiecutter.pkg_name }}.settings import Settings

logger = logging.getLogger(__name__)
app = typer.Typer()


@app.command()
def listen():
    settings = Settings()
    typer.echo("Connecting to queue...")
    document_extractor = DocumentExtractor(settings)
    run_message_dispatcher(document_extractor)


@app.command()
def run():
    raise NotImplementedError("Need to investigate how to pass document_id")


if __name__ == "__main__":
    app()
