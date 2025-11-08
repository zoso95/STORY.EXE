"""
Story Engine - Handles Claude API integration and story generation
"""

import json
import os
from anthropic import Anthropic
import config


class StoryEngine:
    def __init__(self, api_key=None):
        """Initialize Story Engine with Claude API client"""
        self.api_key = api_key or config.ANTHROPIC_API_KEY
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not set. Please configure your API key.")

        self.client = Anthropic(api_key=self.api_key)
        self.model = config.MODEL
        self.templates_dir = config.TEMPLATES_DIR

    def list_templates(self):
        """
        Scan story_templates/ directory
        Load and return metadata from each template file
        Returns: list of template info dicts
        """
        templates = []

        if not os.path.exists(self.templates_dir):
            return templates

        for filename in sorted(os.listdir(self.templates_dir)):
            if filename.endswith('.json'):
                filepath = os.path.join(self.templates_dir, filename)
                try:
                    with open(filepath, 'r') as f:
                        template_data = json.load(f)
                        templates.append({
                            "template_id": template_data.get("template_id"),
                            "template_name": template_data.get("template_name"),
                            "description": template_data.get("description"),
                            "suggested_genres": template_data.get("suggested_genres", []),
                            "estimated_length": template_data.get("estimated_length")
                        })
                except Exception as e:
                    print(f"Warning: Could not load template {filename}: {e}")

        return templates

    def load_template(self, template_id):
        """
        Load specific template from story_templates/
        Returns: template dict
        """
        filepath = os.path.join(self.templates_dir, f"{template_id}.json")

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Template '{template_id}' not found")

        with open(filepath, 'r') as f:
            return json.load(f)

    def generate_worldbuilding(self, genre, themes, tone, template_info):
        """
        Generate world_bible.json using Claude API
        Returns: world_bible dict
        """
        prompt = f"""You are helping create a world for an interactive story game.

Based on these parameters, create a detailed world bible:
- Genre: {genre}
- Themes: {', '.join(themes)}
- Tone: {tone}
- Story Template: {template_info.get('template_name')} - {template_info.get('description')}

Generate a rich, internally consistent world with:
1. Setting name and evocative description (2-3 sentences)
2. Central conflict that fits the story template
3. 2-3 major factions with clear, opposing motivations
4. 3-4 key locations
5. Magic/technology system (if applicable to genre)
6. Time period and cultural elements

Make it vivid and specific, not generic. Create hooks for interesting stories.

Return ONLY a valid JSON object in this exact format (no markdown, no extra text):
{{
  "genre": "{genre}",
  "tone": "{tone}",
  "themes": {json.dumps(themes)},
  "setting": {{
    "name": "string",
    "description": "string",
    "time_period": "string",
    "key_locations": ["location1", "location2", "location3"],
    "magic_system": "string or null",
    "technology_level": "string"
  }},
  "central_conflict": "string",
  "factions": [
    {{
      "name": "string",
      "description": "string",
      "stance": "string"
    }}
  ],
  "important_npcs": [
    {{
      "role": "mentor",
      "description_guide": "string"
    }},
    {{
      "role": "antagonist",
      "description_guide": "string"
    }}
  ]
}}"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            temperature=config.TEMPERATURE,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse JSON from response
        content = response.content[0].text.strip()
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

        return json.loads(content)

    def generate_character(self, world_bible, name, background):
        """
        Generate character.json using Claude API
        Returns: character dict
        """
        prompt = f"""You are helping create a character for an interactive story game.

World context:
{json.dumps(world_bible, indent=2)}

Character concept:
- Name: {name}
- Background: {background}

Generate a compelling character with:
1. 3-4 specific personality traits
2. 2-3 core motivations that connect to the world's conflict
3. 2-3 deep fears
4. A starting situation that places them at the beginning of their journey

Make the character flawed and interesting, not perfect. Give them depth.

Return ONLY a valid JSON object in this exact format (no markdown, no extra text):
{{
  "name": "{name}",
  "background": "{background}",
  "personality_traits": ["trait1", "trait2", "trait3"],
  "motivations": ["motivation1", "motivation2"],
  "fears": ["fear1", "fear2"],
  "starting_situation": "string"
}}"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=config.TEMPERATURE,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse JSON from response
        content = response.content[0].text.strip()
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

        return json.loads(content)

    def generate_scene(self, node_id, node, world_bible, character, narrative_memory):
        """
        Generate scene content using Claude API

        Args:
            node_id: Current node ID
            node: Node data from story graph
            world_bible: World context
            character: Character data
            narrative_memory: History of the story

        Returns: {"scene": str, "choices": list}
        """
        num_choices = max(node.get("min_choices", 2), config.MIN_CHOICES_PER_NODE)

        # Build narrative history summary
        history_summary = ""
        if narrative_memory and narrative_memory.get("major_events"):
            history_summary = "\n".join(f"- {event}" for event in narrative_memory["major_events"][-5:])

        prompt = f"""You are generating a story scene for an interactive narrative game.

WORLD CONTEXT:
{json.dumps(world_bible, indent=2)}

CHARACTER:
{json.dumps(character, indent=2)}

NARRATIVE HISTORY (recent events):
{history_summary if history_summary else "This is the beginning of the story."}

CURRENT STORY NODE:
- Node ID: {node_id}
- Act: {node.get('act')}
- Type: {node.get('type')}
- Themes: {', '.join(node.get('themes', []))}
- Purpose: {node.get('purpose')}
- Emotional Beats: {', '.join(node.get('emotional_beats', []))}
- Required Elements: {', '.join(node.get('required_elements', []))}

INSTRUCTIONS:
1. Generate a scene ({config.SCENE_MIN_WORDS}-{config.SCENE_MAX_WORDS} words) that:
   - Advances the story according to the node's purpose
   - Incorporates ALL required elements
   - Maintains consistency with world, character, and previous events
   - Hits the emotional beats specified
   - Uses vivid, immersive prose in present tense
   - Ends at a clear decision point

2. Provide {num_choices} meaningful choices that:
   - Feel genuinely different in approach and philosophy
   - Have clear personality implications
   - Could lead to different story paths
   - Are all viable options (no obviously bad choices)

Return ONLY a valid JSON object in this exact format (no markdown, no extra text):
{{
  "scene": "The narrative text here in present tense...",
  "choices": [
    {{
      "text": "First choice description (action-oriented)",
      "implication": "What this choice suggests about character"
    }},
    {{
      "text": "Second choice description",
      "implication": "What this choice suggests about character"
    }}
  ]
}}"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=config.MAX_SCENE_TOKENS,
            temperature=config.TEMPERATURE,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse JSON from response
        content = response.content[0].text.strip()
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

        return json.loads(content)

    def update_narrative_memory(self, narrative_memory, current_node, choice, choice_text):
        """
        Update narrative_memory with choice and its impacts

        Args:
            narrative_memory: The narrative memory dict
            current_node: Current node ID
            choice: Choice data dict
            choice_text: The text of the choice made
        """
        # Add node to visited nodes
        if current_node not in narrative_memory["visited_nodes"]:
            narrative_memory["visited_nodes"].append(current_node)

        # Add major event
        event_description = f"[{current_node}] Chose: {choice_text}"
        narrative_memory["major_events"].append(event_description)

        # Record player choice
        narrative_memory["player_choices"].append({
            "node": current_node,
            "choice": choice_text,
            "implication": choice.get("implication", "")
        })

        # Keep only last 10 major events to avoid bloat
        if len(narrative_memory["major_events"]) > 10:
            narrative_memory["major_events"] = narrative_memory["major_events"][-10:]

    def determine_next_node(self, current_node, story_graph, choice_index=0):
        """
        Based on story graph and choice, determine next node

        Args:
            current_node: Current node ID
            story_graph: The story graph dict
            choice_index: Index of choice made (for future branching)

        Returns: next_node_id
        """
        node = story_graph["story_nodes"][current_node]
        leads_to = node.get("leads_to", [])

        if not leads_to:
            return None  # End of story

        # For now, use simple progression (could add branching logic later)
        # If multiple paths, could use choice_index to select
        return leads_to[0] if leads_to else None

    def initialize_narrative_memory(self, first_node_id):
        """
        Initialize narrative memory for a new game

        Returns: narrative_memory dict
        """
        return {
            "current_node": first_node_id,
            "visited_nodes": [],
            "major_events": [],
            "relationships": [],
            "player_choices": [],
            "character_development": [],
            "inventory": [],
            "world_state_changes": []
        }

    def generate_custom_template(self, template_name, description, genres):
        """
        Generate a custom story template based on user description

        Args:
            template_name: Name of the template
            description: User's description of the story structure
            genres: List of suggested genres

        Returns: Complete template dict with story nodes
        """
        # Create template_id from name
        template_id = template_name.lower().replace(' ', '_').replace("'", "")
        template_id = ''.join(c for c in template_id if c.isalnum() or c == '_')

        prompt = f"""You are designing a story template for an interactive narrative game.

User wants to create: {template_name}
Description: {description}
Genres: {', '.join(genres)}

Create a complete story template with 6-10 narrative nodes that follow this structure.
Each node should represent a key story beat or turning point.

Design principles:
1. Structure the story in 3 acts (setup, confrontation, resolution)
2. Each node should have:
   - Clear purpose in the narrative
   - Emotional beats to hit
   - Required story elements
   - Natural progression to next node(s)
3. Include variety: setup, conflict, choices, revelations, climax, resolution
4. Make it replayable with meaningful choices
5. End with a satisfying conclusion

Return ONLY a valid JSON object in this exact format (no markdown, no extra text):
{{
  "template_name": "{template_name}",
  "template_id": "{template_id}",
  "description": "Enhanced version of user's description (1-2 sentences)",
  "suggested_genres": {json.dumps(genres)},
  "estimated_length": "short/medium/long (X nodes)",
  "story_nodes": {{
    "1_node_name": {{
      "act": 1,
      "type": "introduction/inciting_incident/etc",
      "themes": ["theme1", "theme2"],
      "purpose": "What this node accomplishes",
      "emotional_beats": ["emotion1", "emotion2"],
      "required_elements": ["element1", "element2"],
      "min_choices": 1,
      "leads_to": ["2_next_node"]
    }},
    "2_next_node": {{
      "act": 1,
      "type": "conflict/development/etc",
      "themes": ["theme1", "theme2"],
      "purpose": "What this node accomplishes",
      "emotional_beats": ["emotion1", "emotion2"],
      "required_elements": ["element1", "element2"],
      "min_choices": 2,
      "leads_to": ["3_another_node"]
    }}
  }}
}}

IMPORTANT:
- Use descriptive node IDs like "1_opening_scene", "2_first_conflict", etc.
- Number nodes sequentially (1_, 2_, 3_, etc.)
- The final node should have "leads_to": [] and "min_choices": 0
- Create a complete narrative arc"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=4000,
            temperature=config.TEMPERATURE,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse JSON from response
        content = response.content[0].text.strip()
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

        return json.loads(content)
