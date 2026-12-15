import msvcrt

def wait(key:str|None=None):
    while True:
        ch = msvcrt.getwch()
        if key in(ch, None):
            break