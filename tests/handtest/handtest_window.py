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

    longlongtext = '''命名约定决定什么被测：test_*.py / *_test.py，函数 test_*，类 Test*（且不要写 __init__）。
断言就是 assert：不需要 assertEqual 那一套；异常用 pytest.raises，浮点用 pytest.approx。'''
    text.setText(longlongtext)
    app.flush()

    tools.wait()



