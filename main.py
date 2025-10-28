# main.py

def to_upper(name):
    """Converts a string to uppercase."""
    return name.upper()

def say_hello(name):
    """Prints a greeting."""
    print(f'Hello, {name}')

if __name__ == '__main__':
    name = 'Adesh'
    say_hello(name)
    up = to_upper(name)
    print(up)