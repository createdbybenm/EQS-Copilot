import json
import os

def load_config():
    # with open("config.json", "r") as f:
    #     return json.load(f)
    
    script_dir = os.path.dirname(__file__)
    project_root = os.path.abspath(os.path.join(script_dir, ".."))
    config_path = os.path.join(project_root, "resources", "config.json")

    with open(config_path, "r") as f:
        return json.load(f)