#!/usr/bin/env python3

import click

@click.group()
@click.version_option("0.0.1")
def cli():
    """Archon CLI - A bare bones command-line interface."""
    pass

@cli.command()
@click.argument('name')
def hello(name):
    """Say hello to NAME."""
    click.echo(f"Hello, {name}!")

@cli.command()
@click.option('--count', default=1, help='Number of greetings.')
@click.option('--name', prompt='Your name', help='The person to greet.')
def greet(count, name):
    """Simple program that greets NAME for a total of COUNT times."""
    for _ in range(count):
        click.echo(f"Hello, {name}!")

@cli.command()
def status():
    """Show the current status."""
    click.echo("Status: All systems operational")

if __name__ == '__main__':
    cli()