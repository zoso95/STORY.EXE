#!/usr/bin/env python3
"""
Story Weaver - An AI-Powered Interactive Story Experience
Main game coordinator and menu system
"""

import sys
import os
from datetime import datetime
from save_manager import SaveManager
from story_engine import StoryEngine
import config
import colors as c
from colors import Colors


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title):
    """Print a formatted header"""
    print("\n" + c.divider("═", 64, Colors.BRIGHT_CYAN))
    print(c.header(title.center(64)))
    print(c.divider("═", 64, Colors.BRIGHT_CYAN) + "\n")


def print_divider():
    """Print a divider line"""
    print("\n" + c.divider("─", 64, Colors.BRIGHT_BLACK) + "\n")


def get_input(prompt_text):
    """Get user input with a prompt"""
    return input(c.prompt(f"{prompt_text} ")).strip()


def confirm(message):
    """Get yes/no confirmation from user"""
    while True:
        response = get_input(f"{message} (y/n):").lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'")


def display_main_menu():
    """Display main menu and get user choice"""
    clear_screen()
    print_header("STORY WEAVER")
    print(c.info("An AI-Powered Interactive Story Experience") + "\n")
    print(c.highlight("Main Menu:"))
    print(c.choice("1.") + " New Game")
    print(c.choice("2.") + " Load Game")
    print(c.choice("3.") + " Delete Game")
    print(c.choice("4.") + " Create Custom Template " + c.warning("✨ NEW!"))
    print(c.choice("5.") + " Exit")

    while True:
        choice = get_input("\n> Enter choice (1-5):")
        if choice in ['1', '2', '3', '4', '5']:
            return choice
        print(c.error("Invalid choice. Please enter 1-5."))


def select_template(story_engine):
    """Display template selection menu"""
    clear_screen()
    print_header("Choose Your Story Template")

    templates = story_engine.list_templates()

    if not templates:
        print(c.error("Error: No story templates found!"))
        return None

    for i, template in enumerate(templates, 1):
        print(c.choice(f"{i}.") + " " + c.highlight(template['template_name']))
        print("   " + c.scene(template['description']))
        genres = ', '.join(template['suggested_genres'])
        print("   " + c.info(f"Suggested genres: {genres}"))
        print("   " + c.info(f"Length: {template['estimated_length']}") + "\n")

    while True:
        choice = get_input(f"> Select template (1-{len(templates)}) or 'back':")
        if choice.lower() == 'back':
            return None
        try:
            index = int(choice) - 1
            if 0 <= index < len(templates):
                return templates[index]
        except ValueError:
            pass
        print(c.error(f"Invalid choice. Please enter 1-{len(templates)}."))


def worldbuilding_session(story_engine, template_info):
    """Interactive worldbuilding session"""
    clear_screen()
    print_header("World Building")

    print(c.info("Let's create your world together!") + "\n")
    print(c.highlight("Story Template: ") + template_info['template_name'])
    print(c.scene(template_info['description']) + "\n")

    # Get basic parameters
    print(c.info("What genre interests you?"))
    print(c.implication(f"Suggestions: {', '.join(template_info['suggested_genres'])}"))
    genre = get_input("Genre:")

    print("\n" + c.info("What themes interest you? (comma-separated)"))
    print(c.implication("Examples: redemption, loss, duty, freedom, corruption, love, betrayal"))
    themes_input = get_input("Themes:")
    themes = [t.strip() for t in themes_input.split(',')]

    print("\n" + c.info("What tone should the story have?"))
    print(c.implication("Examples: serious, whimsical, dark, heroic, mysterious, romantic"))
    tone = get_input("Tone:")

    print("\n" + c.warning("Generating your world... This may take a moment."))

    try:
        world_bible = story_engine.generate_worldbuilding(genre, themes, tone, template_info)

        # Display world summary
        clear_screen()
        print_header("Your World")
        print(c.highlight("Setting: ") + c.title(world_bible['setting']['name']))
        print(c.scene(world_bible['setting']['description']) + "\n")
        print(c.info(f"Time Period: {world_bible['setting']['time_period']}"))
        print(c.info(f"Technology: {world_bible['setting']['technology_level']}"))
        if world_bible['setting'].get('magic_system'):
            print(c.info(f"Magic: {world_bible['setting']['magic_system']}"))
        print("\n" + c.highlight("Central Conflict: ") + c.scene(world_bible['central_conflict']) + "\n")

        print(c.highlight("Key Locations:"))
        for loc in world_bible['setting']['key_locations']:
            print(c.choice("  •") + f" {loc}")

        print("\n" + c.highlight("Major Factions:"))
        for faction in world_bible['factions']:
            print(c.choice("  •") + f" {c.info(faction['name'])}: {faction['description']}")

        print_divider()

        if confirm("Does this world work for you?"):
            return world_bible
        else:
            print("\nLet's try again...")
            return worldbuilding_session(story_engine, template_info)

    except Exception as e:
        print(c.error(f"\n❌ Error generating world: {e}"))
        print(c.warning("Please try again."))
        input("\nPress Enter to continue...")
        return worldbuilding_session(story_engine, template_info)


def character_creation(story_engine, world_bible):
    """Interactive character creation"""
    clear_screen()
    print_header("Character Creation")

    print(f"World: {world_bible['setting']['name']}\n")

    name = get_input("Character name:")
    print("\nBrief background (1-2 sentences):")
    print("Example: A former soldier haunted by past failures")
    background = get_input("Background:")

    print("\nGenerating your character... This may take a moment.")

    try:
        character = story_engine.generate_character(world_bible, name, background)

        # Display character summary
        clear_screen()
        print_header("Your Character")
        print(f"Name: {character['name']}")
        print(f"Background: {character['background']}\n")
        print("Personality:")
        for trait in character['personality_traits']:
            print(f"  - {trait}")
        print("\nMotivations:")
        for motivation in character['motivations']:
            print(f"  - {motivation}")
        print("\nFears:")
        for fear in character['fears']:
            print(f"  - {fear}")
        print(f"\nStarting Situation: {character['starting_situation']}")

        print_divider()

        if confirm("Is this your character?"):
            return character
        else:
            print("\nLet's try again...")
            return character_creation(story_engine, world_bible)

    except Exception as e:
        print(c.error(f"\n❌ Error generating character: {e}"))
        print(c.warning("Please try again."))
        input("\nPress Enter to continue...")
        return character_creation(story_engine, world_bible)


def select_save(saves):
    """Display save selection menu"""
    clear_screen()
    print_header("Your Saved Games")

    if not saves:
        print("No saved games found.")
        input("\nPress Enter to continue...")
        return None

    for i, save in enumerate(saves, 1):
        print(f"{i}. {save['save_name']}")
        print(f"   Template: {save['template_name']}")

        if save['status'] == 'completed':
            print(f"   Status: COMPLETED")
        else:
            node_name = save.get('current_node_name', 'Unknown')
            progress = save.get('progress', {})
            act = progress.get('act', '?')
            percentage = progress.get('percentage', 0)
            print(f"   Progress: Act {act} - {node_name} ({percentage}%)")

        # Format date nicely
        try:
            last_played = datetime.fromisoformat(save['last_played'])
            date_str = last_played.strftime("%b %d, %Y %I:%M %p")
            print(f"   Last played: {date_str}")
        except:
            print(f"   Last played: {save['last_played']}")

        print()

    while True:
        choice = get_input(f"> Select save (1-{len(saves)}) or 'back':")
        if choice.lower() == 'back':
            return None
        try:
            index = int(choice) - 1
            if 0 <= index < len(saves):
                return saves[index]['save_id']
        except ValueError:
            pass
        print(f"Invalid choice. Please enter 1-{len(saves)}.")


def display_scene(scene_text, world_name):
    """Display a story scene"""
    clear_screen()
    print_header(world_name.upper())
    print(c.scene(scene_text))
    print_divider()


def display_choices_and_get_input(choices):
    """Display choices and get player input"""
    print(c.highlight("What do you do?") + "\n")

    for i, choice_option in enumerate(choices, 1):
        print(c.choice(f"{i}.") + " " + c.colorize(choice_option['text'], Colors.BRIGHT_WHITE, Colors.BOLD))
        print("   " + c.implication(f"[{choice_option['implication']}]") + "\n")

    print(c.warning("q.") + " Save and quit")

    while True:
        choice_input = get_input(f"\n> Enter choice (1-{len(choices)}) or 'q':").lower()

        if choice_input == 'q':
            return 'quit'

        try:
            index = int(choice_input) - 1
            if 0 <= index < len(choices):
                return index
        except ValueError:
            pass

        print(c.error(f"Invalid choice. Please enter 1-{len(choices)} or 'q'."))


def create_custom_template(story_engine):
    """Guide user through creating a custom story template with Claude"""
    clear_screen()
    print_header("Create Custom Story Template")

    print(c.info("Let's create your own story structure!") + "\n")
    print(c.scene("Describe the kind of story you want to tell. Claude will help"))
    print(c.scene("design the narrative structure with all the key story beats.") + "\n")

    print(c.highlight("Examples:"))
    print(c.implication("  • A heist story with planning, execution, and escape"))
    print(c.implication("  • A coming-of-age tale about finding your identity"))
    print(c.implication("  • A survival story against nature or zombies"))
    print(c.implication("  • A political intrigue with schemes and betrayals") + "\n")

    template_name = get_input("Template name (e.g., 'The Heist'):")
    if not template_name:
        print(c.error("Template name cannot be empty."))
        input("\nPress Enter to continue...")
        return None

    print("\n" + c.info("Describe your story structure:"))
    print(c.implication("What kind of story? What are the major beats? How should it progress?"))
    description = get_input("Description:")

    if not description:
        print(c.error("Description cannot be empty."))
        input("\nPress Enter to continue...")
        return None

    print("\n" + c.info("Suggested genres (comma-separated):"))
    print(c.implication("e.g., heist, thriller, action"))
    genres_input = get_input("Genres:")
    genres = [g.strip() for g in genres_input.split(',') if g.strip()]

    if not genres:
        genres = ["custom"]

    print("\n" + c.warning("✨ Generating your custom story template... This may take a moment."))
    print(c.implication("Claude is designing the narrative structure with story nodes..."))

    try:
        template_data = story_engine.generate_custom_template(
            template_name, description, genres
        )

        # Display preview
        clear_screen()
        print_header("Your Custom Template")
        print(c.highlight("Name: ") + c.title(template_data['template_name']))
        print(c.scene(template_data['description']) + "\n")
        print(c.info(f"Genres: {', '.join(template_data['suggested_genres'])}"))
        print(c.info(f"Story nodes: {len(template_data['story_nodes'])}") + "\n")

        print(c.highlight("Story Structure:"))
        for node_id, node in template_data['story_nodes'].items():
            act = node.get('act', '?')
            node_type = node.get('type', 'unknown').replace('_', ' ').title()
            print(c.choice(f"  • Act {act}:") + f" {node_type}")

        print_divider()

        if confirm("Save this template?"):
            # Save template to file
            template_id = template_data['template_id']
            filepath = os.path.join(config.TEMPLATES_DIR, f"{template_id}.json")

            import json
            with open(filepath, 'w') as f:
                json.dump(template_data, f, indent=2)

            print(c.success(f"\n✓ Template '{template_name}' saved!"))
            print(c.info(f"You can now use it to create new games."))
            input("\nPress Enter to continue...")
            return template_id
        else:
            print(c.warning("\nTemplate not saved."))
            input("\nPress Enter to continue...")
            return None

    except Exception as e:
        print(c.error(f"\n❌ Error generating template: {e}"))
        print(c.warning("Please try again with a different description."))
        input("\nPress Enter to continue...")
        return None


def play_game(save_id, save_manager, story_engine):
    """Main gameplay loop for a specific save"""
    try:
        # Load game state
        state = save_manager.load_save(save_id)
        world_bible = state["world_bible"]
        character = state["character"]
        narrative_memory = state["narrative_memory"]
        story_graph = state["story_graph"]
        metadata = state["metadata"]

        if not world_bible or not character:
            print(c.error("❌ Error: Save file is incomplete. It may be corrupted."))
            input("\nPress Enter to continue...")
            return

        world_name = world_bible['setting']['name']
        current_node = narrative_memory["current_node"]

        while True:
            # Check if we've reached the end
            if current_node is None:
                # Game complete!
                clear_screen()
                print_header("THE END")
                print(c.success("\n🎭 Your journey has reached its conclusion."))
                print(c.title(f"\n✨ Thank you for playing {metadata['save_name']}!"))

                # Mark as completed
                save_manager.update_metadata(save_id, {"status": "completed"})

                print_divider()
                print(c.choice("1.") + " Return to main menu")
                print(c.choice("2.") + " Delete this save")
                print(c.choice("3.") + " Exit game")

                choice = get_input("\n> Enter choice (1-3):")
                if choice == '2':
                    if confirm("Delete this completed save?"):
                        save_manager.delete_save(save_id)
                        print(c.success("✓ Save deleted."))
                        input("\nPress Enter to continue...")
                elif choice == '3':
                    sys.exit(0)
                break

            # Get node details
            node = story_graph["story_nodes"][current_node]

            # Generate scene
            print(c.warning("✨ Generating story... This may take a moment."))
            try:
                scene_data = story_engine.generate_scene(
                    current_node, node, world_bible, character, narrative_memory
                )
            except Exception as e:
                print(c.error(f"\n❌ Error generating scene: {e}"))
                print(c.warning("Unable to continue. Returning to main menu."))
                input("\nPress Enter to continue...")
                break

            # Display scene
            display_scene(scene_data["scene"], world_name)

            # Handle final node (no choices)
            if len(node["leads_to"]) == 0:
                input("\nPress Enter to continue...")
                current_node = None
                narrative_memory["current_node"] = None
                continue

            # Display choices and get player input
            choice_index = display_choices_and_get_input(scene_data["choices"])

            # Handle save and quit
            if choice_index == "quit":
                save_manager.save_game_state(save_id, {
                    "world_bible": world_bible,
                    "character": character,
                    "narrative_memory": narrative_memory,
                    "story_graph": story_graph
                })
                print(c.success("\n✓ Game saved. Returning to main menu."))
                input("\nPress Enter to continue...")
                break

            # Get the chosen option
            chosen_option = scene_data["choices"][choice_index]

            # Update narrative memory
            story_engine.update_narrative_memory(
                narrative_memory,
                current_node,
                chosen_option,
                chosen_option["text"]
            )

            # Determine next node
            current_node = story_engine.determine_next_node(
                current_node, story_graph, choice_index
            )

            # Update current node in narrative memory
            narrative_memory["current_node"] = current_node

            # Auto-save after each choice
            save_manager.save_game_state(save_id, {
                "world_bible": world_bible,
                "character": character,
                "narrative_memory": narrative_memory,
                "story_graph": story_graph
            })

            # Update metadata with progress
            node_list = list(story_graph["story_nodes"].keys())
            if current_node:
                node_index = node_list.index(current_node)
                total_nodes = len(node_list)
                node_name = node["type"].replace("_", " ").title()

                save_manager.update_metadata(save_id, {
                    "current_node_id": current_node,
                    "current_node_name": node_name,
                    "progress": {
                        "act": node["act"],
                        "nodes_visited": len(narrative_memory["visited_nodes"]),
                        "total_nodes": total_nodes,
                        "percentage": int((node_index / total_nodes) * 100)
                    }
                })

    except Exception as e:
        print(c.error(f"\n❌ An error occurred: {e}"))
        print(c.warning("Returning to main menu."))
        input("\nPress Enter to continue...")


def main():
    """Main game coordinator"""
    # Initialize managers
    save_manager = SaveManager(
        saves_dir=config.SAVES_DIR,
        templates_dir=config.TEMPLATES_DIR
    )

    try:
        story_engine = StoryEngine(api_key=config.ANTHROPIC_API_KEY)
    except ValueError as e:
        print(c.error(f"❌ Error: {e}"))
        print(c.warning("\nPlease set your ANTHROPIC_API_KEY:"))
        print(c.info("  export ANTHROPIC_API_KEY='your-key-here'"))
        sys.exit(1)

    while True:
        choice = display_main_menu()

        if choice == '1':  # New Game
            # Select template
            template = select_template(story_engine)
            if not template:
                continue

            # Get save name
            clear_screen()
            print_header("New Game")
            print(f"Template: {template['template_name']}\n")
            save_name = get_input("Name your adventure:")

            if not save_name:
                print(c.error("❌ Save name cannot be empty."))
                input("\nPress Enter to continue...")
                continue

            # Create save
            try:
                save_id = save_manager.create_save(save_name, template['template_id'])
            except Exception as e:
                print(c.error(f"\n❌ Error creating save: {e}"))
                input("\nPress Enter to continue...")
                continue

            # Run worldbuilding
            world_bible = worldbuilding_session(story_engine, template)
            if not world_bible:
                continue

            # Character creation
            character = character_creation(story_engine, world_bible)
            if not character:
                continue

            # Initialize narrative memory with first node
            template_data = story_engine.load_template(template["template_id"])
            first_node = list(template_data["story_nodes"].keys())[0]
            narrative_memory = story_engine.initialize_narrative_memory(first_node)

            # Save initial state
            save_manager.save_game_state(save_id, {
                "world_bible": world_bible,
                "character": character,
                "narrative_memory": narrative_memory,
                "story_graph": template_data
            })

            # Update metadata
            save_manager.update_metadata(save_id, {
                "current_node_id": first_node,
                "current_node_name": template_data["story_nodes"][first_node]["type"]
            })

            clear_screen()
            print_header("Ready to Begin")
            print(c.success(f"\n✓ Your story '{save_name}' has been created!"))
            print(c.title("✨ Your adventure is about to begin..."))
            input("\nPress Enter to start...")

            # Start gameplay
            play_game(save_id, save_manager, story_engine)

        elif choice == '2':  # Load Game
            saves = save_manager.list_saves()
            save_id = select_save(saves)

            if save_id:
                play_game(save_id, save_manager, story_engine)

        elif choice == '3':  # Delete Game
            saves = save_manager.list_saves()
            save_id = select_save(saves)

            if save_id:
                save_info = next((s for s in saves if s['save_id'] == save_id), None)
                if save_info and confirm(f"Delete '{save_info['save_name']}'?"):
                    save_manager.delete_save(save_id)
                    print(c.success("\n✓ Game deleted."))
                    input("\nPress Enter to continue...")

        elif choice == '4':  # Create Custom Template
            create_custom_template(story_engine)

        elif choice == '5':  # Exit
            clear_screen()
            print("\n" + c.rainbow_text("Thank you for playing Story Weaver!"))
            print(c.title("May your stories live on...") + "\n")
            sys.exit(0)


if __name__ == "__main__":
    main()
