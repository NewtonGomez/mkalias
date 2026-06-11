"""Module to detect environment contexts like OneDrive, semesters, and subjects."""

import os
from typing import Dict, Optional


class PathDetector:
    """Analyzes system paths to extract academic context and cloud storage matching."""

    @staticmethod
    def analyze_path(target_path: str) -> Dict[str, Optional[str]]:
        """Analyzes the given path to detect OneDrive and academic organization.

        Args:
            target_path (str): The absolute path to analyze.

        Returns:
            dict: Contains metadata like 'is_onedrive', 'semester', and 'subject'.
        """
        resolved_path = os.path.abspath(target_path)
        metadata = {
            "is_onedrive": "OneDrive" in resolved_path,
            "semester": None,
            "subject": None
        }

        if metadata["is_onedrive"]:
            # Splitting path to find academic patterns
            parts = resolved_path.split(os.sep)
            
            # Example heuristic: detects 'semester_X' or 'X_semester' / 'X_semestre'
            for part in parts:
                lowered_part = part.lower()
                if "semest" in lowered_part:
                    metadata["semester"] = part
                # If a semester is already found, the next relevant token 
                # could be interpreted as the subject/matter
                elif metadata["semester"] and part != parts[-1]:
                    metadata["subject"] = part

            # Fallback: if inside OneDrive but structural markers aren't obvious,
            # we keep them as None so CLI can prompt or accept explicit arguments.
            if metadata["semester"] is None and len(parts) > 3:
                # Basic guessing logic based on typical deep structures
                metadata["subject"] = parts[-1]

        return metadata