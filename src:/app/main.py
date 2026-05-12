from database import create_database
from gui import start_gui


def main():
    create_database()
    start_gui()


if __name__ == "__main__":
    main()