import random
import time
import platform
import subprocess
import os

# 通知関数
def notify(title, message, icon=None):
    system = platform.system()
    
    if system == "Windows":
        # Windows は win11toast を利用
        try:
            from win11toast import toast
            toast(title, message, icon=icon, duration="short")
        except ImportError:
            print("win11toast が必要です: pip install win11toast")
    elif system == "Darwin":
        # macOS は osascript 経由で通知
        cmd = f'display notification "{message}" with title "{title}"'
        subprocess.run(["osascript", "-e", cmd])
    elif system == "Linux":
        # Linux は notify-send を利用
        cmd = ["notify-send", title, message]
        if icon:
            cmd.extend(["-i", icon])
        subprocess.run(cmd)
    else:
        print(f"{title}: {message}")

# アイコン（Windows と Linux で使用可能）
icon_path = os.path.join(os.path.dirname(__file__), "4_20241024153317.png")

while True:
    # 1〜10秒のランダム待機
    wait_seconds = random.randint(1, 10)
    
    now = time.strftime("%H:%M:%S")
    notify("ｺﾏﾂｲﾌﾞｷbot", f"ｺﾏﾂｲﾌﾞｷbotが {now} をお知らせするよ！", icon=icon_path)
    
    time.sleep(wait_seconds)
