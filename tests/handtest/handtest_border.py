import tui
import tools
from tui.style import ROUNDED

with tui.App() as app:
    border = tui.Border(tui.Area(1, 1, 16, 16))
    app.add(border)
    app.flush()

    tools.wait()

    border.setStyle(ROUNDED)
    app.flush()

    tools.wait()

    
