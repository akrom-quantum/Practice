# Dunder __builtins__, __init__, __main__, __name__, __package__, __spec__, __file__, __cached__

message = "PYTHON: Everything is object!"
print(message)

result = type(message)
print("Type of result:", result)

''' In Python, there are built-in tools:
(1) TYPES > int float str list dict tuple 
(2) FUNCTIONS > print() len() type() id() dir() help() input() range() sum() min() max()
(3) MODULES > math random os sys datetime json re urllib    
(4) CLASSES > object str int list dict tuple set bool float complex
(5) EXCEPTIONS > Exception ValueError TypeError IndexError KeyError AttributeError ImportError
(6) CONSTANTS > True False None Ellipsis NotImplemented
(7) OPERATORS > + - * / // % ** == != < > <= >= in is not
(8) KEYWORDS > def class if else elif for while try except finally with as return yield import from global nonlocal lambda pass break continue assert raise del
(9) FILE I/O > open() read() write() close()   
'''

print("Built-in functions:", dir(__builtins__))
