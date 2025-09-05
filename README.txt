# カエルタイピング（グローバル版）

Windows全体でタイピングするたびにカエルの鳴き声（kaeru.mp3）が鳴るPythonアプリです。

## 必要なもの
- Python 3.x
- ライブラリ: keyboard, pygame
- 鳴き声ファイル: （同じフォルダに置く）

## インストール
コマンドプロンプトで以下を実行：

    pip install keyboard pygame

## 使い方
1. このフォルダに kaeru.mp3 を置く（例: https://taira-komori.jpn.org/animal01.html などから入手）
2. コマンドプロンプトでこのフォルダに移動し、以下を実行：

    python kaeru_typing.py

3. 以後、Wordやブラウザなどどこでタイピングしてもカエルが鳴きます。
4. 終了は Ctrl+C で止めてください。

## 注意
- 管理者権限が必要な場合があります（うまく動かない場合は「管理者として実行」）。
- 音が鳴り続ける場合はアプリを終了してください。
