# グローバル変数を設定するファイル
from pathlib  import Path

path_yml                   = Path(r"C:\vagrant\aws\common\SYSTEM.yaml")      # YAMLファイルのパス
driver                     = None                                            # Seleniumドライバー

# AWSのログイン変数
aws = {"al"           : None,                    # alias
       "id"           : None,                    # ID
       "pw"           : None,                    # PWD
       "mail"         : None,                    # mail
       "pwr"          : None}                    # PWD
