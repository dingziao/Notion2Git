import json
import os

def load_config(config_path="config.json"):
    """Load configuration from JSON file with environment variable overrides."""
    # If relative path, make it relative to the script directory
    if not os.path.isabs(config_path):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(script_dir, config_path)
    
    with open(config_path, "r") as f:
        config = json.load(f)
    
    # Override with environment variables if they exist
    config["local"]["source_dir"] = os.getenv("LOCAL_SOURCE_DIR", config["local"]["source_dir"])
    config["git"]["token"] = os.getenv("GITHUB_TOKEN", config["git"]["token"])
    
    return config