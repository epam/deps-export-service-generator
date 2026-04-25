import click

from {{ cookiecutter.pkg_name }}.entrypoint import run_message_dispatcher


@click.group()
def cli() -> None:
    pass


@click.command()
def dispatch() -> None:
    run_message_dispatcher()


if __name__ == "__main__":
    cli.add_command(dispatch)
    cli()
