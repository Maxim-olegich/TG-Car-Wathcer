from cli import start_cli
from commands import start
import sys

def main(argv):
    if len(argv) > 1:
        if argv[1] == "start":
            start()
        else:
            print(f"Unknown command: {argv[1]}")
            sys.exit(1)
    
    else:
        start_cli()

if __name__ == "__main__":
    main(sys.argv)


