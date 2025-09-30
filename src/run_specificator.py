import pathlib
from dexpi.specificator.command_line import command_line

THIS_DIR = pathlib.Path(__file__).parent

def run():
    command_line(
        model_src=THIS_DIR / 'model',
        documentation_src=THIS_DIR / 'documentation',
        cache_dir=THIS_DIR / 'cache',
        args=['make',
              'xml',
              'xmi',
              'html'
              ])

run()
