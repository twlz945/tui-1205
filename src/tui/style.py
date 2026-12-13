from dataclasses import dataclass


@dataclass
class BorderStyle:
    tl: str; tr: str; bl: str; br: str
    h: str; v: str
    lt: str = "├"; rt: str = "┤"; tt: str = "┬"; bt: str = "┴"; cross: str = "┼"



SINGLE  = BorderStyle("┌", "┐", "└", "┘", "─", "│")
DOUBLE  = BorderStyle("╔", "╗", "╚", "╝", "═", "║")
ROUNDED = BorderStyle("╭", "╮", "╰", "╯", "─", "│")
ASCII   = BorderStyle("+", "+", "+", "+", "-", "|")
