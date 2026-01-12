#!/usr/bin/env python3
import os
import re
import sys

base_dir = "/Users/weifengshang/learning-notes/projects/legendre_pair/papers"

def normalize_name(name):
    """规范化文件名"""
    # 替换空格为下划线
    name = name.replace(' ', '_')
    # 移除特殊字符
    name = re.sub(r'[(),;=≡λ]', '', name)
    # 移除连续的下划线
    name = re.sub(r'_+', '_', name)
    # 移除首尾下划线
    name = name.strip('_')
    return name

def collect_renames():
    """收集所有需要重命名的文件"""
    renames = []
    
    for subdir in ['articles', 'books', 'slides', 'cards']:
        dir_path = os.path.join(base_dir, subdir)
        if not os.path.exists(dir_path):
            continue
            
        for filename in os.listdir(dir_path):
            if not filename.endswith(('.pdf', '.md')):
                continue
                
            old_path = os.path.join(dir_path, filename)
            if not os.path.isfile(old_path):
                continue
            
            basename, ext = os.path.splitext(filename)
            normalized = normalize_name(basename)
            
            if basename != normalized:
                new_filename = normalized + ext
                new_path = os.path.join(dir_path, new_filename)
                renames.append((old_path, new_path, subdir, filename, new_filename))
    
    return renames

def main():
    renames = collect_renames()
    
    if not renames:
        print("✓ 所有文件名已规范化")
        return
    
    print(f"=== 文件重命名计划 ({len(renames)} 个文件) ===\n")
    
    for old_path, new_path, subdir, old_name, new_name in renames:
        print(f"[{subdir}]")
        print(f"  旧: {old_name}")
        print(f"  新: {new_name}")
        print()
    
    if '--execute' in sys.argv:
        print("=== 开始执行重命名 ===\n")
        for old_path, new_path, subdir, old_name, new_name in renames:
            try:
                os.rename(old_path, new_path)
                print(f"✓ {old_name} → {new_name}")
            except Exception as e:
                print(f"✗ {old_name}: {e}")
        print("\n=== 完成 ===")
    else:
        print("如需执行，运行: python3 /tmp/normalize_filenames.py --execute")

if __name__ == '__main__':
    main()
