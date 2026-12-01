"""Command-line interface."""

import click


@click.command()
@click.version_option()
def main() -> None:
    """SSB Libtest24."""


if __name__ == "__main__":
    main(prog_name="ssb-libtest24")  # pragma: no cover
