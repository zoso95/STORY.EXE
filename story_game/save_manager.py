"""
Save Manager - Handles all save file operations for Story Weaver
"""

import json
import os
import shutil
from datetime import datetime
from pathlib import Path


class SaveManager:
    def __init__(self, saves_dir="saves/", templates_dir="story_templates/"):
        """Initialize SaveManager with save and template directories"""
        self.saves_dir = saves_dir
        self.templates_dir = templates_dir

        # Ensure saves directory exists
        Path(self.saves_dir).mkdir(parents=True, exist_ok=True)

    def list_saves(self):
        """
        List all saved games with their metadata
        Returns: list of metadata dicts
        """
        saves = []

        if not os.path.exists(self.saves_dir):
            return saves

        for save_dir in sorted(os.listdir(self.saves_dir)):
            save_path = os.path.join(self.saves_dir, save_dir)
            metadata_path = os.path.join(save_path, "metadata.json")

            if os.path.isdir(save_path) and os.path.exists(metadata_path):
                try:
                    with open(metadata_path, 'r') as f:
                        metadata = json.load(f)
                        saves.append(metadata)
                except Exception as e:
                    print(f"Warning: Could not load metadata for {save_dir}: {e}")

        # Sort by last_played (most recent first)
        saves.sort(key=lambda x: x.get('last_played', ''), reverse=True)
        return saves

    def create_save(self, save_name, template_id):
        """
        Create new save directory with incremental ID
        Copy template file to save directory
        Initialize metadata.json
        Returns: save_id (e.g., "save_001")
        """
        save_id = self.get_next_save_id()
        save_path = os.path.join(self.saves_dir, save_id)

        # Create save directory
        Path(save_path).mkdir(parents=True, exist_ok=True)

        # Copy template to save directory
        template_path = os.path.join(self.templates_dir, f"{template_id}.json")
        if not os.path.exists(template_path):
            raise FileNotFoundError(f"Template '{template_id}' not found")

        with open(template_path, 'r') as f:
            template_data = json.load(f)

        story_graph_path = os.path.join(save_path, "story_graph.json")
        with open(story_graph_path, 'w') as f:
            json.dump(template_data, f, indent=2)

        # Create metadata
        metadata = {
            "save_id": save_id,
            "save_name": save_name,
            "template_id": template_id,
            "template_name": template_data.get("template_name", "Unknown"),
            "created_at": datetime.now().isoformat(),
            "last_played": datetime.now().isoformat(),
            "status": "in_progress",
            "current_node_id": None,
            "current_node_name": None,
            "progress": {
                "act": 1,
                "nodes_visited": 0,
                "total_nodes": len(template_data.get("story_nodes", {})),
                "percentage": 0
            }
        }

        metadata_path = os.path.join(save_path, "metadata.json")
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)

        return save_id

    def load_save(self, save_id):
        """
        Load all game state from save directory
        Returns: dict with world_bible, character, narrative_memory, story_graph, metadata
        """
        save_path = os.path.join(self.saves_dir, save_id)

        if not os.path.exists(save_path):
            raise FileNotFoundError(f"Save '{save_id}' not found")

        state = {}

        # Load all JSON files
        files = ["world_bible.json", "character.json", "narrative_memory.json",
                 "story_graph.json", "metadata.json"]

        for filename in files:
            filepath = os.path.join(save_path, filename)
            if os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    key = filename.replace('.json', '')
                    state[key] = json.load(f)
            else:
                # Some files may not exist yet (e.g., during setup)
                key = filename.replace('.json', '')
                state[key] = None

        return state

    def save_game_state(self, save_id, state):
        """
        Save current game state to save directory
        Update metadata with last_played time

        Args:
            save_id: The save ID
            state: dict with world_bible, character, narrative_memory, story_graph
        """
        save_path = os.path.join(self.saves_dir, save_id)

        if not os.path.exists(save_path):
            raise FileNotFoundError(f"Save '{save_id}' not found")

        # Save each component
        for key, data in state.items():
            if data is not None and key != 'metadata':  # Don't overwrite metadata this way
                filepath = os.path.join(save_path, f"{key}.json")
                with open(filepath, 'w') as f:
                    json.dump(data, f, indent=2)

        # Update last_played in metadata
        self.update_metadata(save_id, {"last_played": datetime.now().isoformat()})

    def delete_save(self, save_id):
        """Remove save directory and all contents"""
        save_path = os.path.join(self.saves_dir, save_id)

        if os.path.exists(save_path):
            shutil.rmtree(save_path)
            return True
        return False

    def get_next_save_id(self):
        """
        Find highest save number and return next (e.g., "save_015")
        Returns: save_id string
        """
        if not os.path.exists(self.saves_dir):
            return "save_001"

        max_num = 0
        for save_dir in os.listdir(self.saves_dir):
            if save_dir.startswith("save_"):
                try:
                    num = int(save_dir.split("_")[1])
                    max_num = max(max_num, num)
                except ValueError:
                    continue

        next_num = max_num + 1
        return f"save_{next_num:03d}"

    def update_metadata(self, save_id, updates):
        """
        Update specific metadata fields (current_node, progress, etc.)

        Args:
            save_id: The save ID
            updates: dict with fields to update
        """
        save_path = os.path.join(self.saves_dir, save_id)
        metadata_path = os.path.join(save_path, "metadata.json")

        if not os.path.exists(metadata_path):
            raise FileNotFoundError(f"Metadata for save '{save_id}' not found")

        # Load current metadata
        with open(metadata_path, 'r') as f:
            metadata = json.load(f)

        # Update fields
        for key, value in updates.items():
            if key == "progress" and isinstance(value, dict):
                # Merge progress dict
                if "progress" not in metadata:
                    metadata["progress"] = {}
                metadata["progress"].update(value)
            else:
                metadata[key] = value

        # Save updated metadata
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
