"""
Terminal color utilities for Story Weaver
Uses ANSI escape codes for colorful output
"""


class Colors:
    """ANSI color codes for terminal output"""
    # Basic colors
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'

    # Foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'

    # Bright foreground colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'


def colorize(text, *styles):
    """Apply color/style codes to text"""
    style_codes = ''.join(styles)
    return f"{style_codes}{text}{Colors.RESET}"


def header(text):
    """Format text as a header (bright cyan + bold)"""
    return colorize(text, Colors.BRIGHT_CYAN, Colors.BOLD)


def title(text):
    """Format text as a title (magenta + bold)"""
    return colorize(text, Colors.BRIGHT_MAGENTA, Colors.BOLD)


def scene(text):
    """Format text as scene narration (bright white)"""
    return colorize(text, Colors.BRIGHT_WHITE)


def choice(text):
    """Format text as a choice option (green)"""
    return colorize(text, Colors.BRIGHT_GREEN)


def implication(text):
    """Format text as choice implication (dim yellow)"""
    return colorize(text, Colors.YELLOW, Colors.DIM)


def prompt(text):
    """Format text as input prompt (cyan)"""
    return colorize(text, Colors.CYAN, Colors.BOLD)


def success(text):
    """Format text as success message (bright green)"""
    return colorize(text, Colors.BRIGHT_GREEN)


def error(text):
    """Format text as error message (bright red)"""
    return colorize(text, Colors.BRIGHT_RED, Colors.BOLD)


def warning(text):
    """Format text as warning message (yellow)"""
    return colorize(text, Colors.BRIGHT_YELLOW)


def info(text):
    """Format text as info message (blue)"""
    return colorize(text, Colors.BRIGHT_BLUE)


def highlight(text):
    """Format text as highlighted (yellow + bold)"""
    return colorize(text, Colors.BRIGHT_YELLOW, Colors.BOLD)


def divider(char="─", length=64, color=Colors.BRIGHT_BLACK):
    """Create a colored divider line"""
    return colorize(char * length, color)


def rainbow_text(text):
    """Apply rainbow colors to text (for fun!)"""
    colors = [
        Colors.BRIGHT_RED,
        Colors.BRIGHT_YELLOW,
        Colors.BRIGHT_GREEN,
        Colors.BRIGHT_CYAN,
        Colors.BRIGHT_BLUE,
        Colors.BRIGHT_MAGENTA
    ]

    result = ""
    for i, char in enumerate(text):
        if char != ' ':
            color = colors[i % len(colors)]
            result += colorize(char, color)
        else:
            result += char

    return result
