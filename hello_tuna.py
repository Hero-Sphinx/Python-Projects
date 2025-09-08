# Author: Abdullahi Salami
# Reference: Python 3 tutorial & PEP 8/PEP 257 style (see full IEEE refs in report)

"""hello_tuna.py
A tiny program demonstrating:
 - prints "Hello Tuna Fish!"
 - prints language and version
 - prints the author's name as appeared on ACSIS
Docstring style: PEP 257 (summary line + optional details).
"""

import sys

def main():
    """Print the required three lines to the console.

    Output:
        Hello Tuna Fish!
        Python <full version string>
        Abdullahi Salami
    """
    print("Hello Tuna Fish!")
    # sys.version gives full interpreter version (e.g., '3.11.4 (tags/...)')
    print("Python", sys.version.split()[0])
    print("Author: Abdullahi Salami")

if __name__ == "__main__":
    main()
