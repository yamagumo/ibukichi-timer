import random
import time
import sys
import os
from win11toast import toast

# PyInstaller で exe 化された場合の画像パス
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(__file__)

icon_path = os.path.join(base_path, "4_20241024153317.png")

while True:
    # 1〜10秒のランダム待機
    wait_seconds = random.randint(1, 3600)

    # 現在時刻取得
    now = time.strftime("%H:%M:%S")

    # 通知
    toast(
        "ｺﾏﾂｲﾌﾞｷbot",
        f"ｺﾏﾂｲﾌﾞｷbotが {now} をお知らせするよ！",
        icon=icon_path,
        duration="short"
    )

    # 次の通知まで待機
    time.sleep(wait_seconds)
