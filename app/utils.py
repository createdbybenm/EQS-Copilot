# import json
# import os

# def load_config():
#     # with open("config.json", "r") as f:
#     #     return json.load(f)
    
#     script_dir = os.path.dirname(__file__)
#     project_root = os.path.abspath(os.path.join(script_dir, ".."))
#     config_path = os.path.join(project_root, "resources", "config.json")

#     with open(config_path, "r") as f:
#         return json.load(f)

import json
import os
import sys

def get_app_root():
    if getattr(sys, "frozen", False):
        # Running as compiled EXE
        return os.path.dirname(sys.executable)
    else:
        # Running from source
        return os.path.dirname(
            os.path.abspath(sys.modules["__main__"].__file__)
        )

def load_config():
    app_root = get_app_root()
    config_path = os.path.join(app_root, "config.json")

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"config.json not found at {config_path}"
        )

    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)
    
def load_injections():
    app_root = get_app_root()
    # injections_path = os.path.join(app_root, "app", "injections.js") # Might leed to problems when compiled
    injections_path = get_resource_path(os.path.join("app", "injections.js"))

    if not os.path.exists(injections_path):
        raise FileNotFoundError(
            f"injections.json not found at {injections_path}"
        )

    with open(injections_path, "r", encoding="utf-8") as f:
        return f.read()
    
def get_resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)
