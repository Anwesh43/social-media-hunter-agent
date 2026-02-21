import subprocess 
from typing import List 
class CommandExecutorService:
    def __init__(self, commands : List[str]):
        self.commands = commands

    def execute(self, param : str):
        commands = []
        for c in self.commands:
            commands.append(c)
        commands.append(param)
        process = subprocess.run(commands, capture_output=True, text=True)
        return (process.stdout, process.stderr)


    
