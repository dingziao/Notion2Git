import time
import argparse
from config_loader import load_config
from local_client import write_log, backup_local_data
from git_client import initialize_git, sync_to_github


def main(config_path="config.json"):
    """Main function to execute backup and Git operations."""
    # Load configuration
    config = load_config(config_path)
    
    try:
        # Create backup copy and work in backup directory
        success, backup_dir = backup_local_data()
        if success and backup_dir:
            initialize_git(backup_dir)
            sync_to_github(backup_dir)
        backup_type = "Local"
            
        if success:
            write_log(f"{backup_type} backup completed")
        else:
            raise Exception(f"{backup_type} backup failed")
    except Exception as e:
        print(f"Backup failed: {e}")
        raise e


def run_with_retry(config_path="config.json"):
    """Run main function with retry mechanism."""
    count = 0
    while True:
        try:
            main(config_path)
            break
        except Exception as e:
            count += 1
            write_log("Backup execution error: " + str(e))
            print("Execution error:", str(e))
        if count > 3:
            write_log("Backup failed after {} attempts".format(count))
            print("Failed after {} attempts".format(count))
            break
        time.sleep(15)


if __name__ == "__main__":
    write_log("Starting Notion backup")
    parser = argparse.ArgumentParser(description="Notion Backup Tool")
    parser.add_argument(
        "-c",
        type=str,
        default="",
        required=False,
        help="Configuration file path",
    )
    args = parser.parse_args()
    config_path = args.c if args.c else "config.json"
    
    try:
        config = load_config(config_path)
        print(f"Using configuration file: {config_path}")
    except Exception as e:
        print(f"Failed to load configuration: {e}")
        exit(1)
    if not config["local"]["source_dir"]:
        print("Error: local.source_dir is required in config file")
        print("Set local.source_dir in config.json")
        exit(1)
    print(f"Using local data source: {config['local']['source_dir']}")
    
    run_with_retry(config_path)