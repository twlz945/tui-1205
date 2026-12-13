import tui
import tools

with tui.App() as app:
    win = tui.Window(x=4, y=4)
    app.add(win)
    app.flush()

    tools.wait()

    win.setTitel("你好，世界！")
    app.flush()

    tools.wait()

