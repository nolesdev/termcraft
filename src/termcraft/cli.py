import click
from termcraft.web.server import start_server

@click.group()
def cli():
    """Termcraft: Modern terminal workspace manager with AI."""
    pass

@cli.command()
@click.option('--port', default=5000, help='Port to run the web UI on')
def ui(port):
    """Start the web UI"""
    click.echo(f"Starting Termcraft UI on port {port}...")
    start_server(port)

if __name__ == '__main__':
    cli()
