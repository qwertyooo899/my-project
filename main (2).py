from storage import JsonStorage
from services import Library
from cli import run

if __name__ == "__main__":
    run(Library(JsonStorage()))
