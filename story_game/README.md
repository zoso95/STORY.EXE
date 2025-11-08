# Story Weaver

An AI-Powered Interactive Story Experience

## Overview

Story Weaver is a text-based interactive story game that uses Claude AI to dynamically generate narrative content. Create unique worlds, develop compelling characters, and make meaningful choices that shape your story.

## Features

- **Multiple Story Templates**: Choose from Hero's Journey, Mystery, Tragedy, Romance, and Fortune Teller's Curse
- **Create Custom Templates** ✨ NEW!: Design your own story structures with Claude's help
- **Dynamic World Building**: Collaborate with AI to create unique settings
- **Character Creation**: Design flawed, interesting protagonists
- **Multiple Save Files**: Play multiple stories concurrently
- **Auto-Save**: Never lose your progress
- **Meaningful Choices**: Your decisions shape the narrative
- **Colorful Terminal UI**: Beautiful colored output for an immersive experience

## Installation

1. **Requirements**:
   - Python 3.9 or higher
   - anthropic Python SDK

2. **Install dependencies**:
   ```bash
   pip install anthropic
   ```

3. **Set up API Key**:
   You need an Anthropic API key to use Claude. Get one at: https://console.anthropic.com/

   Set your API key as an environment variable:
   ```bash
   export ANTHROPIC_API_KEY='your-api-key-here'
   ```

   Or add it to your shell profile (~/.bashrc, ~/.zshrc, etc.):
   ```bash
   echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> ~/.bashrc
   source ~/.bashrc
   ```

## How to Play

1. **Start the game**:
   ```bash
   python game.py
   ```
   or
   ```bash
   ./game.py
   ```

2. **Main Menu Options**:
   - **New Game**: Create a new story
   - **Load Game**: Continue an existing story
   - **Delete Game**: Remove a saved game
   - **Exit**: Quit the application

3. **Creating a New Game**:
   - Choose a story template
   - Name your adventure
   - Build your world (genre, themes, tone)
   - Create your character
   - Begin your journey!

4. **During Gameplay**:
   - Read each scene carefully
   - Choose from meaningful options
   - Your choices affect the narrative
   - Press 'q' to save and quit anytime

## Story Templates

### The Hero's Journey
The classic monomyth: venture forth, face trials, return transformed.
- Best for: Fantasy, sci-fi, adventure
- Length: ~11 scenes

### The Mystery
Uncover clues, interrogate suspects, solve the case.
- Best for: Detective, noir, thriller
- Length: ~8 scenes

### The Tragedy
A flawed protagonist's downfall through their own choices.
- Best for: Drama, historical, literary
- Length: ~6 scenes

### The Romance
Two people overcome obstacles to find love or let go.
- Best for: Romance, romantic comedy, drama
- Length: ~8 scenes

### The Fortune Teller's Curse ✨ NEW!
A dark prophecy sets events in motion - unravel the curse before it's too late.
- Best for: Supernatural horror, dark mystery, gothic, thriller
- Length: ~9 scenes

### Create Your Own! ✨
Use the **Create Custom Template** option in the main menu to design your own story structures with Claude's help. Create templates for:
- Heist stories
- Survival scenarios
- Coming-of-age tales
- Political intrigue
- Space operas
- Zombie apocalypses
- And anything else you can imagine!

## File Structure

```
story_game/
├── game.py                      # Main game coordinator
├── story_engine.py              # AI story generation
├── save_manager.py              # Save file management
├── colors.py                    # Terminal color utilities
├── config.py                    # Configuration
├── story_templates/             # Story structure templates
│   ├── heros_journey.json
│   ├── mystery.json
│   ├── tragedy.json
│   ├── romance.json
│   ├── fortune_teller_curse.json
│   └── [your custom templates].json
└── saves/                       # Your saved games
    ├── save_001/
    ├── save_002/
    └── ...
```

## Cost Estimates

Each playthrough costs approximately **$0.25-0.30** using Claude Sonnet 4.5:
- Scene generation: ~$0.26 per complete playthrough
- World building + character: ~$0.03 per setup

Very affordable for high-quality AI-generated stories!

## Tips for Best Experience

1. **Be Specific**: When creating worlds and characters, specific details lead to better stories
2. **Embrace Flaws**: Flawed characters make for more interesting narratives
3. **Read Carefully**: Scene details often set up future choices
4. **Stay Consistent**: Your choices build on each other
5. **Experiment**: Try different templates and approaches

## Troubleshooting

**"ANTHROPIC_API_KEY not set" error**:
- Make sure you've exported your API key in your terminal
- Check that the key is valid at console.anthropic.com

**"Template not found" error**:
- Ensure all JSON files are in the story_templates/ directory
- Check that JSON files are properly formatted

**Scene generation fails**:
- Check your internet connection
- Verify your API key is valid and has credits
- Try again - temporary API issues can occur

## Creating Custom Templates

### Option 1: Use the Built-in Template Creator (Recommended)
1. Select "Create Custom Template" from the main menu
2. Describe the story structure you want
3. Claude will generate a complete template with story nodes
4. Review and save - it's immediately available for new games!

Examples of what you can create:
- "A bank heist with planning, execution, and escape phases"
- "A survival story on a deserted island with resource management"
- "A political thriller with schemes, betrayals, and power struggles"
- "A coming-of-age story about identity and belonging"

### Option 2: Manual Creation (Advanced)
You can also create templates manually:
1. Create a new JSON file in `story_templates/`
2. Follow the structure of existing templates
3. Define your story nodes with proper connections
4. The game will automatically detect and list it

## Credits

Created as a demonstration of AI-powered interactive storytelling using Claude by Anthropic.

## License

This is a demonstration project. Feel free to modify and extend it for your own use.

---

Enjoy your storytelling adventures!
