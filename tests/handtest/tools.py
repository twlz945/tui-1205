import msvcrt

def wait(ch:str="q") -> None:
    while True:
        if msvcrt.getwch() == ch:
            return