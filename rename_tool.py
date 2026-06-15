# 指定した文字列をファイル名から削除するツール

import os
import argparse

# コマンドライン引数の設定
parser = argparse.argumentparser()

# 対象フォルダ（例：NVM）
parser.add_argument("path")

# 削除したい文字列（例：26c、Autoなど）
parser.add_argument("remove")

# 入力値を取得
args = parser.parse_args()

# 入力内容を表示（確認用）
print("PATH:", args.path)
print("REMOVE:", args.remove)

# フォルダの中のファイル一覧を取得
files = os.listdir(args.path)

# 1つずつ処理
for f in files:
    print(f)
    
    # フルパスを作成
    full_path = os.path.join(args.path, f)
    
    # フォルダではなくファイルのみ対象
    if os.path.isfile(full_path):
        print("ファイル:", f)
        
        # ファイル名から指定文字を削除して新しい名前を作る
        new_name = f.replace(args.remove, "")
        
        # 名前が変わった場合だけ処理
        if new_name != f:
            print(f"{f} -> {new_name}")
            
            old_path = full_path
            new_path = os.path.join(args.path, new_name)
            
            # 比較用（WinMerge）なので既に存在する場合は削除して上書き
            if os.path.exists(new_path):
                os.remove(new_path)
                
            # ファイル名変更
            os.rename(old_path, new_path)
