"""Command Line Interface entrypoint for mkalias."""

import argparse
import os
import sys
from mkalias.detector import PathDetector
from mkalias.core import AliasManager


def main():
    """Main CLI execution loop."""
    parser = argparse.ArgumentParser(
        description="Automated ZSH alias generator for seamless project navigation."
    )

    parser.add_argument(
        "name", 
        nargs="?", 
        help="The desired name/shortcut for the alias."
    )
    parser.add_argument(
        "-l", "--list", 
        action="store_true", 
        help="List all managed aliases."
    )
    parser.add_argument(
        "--semester", 
        help="Explicitly assign a semester tag."
    )
    parser.add_argument(
        "--subject", 
        help="Explicitly filter by or assign a subject tag."
    )
    parser.add_argument(
        "-d", "--delete",
        metavar="ALIAS_NAME",
        help="Delete a specific managed alias from your ZSH configuration."
    )

    args = parser.parse_args()
    manager = AliasManager()

    # Handle List Feature
    if args.list:
        aliases = manager.list_aliases(filter_subject=args.subject)
        if not aliases:
            print("No matching aliases found.")
            sys.exit(0)

        # ANSI Color Codes for terminal clarity
        HEADER = "\033[95m"
        BLUE = "\033[94m"
        CYAN = "\033[38;5;23m"
        GREEN = "\033[92m"
        RESET = "\033[0m"
        BOLD = "\033[1m"

        print(f"\n{HEADER}{BOLD}=== REGISTERED ALIASES ==={RESET}")
        
        for a in aliases:
            # Format academic context line if available
            context = ""
            if a["semester"] != "N/A" or a["subject"] != "N/A":
                context = f" [{CYAN}{a['semester']}{RESET} ➔ {BLUE}{a['subject']}{RESET}]"

            # Print main Alias Trigger Line
            print(f"\n{GREEN}➔{RESET} {BOLD}{a['name']}{RESET}{context}")
            # Print Path with an indentation to decouple it completely
            print(f"  {RESET}path:{RESET} \033[2m{a['path']}\033[0m")
            
        print(f"\n{HEADER}{BOLD}=========================={RESET}\n")
        sys.exit(0)

    # Handle Delete Feature
    if args.delete:
        RED = "\033[91m"
        RESET = "\033[0m"
        
        success = manager.remove_alias(args.delete)
        if success:
            print(f"✔ Alias '{args.delete}' successfully removed from .zshrc.")
            print("ℹ Run 'source ~/.zshrc' to update your current session.")
        else:
            print(f"{RED}✘ Alias '{args.delete}' not found.{RESET}")
        sys.exit(0)

    # Handle Alias Creation Feature
    if not args.name:
        parser.error("The 'name' argument is required unless using -l/--list.")

    current_dir = os.getcwd()
    
    # Auto-detect context from path
    metadata = PathDetector.analyze_path(current_dir)
    
    # Overwrite if explicit arguments are passed
    if args.semester:
        metadata["semester"] = args.semester
    if args.subject:
        metadata["subject"] = args.subject

    # Prompt user interaction if OneDrive detected but details are missing
    if metadata["is_onedrive"] and not metadata["subject"] and not args.subject:
        print(f"Detected OneDrive path: {current_dir}")
        ui_subject = input("Enter subject/matter name (or press Enter to skip): ").strip()
        if ui_subject:
            metadata["subject"] = ui_subject

    # Save alias
    manager.add_alias(args.name, current_dir, metadata)
    print(f"✔ Alias '{args.name}' successfully mapped to '{current_dir}'.")
    print("ℹ Run 'source ~/.zshrc' to update your current terminal session.")


if __name__ == "__main__":
    main()