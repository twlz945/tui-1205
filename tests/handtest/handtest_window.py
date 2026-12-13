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

