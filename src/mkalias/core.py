"""Core functionalities to manage ZSH aliases and configurations."""

import os
from typing import List, Dict


class AliasManager:
    """Manages the retrieval, insertion, and formatting of ZSH aliases."""

    def __init__(self, zshrc_path: str = "~/.zshrc"):
        self.zshrc_path = os.path.expanduser(zshrc_path)
        self.marker_start = "# >>> mkalias start >>>"
        self.marker_end = "# <<< mkalias end <<<"

    def create_alias_string(self, name: str, path: str, metadata: Dict) -> str:
        """Formats the alias syntax including metadata comments for filtering."""
        comment = f"# tags: onedrive={metadata['is_onedrive']}"
        if metadata.get("semester"):
            comment += f",semester={metadata['semester']}"
        if metadata.get("subject"):
            comment += f",subject={metadata['subject']}"
            
        return f"alias {name}='cd \"{path}\"'  {comment}\n" 

    def add_alias(self, name: str, target_path: str, metadata: Dict) -> None:
        """Appends or updates an alias in the .zshrc file."""
        abs_path = os.path.abspath(target_path)
        alias_line = self.create_alias_string(name, abs_path, metadata)

        if not os.path.exists(self.zshrc_path):
            with open(self.zshrc_path, "w", encoding="utf-8") as f:
                f.write(f"{self.marker_start}\n{alias_line}{self.marker_end}\n")
            return

        with open(self.zshrc_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Check if alias already exists to update it, or insert it inside markers
        updated = False
        new_lines = []
        for line in lines:
            if line.startswith(f"alias {name}="):
                new_lines.append(alias_line)
                updated = True
            else:
                new_lines.append(line)

        if not updated:
            # If the block doesn't exist, append it at the end
            if self.marker_start not in "".join(lines):
                new_lines.extend(["\n", f"{self.marker_start}\n", alias_line, f"{self.marker_end}\n"])
            else:
                # Insert right before the end marker
                idx = new_lines.index(f"{self.marker_end}\n")
                new_lines.insert(idx, alias_line)

        with open(self.zshrc_path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)

    def list_aliases(self, filter_subject: str = None) -> List[Dict[str, str]]:
        """Parses .zshrc and returns structured alias data.

        Args:
            filter_subject (str): Optional subject to filter by.

        Returns:
            list: A list of dicts containing clean alias metadata.
        """
        if not os.path.exists(self.zshrc_path):
            return []

        structured_aliases = []
        
        with open(self.zshrc_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line.startswith("alias "):
                    continue
                
                if filter_subject and f"subject={filter_subject}" not in line:
                    continue

                # Separate the alias core from the metadata comment
                parts = line.split("#")
                alias_core = parts[0].strip()
                comment_core = parts[1].strip() if len(parts) > 1 else ""

                # Extract alias name and path
                # syntax: alias name='path' or alias name="path" or alias name=path
                core_clean = alias_core.replace("alias ", "", 1)
                if "=" not in core_clean:
                    continue
                    
                name, path_raw = core_clean.split("=", 1)
                name = name.strip()
                
                # Clean path (remove quotes and 'cd ')
                clean_path = path_raw.strip("'\"")
                if clean_path.startswith("cd "):
                    clean_path = clean_path.replace("cd ", "", 1).strip("'\" ")

                # Parse metadata tags safely
                metadata = {"onedrive": "False", "semester": "N/A", "subject": "N/A"}
                if "tags:" in comment_core:
                    tags_raw = comment_core.replace("tags:", "").strip()
                    for tag in tags_raw.split(","):
                        if "=" in tag:
                            k, v = tag.split("=", 1)
                            metadata[k.strip().lower()] = v.strip()

                structured_aliases.append({
                    "name": name,
                    "path": clean_path,
                    "semester": metadata["semester"],
                    "subject": metadata["subject"]
                })

        return structured_aliases
    
    def remove_alias(self, name: str) -> bool:
        """Removes a specific alias from the .zshrc file.

        Args:
            name (str): The name of the alias to remove.

        Returns:
            bool: True if the alias was found and removed, False otherwise.
        """
        if not os.path.exists(self.zshrc_path):
            return False

        with open(self.zshrc_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        alias_trigger = f"alias {name}="
        updated_lines = []
        found = False

        for line in lines:
            # If the line matches the alias target, we skip it (deleting it)
            if line.strip().startswith(alias_trigger):
                found = True
                continue
            updated_lines.append(line)

        if found:
            with open(self.zshrc_path, "w", encoding="utf-8") as f:
                f.writelines(updated_lines)

        return found