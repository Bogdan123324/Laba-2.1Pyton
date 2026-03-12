import os
import hashlib
from collections import defaultdict

def compute_md5(file_path, blocksize=65536):
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, 'rb') as f:
            for block in iter(lambda: f.read(blocksize), b''):
                hash_md5.update(block)
        return hash_md5.hexdigest()
    except Exception as e:
        print(f"Ошибка чтения {file_path}: {e}")
        return None

def find_duplicates(root_dir):
    hash_map = defaultdict(list)
    for dirpath, _, filenames in os.walk(root_dir):
        for fname in filenames:
            full = os.path.join(dirpath, fname)
            h = compute_md5(full)
            if h:
                hash_map[h].append(full)
    return {h: paths for h, paths in hash_map.items() if len(paths) > 1}

target = input("Введите путь к директории для поиска дубликатов: ").strip()
if not target:
    target = '.'

if not os.path.isdir(target):
    print(f"Ошибка: '{target}' не является директорией.")
else:
    print(f"Сканирование {target} ...")
    duplicates = find_duplicates(target)
    if duplicates:
        print("\nНайденные группы дубликатов:")
        for h, paths in duplicates.items():
            print(f"\nХеш MD5: {h}")
            for p in paths:
                print(f"  {p}")
    else:
        print("Дубликаты не найдены.")

input("\nНажмите Enter для выхода...")  