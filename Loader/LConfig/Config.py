import json
from pathlib import Path

class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    CONFIG_PATH = BASE_DIR / "Custom" / "config.json"

    def __init__(self):
        self.path = self.CONFIG_PATH

    def read(self):  
        with open(self.path, "r", encoding="utf-8") as archive:
            data = json.load(archive)
            
        print("Leitura finalizada")
        return data
        
    
    def Write(self, new_data):
        with open(self.path, "w", encoding="utf-8") as archive:
            json.dump(new_data, archive, indent=4, ensure_ascii=False)