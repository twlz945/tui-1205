import tui as tui
from tools import wait

with tui.App() as app:
    
    text = tui.Text("hello,world!")
    text.x = 1
    text.y = 1
    app.add(text)
    app.flush()
    
    wait()

    text.setText("你好，世界！")
    app.flush()

    wait()
    
    longText = "abcd\nefgh"

    text.setText(longText)
    app.flush()

    wait()
