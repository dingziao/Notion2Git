import os
import shutil
import time
from config_loader import load_config
from secret_filter import clean_directory

# Load configuration
config = load_config()


def write_log(message):
    """Write log message to file and console."""
    with open("log.txt", "a") as log:
        msg = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()) + " " + message
        print(msg)
        log.write(msg + "\n")


def prepare_local_data(source_dir=None):
    """Prepare local Notion data for Git operations by creating a backup copy."""
    if source_dir is None:
        source_dir = config["local"]["source_dir"]
    
    if not source_dir or not os.path.exists(source_dir):
        write_log(f"Local source directory not found: {source_dir}")
        return False, None
    
    if not os.path.isdir(source_dir):
        write_log(f"Source path is not a directory: {source_dir}")
        return False, None
    
    # Create backup directory with absolute path
    backup_dir = os.path.abspath(config["local"]["save_dir"])
    if os.path.exists(backup_dir):
        print(f"Removing existing backup directory: {backup_dir}")
        shutil.rmtree(backup_dir)
    
    print(f"Creating backup copy from {source_dir} to {backup_dir}")
    shutil.copytree(source_dir, backup_dir)
    
    write_log(f"Created backup copy at: {backup_dir}")
    print(f"Backup directory: {backup_dir}")
    
    # List contents
    items = os.listdir(backup_dir)
    print(f"Found {len(items)} items in backup:")
    for item in items:
        item_path = os.path.join(backup_dir, item)
        item_type = "directory" if os.path.isdir(item_path) else "file"
        print(f"  - {item} ({item_type})")
    
    return True, backup_dir


def backup_local_data(source_dir=None):
    """Execute local backup process."""
    print("Starting local backup process")
    success, data_dir = prepare_local_data(source_dir)
    
    if success and data_dir:
        print("Cleaning sensitive information...")
        clean_directory(data_dir)
        print("Secret cleaning completed")
        return success, data_dir
    
    return success, None