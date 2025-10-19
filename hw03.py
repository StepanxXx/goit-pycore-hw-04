import sys
from colorama import Fore, Style
from pathlib import Path

def print_folder(name: str, depth: int):
    print(f"{Fore.CYAN}{" " * depth * 4}{name}{Style.RESET_ALL}")


def print_file(name: str, depth: int):
    print(f"{Fore.YELLOW}{" " * depth * 4}{name}{Style.RESET_ALL}")


def print_folder_tree(path, depth = 0):

    folder = path if path is Path else Path(path)
    
    if not folder.exists():
        raise Exception(f"Folder \"{folder}\" was not exists.")
    
    if not folder.is_dir():
        raise Exception(f"\"{folder}\" was not a folder.")
    
    absolute_path = folder if folder.is_absolute() else folder.absolute()

    print_folder(absolute_path.name, depth)
    
    for item in absolute_path.iterdir():
        if item.is_dir():
            print_folder_tree(folder / item, depth + 1)
        else:
            print_file(item.name, depth + 1)

def main():
    if (len(sys.argv) < 2): return
    print_folder_tree(sys.argv[1])



if __name__ == "__main__" :
    main()