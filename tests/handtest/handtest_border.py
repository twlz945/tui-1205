import tui
import tools
from tui.style import ROUNDED

with tui.App() as app:
    border = tui.Border(1, 1, 16, 4)
    app.add(border)
    app.flush()

    tools.wait()

    border.setStyle(ROUNDED)
    app.flush()

    tools.wait()

    
