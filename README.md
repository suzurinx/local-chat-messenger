# Local Chat Messenger

## 概要
このプロジェクトは、Pythonのソケット通信を利用した、ローカル環境で動作するシンプルなチャットシステムです。

## 特徴
* **UNIXドメインソケット**を使用したローカル通信。
* **Fakerライブラリ**を活用し、サーバー側でランダムな日本語の応答を生成。
* 仮想環境（venv）によるクリーンな実行環境。

## 使い方
1. 仮想環境の構築と起動
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install faker

### 2. 実行手順
サーバーとクライアントをそれぞれ別のターミナルで起動します。

**[ターミナル1：サーバー側]**
```bash
# 仮想環境に入ってから起動
source .venv/bin/activate
python3 server.py
```

**[ターミナル2:クライアント側]**
```Bash
# 仮想環境に入ってから起動
source .venv/bin/activate
python3 client.py
```

### 3. プログラムの終了方法
サーバー側のターミナルで以下のキーを押すと、プログラムを終了できます。

* **Ctrl + C** (コントロールキーを押しながらC)

プログラムを終了した後は、ディレクトリ内に作成された `server_socket.sock` は自動で削除されます。