import discord
from pathlib import Path
import asyncio


class Modules:
    BASE_DIR = Path(__file__).resolve().parent.parent
    MODULES = BASE_DIR / "Modules" 

    def __init__(self, bot):
        self.archives = []
        self.bot = bot


    def SearchAll(self):
        archives = []
        for files in self.MODULES.iterdir():
            if files.is_file():
                archives.append(files.name)

        return archives


    async def LoadAll(self):
        for file in self.MODULES.rglob("*.py"):
            if file.stem == "__init__":
                continue

            module = file.relative_to(self.MODULES).with_suffix("")
            module = ".".join(module.parts)
            try:
                await self.bot.load_extension(f"{self.MODULES.name}.{module}")
                print(f"[OK] {module}")

            except Exception as e:
                print(f"[ERRO] {module}: {e}")                

