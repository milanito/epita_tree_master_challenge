import importlib, os
def run():
    print("\033[1m--- EPITA ALGO CHECKER ---\033[0m")
    for i in range(1, 8):
        try:
            m = importlib.import_module(f'ex{i}')
            with open(f'ex{i}.py', 'r') as f:
                if 'pass' in f.read(): raise Exception
            print(f"Exercice {i} : \033[92m[DÉTECTÉ]\033[0m ✅")
        except:
            print(f"Exercice {i} : \033[91m[À FAIRE]\033[0m ❌")
            break
if __name__ == '__main__': run()