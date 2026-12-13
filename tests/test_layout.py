import tui

def area():
    return tui.Area(1, 1, 16, 16)

def args():
    arg = [
        ()
    ]
    return [
        tui.Box
    ]

def test_Vflow(area:tui.Area, args:tui.Box):
    layout = tui.Vflow()
    layout.allocate(area, args)