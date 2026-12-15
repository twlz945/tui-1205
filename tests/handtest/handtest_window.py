import tui
import tools

with tui.App() as app:
    win = tui.Window(x=4, y=4)
    text = tui.Text('''未闻花名
夏洛特
境界的彼方
宝石之国
clannad''')
    win.add(text)
    app.add(win)
    app.flush()

    tools.wait()

    nwin = tui.Window(1, 1, 12, 6, name="hello")
    nwin.size = tui.Sizing.FLEX
    win.add(nwin)
    app.flush()

    tools.wait()

    win.setLayout(tui.Vfill())
    app.flush()

    tools.wait()


