import keyboard
import pygame
import threading
import os

# 鳴き声ファイル名
SOUND_FILE = 'kaeru.mp3.mp3'

# 音声再生の初期化
def init_sound():
    pygame.mixer.init()
    if not os.path.exists(SOUND_FILE):
        print(f'エラー: {SOUND_FILE} が見つかりません。')
        exit(1)
    pygame.mixer.music.load(SOUND_FILE)

# 音声再生関数（重複再生防止）
def play_sound():
    if not pygame.mixer.music.get_busy():
        pygame.mixer.music.play()
    else:
        # 再生中なら一度止めて最初から鳴らす
        pygame.mixer.music.stop()
        pygame.mixer.music.play()

def on_key_event(e):
    # キーが押されたときのみ反応（押しっぱなしは無視）
    if e.event_type == 'down' and not e.is_keypad:
        threading.Thread(target=play_sound, daemon=True).start()

if __name__ == '__main__':
    print('カエルタイピング（グローバル版）起動中...')
    print('タイピングするたびにカエルが鳴きます。終了はCtrl+C')
    init_sound()
    keyboard.hook(on_key_event)
    keyboard.wait()  # 無限ループ
