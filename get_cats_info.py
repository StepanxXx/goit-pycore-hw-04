def get_cats_info(path: str) -> list[dict]:
    cats = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file :  
                cat_list = line.split(',')
                cat = {"id": cat_list[0], "name": cat_list[1], "age": cat_list[2].strip()}
                cats.append(cat)  
        return cats
    
    except FileNotFoundError:
        raise FileNotFoundError("Error: The file {path} was not found.")
    
    except Exception as e:
        raise Exception(f"An unexpected error occurred: {e}")


if __name__ == "__main__" :
    cats_info = get_cats_info("path/to/cats_file.txt")
    print(cats_info)