from LConfig.Config import Config
from LLoader.Loader import Loader
from LModules.Modules import Modules
import asyncio

async def main():
    config = Config()
    data = config.read()

    loader = Loader(data["key"], data["bot-name"])
    modules = Modules(loader.bot)
    
    await modules.LoadAll()
    await loader.run()    

if __name__ == "__main__":
    asyncio.run(main())
    


