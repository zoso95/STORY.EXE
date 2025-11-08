# Story Weaver - Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Install Dependencies
```bash
pip install anthropic
```

### 2. Set Your API Key
Get your API key from https://console.anthropic.com/

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

To make it permanent, add to your shell profile:
```bash
echo 'export ANTHROPIC_API_KEY="your-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Run the Game
```bash
cd story_game
python game.py
```

Or:
```bash
cd story_game
./game.py
```

## 🎮 Your First Game

### Recommended: Start with a Template
1. Choose **"1. New Game"** from the main menu
2. Select a template (try **The Hero's Journey** or **The Fortune Teller's Curse**)
3. Name your adventure
4. Answer questions to build your world
5. Create your character
6. Start playing!

### Advanced: Create Your Own Template
1. Choose **"4. Create Custom Template"**
2. Describe your story structure
3. Let Claude design the narrative beats
4. Save and use it for new games!

## 💡 Tips

- **Be specific** when creating worlds and characters - specific details = better stories
- **Read carefully** - scene details often set up future choices
- **Press 'q'** during gameplay to save and quit anytime
- **Experiment** with different templates and approaches
- **Create custom templates** for your favorite story types

## 🎨 Features at a Glance

- **5 Built-in Templates**: Hero's Journey, Mystery, Tragedy, Romance, Fortune Teller's Curse
- **Custom Template Creator**: Design your own story structures with Claude
- **Auto-save**: Never lose progress
- **Multiple saves**: Play many stories concurrently
- **Colorful UI**: Beautiful terminal colors for immersive experience

## 📖 Example Session

```
> python game.py

================================
         STORY WEAVER
================================

Main Menu:
1. New Game
2. Load Game
3. Delete Game
4. Create Custom Template ✨ NEW!
5. Exit

> Enter choice (1-5): 1

[Select template → Build world → Create character → Play!]
```

## ❓ Need Help?

- Check README.md for full documentation
- Make sure your API key is set correctly
- Ensure you have internet connection
- Check that anthropic package is installed: `pip show anthropic`

## 💰 Cost

Very affordable! Each complete playthrough costs approximately **$0.25-0.30** using Claude Sonnet 4.5.

---

Enjoy your storytelling adventures! 🎭✨
