import yaml
import common.config as config

# --------------------------------------------------------------------
# 共通処理
# --------------------------------------------------------------------
class COMMON:

    # --------------------------------------------------------------------
    # 引数の入力チェック（引数なし / 引数１個のみOK）
    # --------------------------------------------------------------------
    def check_argv(self, argv):

        if len(argv[1:]) > 1:
            msg = "引数は１つしか指定できません。"
            return False, None, msg

        if len(argv[1:]) == 0:
            ret = None

        if len(argv[1:]) == 1:
            if argv[-1] == "root":
                ret = argv[-1]
            else:
                msg = "引数の指定に誤りがあります。"
                return False, None, msg
        
        return True, ret, None
    
    # --------------------------------------------------------------------
    # YAMLファイルの読み込み
    # --------------------------------------------------------------------
    def get_yaml(self):

        try:
            if not config.path_yml.exists():
                msg = "yamlファイルが存在しません。"
                return False, msg
            
            with open(config.path_yml, mode = "r", encoding = "utf-8") as f:
                system = yaml.safe_load(f)

            config.aws["al"] = system["aws"]["alias"] 
            config.aws["id"] = system["aws"]["username"] 
            config.aws["pw"] = system["aws"]["password"] 
            config.aws["pwr"] = system["aws_root"]["password"] 
            config.aws["mail"] = system["aws_root"]["mail"] 
            
            return True, None
        
        except Exception as e:
            msg = f"例外エラーが発生しました。：{e}"
            return False, msg
        finally:
            None
    
