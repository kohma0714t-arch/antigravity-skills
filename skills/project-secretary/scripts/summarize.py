import subprocess
import os
import sys
import datetime

def get_git_diff():
    try:
        # ステージングされている変更
        staged = subprocess.check_output(["git", "diff", "--cached"], stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        # ステージングされていない変更
        unstaged = subprocess.check_output(["git", "diff"], stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        return staged, unstaged
    except Exception:
        return "", ""

def get_git_log(days=1):
    try:
        # 直近N日間のコミット
        log = subprocess.check_output([
            "git", "log", 
            f"--since={days} day ago", 
            "--oneline", 
            "--decorate"
        ], stderr=subprocess.DEVNULL).decode('utf-8', errors='ignore')
        return log
    except Exception:
        return ""

def get_recent_files(directory, days=1):
    recent_files = []
    now = datetime.datetime.now()
    delta = datetime.timedelta(days=days)
    
    # 探索対象外のフォルダ
    exclude_dirs = {'.git', '.gemini', 'node_modules', '__pycache__', 'venv', '.venv'}
    
    for root, dirs, files in os.walk(directory):
        # 除外ディレクトリをスルー
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            filepath = os.path.join(root, file)
            try:
                mtime = datetime.datetime.fromtimestamp(os.path.getmtime(filepath))
                if now - mtime < delta:
                    recent_files.append((filepath, mtime))
            except Exception:
                continue
                
    # 更新日時順にソートして返却
    recent_files.sort(key=lambda x: x[1], reverse=True)
    return recent_files

def main():
    # 引数で日数を指定可能にする（デフォルト1日）
    days = 1.0
    if len(sys.argv) > 1:
        try:
            days = float(sys.argv[1])
        except ValueError:
            pass
            
    print("=== PROJECT SUMMARY DATA ===")
    print(f"Target Period: Last {days} days")
    print(f"Current Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 1. Git Status & Log
    staged, unstaged = get_git_diff()
    log = get_git_log(days)
    
    print("--- Git Commits (Recent) ---")
    if log.strip():
        print(log)
    else:
        print("No recent commits.")
    print()
    
    print("--- Git Diff (Staged Changes) ---")
    if staged.strip():
        print(staged[:5000]) # 巨大な差分を避けるために制限
        if len(staged) > 5000:
            print("... (truncated)")
    else:
        print("No staged changes.")
    print()
    
    print("--- Git Diff (Unstaged Changes) ---")
    if unstaged.strip():
        print(unstaged[:5000])
        if len(unstaged) > 5000:
            print("... (truncated)")
    else:
        print("No unstaged changes.")
    print()
    
    # 2. Recent Modified Files
    cwd = os.getcwd()
    recent_files = get_recent_files(cwd, days)
    print("--- Recently Modified Files ---")
    if recent_files:
        for path, mtime in recent_files[:20]: # 最大20件
            rel_path = os.path.relpath(path, cwd)
            print(f"- {rel_path} (Modified: {mtime.strftime('%Y-%m-%d %H:%M:%S')})")
    else:
        print("No recently modified files found.")
    print()

if __name__ == "__main__":
    main()
