from decimal import getcontext, Decimal

def total_salary(path: str) -> tuple:
    getcontext().prec = 20
    total = Decimal(0)
    amount = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file :  
                salary = Decimal(line.split(',')[-1])
                total += salary
                amount += 1    
        return (float(total), float(total if amount == 0 else total/amount))
    
    except FileNotFoundError:
        raise FileNotFoundError("Error: The file {path} was not found.")
    
    except Exception as e:
        raise Exception(f"An unexpected error occurred: {e}")


if __name__ == "__main__" :
    total, average = total_salary("path/to/salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")