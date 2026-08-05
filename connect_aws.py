# SeleniumでAWSにログインするツールです

import time
import sys
import io

from selenium                           import webdriver
from selenium.webdriver.chrome.options  import Options
from selenium.webdriver.common.by       import By
from selenium.webdriver.support.ui      import WebDriverWait
from selenium.webdriver.support         import expected_conditions as EC
from selenium.common.exceptions         import TimeoutException

import common.common as COM
import common.config as config

# --------------------------------------------------------------------
# メイン処理
# --------------------------------------------------------------------
class PROC_MAIN:

    # ----------------------------------------------------------------
    # 初期処理
    # ----------------------------------------------------------------
    def init_selenium():
        try:
            options = Options()
            options.add_experimental_option("detach", True)
            options.add_argument("--log-level=1")
            options.add_experimental_option("excludeSwitches", ["enable-logging"])

            driver = webdriver.Chrome(options=options)
            config.driver = driver

            config.driver.get("https://us-west-2.signin.aws.amazon.com/oauth?client_id=arn%3Aaws%3Asignin%3A%3A%3Aconsole%2Fcanvas&code_challenge=yTQ-EK646ctlzUOhjcRrZ3rx33I9uqoBTesRFR6y3ks&code_challenge_method=SHA-256&response_type=code&redirect_uri=https%3A%2F%2Fus-west-2.console.aws.amazon.com%2Fconsole%2Fhome%3Fca-oauth-flow-id%3D6784%26hashArgs%3D%2523%26isauthcode%3Dtrue%26region%3Dus-west-2%26state%3DhashArgsFromTB_us-west-2_0878ff22ef0e996b")
            time.sleep(2.0)
            return True, None
        
        except Exception as e:
            msg = f"例外エラーが発生しました。：{e}"
            return False, msg
        finally:
            None

    # ----------------------------------------------------------------
    # ログイン処理（管理者）
    # ----------------------------------------------------------------
    def disp_login_root():
        try:
            wait = WebDriverWait(config.driver, 10)

            # Sign in using root user email
            root_signin_button = wait.until(
                EC.element_to_be_clickable((By.ID, "root_account_signin"))
            )
            time.sleep(0.2)
            root_signin_button.click()
            time.sleep(0.2)

            # Email Address
            resolving_input = wait.until(
                EC.presence_of_element_located((By.ID, "resolving_input"))
            )
            time.sleep(0.2)
            resolving_input.clear()
            time.sleep(0.2)
            resolving_input.send_keys(config.aws["mail"])  # 実際のメールアドレスに置き換えてください
            time.sleep(0.2)

            # Nextボタン
            next_button = wait.until(
                EC.element_to_be_clickable((By.ID, "next_button"))
            )
            time.sleep(0.2)
            next_button.click()
            time.sleep(1.0)

            # Password
            password_input = wait.until(
                EC.presence_of_element_located((By.ID, "password"))
            )
            time.sleep(0.2)
            password_input.clear()
            time.sleep(0.2)
            password_input.send_keys(config.aws["pwr"])  
            time.sleep(1.0)

            # Show password
            label = config.driver.find_element(By.CSS_SELECTOR, '[data-testid="showPassword"]')
            label.click()
            time.sleep(1.0)

            # Signin
            signin_button = wait.until(
                EC.element_to_be_clickable((By.ID, "signin_button"))
            )
            time.sleep(0.2)
            signin_button.click()
            time.sleep(0.2)

            return True, None
            
        except Exception as e:
            msg = f"例外エラーが発生しました。：{e}"
            return False, msg
        finally:
            None
            
    # ----------------------------------------------------------------
    # ログイン処理（ユーザー）
    # ----------------------------------------------------------------
    def disp_login(language):
            
        try:
            time.sleep(1.0)
            wait = WebDriverWait(config.driver, 5)

            if language == "japanese":

                # 言語メニューを選択
                trigger_button = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="language-menu"] button'))
                )
                time.sleep(0.2)
                trigger_button.click()
                time.sleep(0.2)

                # 言語メニュー－日本語を選択
                japanese_option = wait.until(
                    EC.element_to_be_clickable((By.XPATH, '//ul[@role="menu"]//*[contains(text(), "日本語")]'))
                )
                time.sleep(0.2)
                japanese_option.click()
                time.sleep(2.0)
            
            # Account ID or alias
            config.driver.find_element(By.NAME, "account").send_keys(config.aws["al"])
            time.sleep(0.2)

            # IAM username
            config.driver.find_element(By.NAME, "username").send_keys(config.aws["id"])
            time.sleep(0.2)

            # Password
            config.driver.find_element(By.NAME, "password").send_keys(config.aws["pw"])
            time.sleep(1.0)
            
            # パスワードを表示する
            checkbox = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, f'[data-testid="show-password"] input[type="checkbox"]')
                )
            )
            time.sleep(0.2)
            if not checkbox.is_selected():
                config.driver.find_element(By.CSS_SELECTOR, f'[data-testid="show-password"]').click()
                time.sleep(0.2)
            
            # 「Sign in」ボタン
            signin_button = WebDriverWait(config.driver, 10).until(
                EC.element_to_be_clickable((By.ID, "signin_button"))
            )
            time.sleep(1.0)
            signin_button.click()
            time.sleep(2.0)
            
            # 認証エラーが発生すれば中断
            ret, msg = PROC_MAIN.check_sigin()
            if not ret: 
                return False, msg
            
            time.sleep(0.3)

            # Unauthorized「Sign in」ボタン
            signin_link = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href="https://console.aws.amazon.com/console/home?region=us-east-1"]'))
            )
            time.sleep(0.3)
            signin_link.click()
            time.sleep(0.3)

            msg = "認証に失敗しました。IDかパスワードに誤りがあります。"
            return False, msg

        except TimeoutException as e:
            return True, None
        except Exception as e:
            msg = f"例外エラーが発生しました。：{e}"
            return False, msg
        finally:
            None

    # ----------------------------------------------------------------
    # Siginチェック（認証確認）
    # ----------------------------------------------------------------
    def check_sigin():
        try:
            # 認証エラーが発生したかどうか
            WebDriverWait(config.driver, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//div[contains(@class, "awsui_header_mx3cw") and normalize-space(text())="Authentication failed"]'))
            )
            msg = "認証に失敗しました。IDかパスワードに誤りがあります。"
            return False, msg

        except TimeoutException as e:
            return True, None
        except Exception as e:
            msg = f"例外エラーが発生しました。：{e}"
            return False, msg
        finally:
            None

# --------------------------------------------------------------------
# 開発テスト用
# --------------------------------------------------------------------
class TEST_DEV:
    # ソースを標準出力する
    def disp_source():
        print(config.driver.page_source)

# 標準出力の文字コードを指定
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding = 'utf-8')

COMMON = COM.COMMON()

# --------------------------------------------------------------------
# メイン処理
# --------------------------------------------------------------------
def main():
    try:
        # 引数の入力チェック
        ret, argv, msg = COMMON.check_argv(sys.argv)
        if not ret: raise
        
        # YAMLファイルの読み込み
        ret, msg = COMMON.get_yaml()
        if not ret: raise

        # 初期処理
        ret, msg = PROC_MAIN.init_selenium()
        if not ret: raise
                
        match argv:
            case "root":
                # ログイン（管理者）
                ret, msg = PROC_MAIN.disp_login_root()

            case "" | None:
                # ログイン（ユーザー）
                # 日本語表示に切り替える場合は引数："japanese"を指定する
                ret, msg = PROC_MAIN.disp_login("japanese_")
            case _:
                ret = False

        if not ret: raise

    except Exception as e:
        print(msg)
    finally:
        None
    
# メイン処理
main()
