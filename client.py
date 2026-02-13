import sys
import socket

def start_client():
    server_address = './server_socket.sock'
    client_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)

    print("サーバーに接続しています。")

    try:
        client_socket.connect(server_address)
    except socket.error as err:
        print(f"エラーが発生しました。: {err}")
        sys.exit(1) # 1はエラーが発生して終了することをOSに伝える

    try:
        print("名前、住所、電話番号、いずれかを入力するとFakerの出力を得られます。")
        message = input("> ")

        client_socket.sendall(message.encode("utf-8"))

        data = client_socket.recv(1024)
        print(f"サーバーからの回答: {data.decode("utf-8")}")
    finally:
        print("接続を終了します。")
        client_socket.close()

if __name__ == "__main__":
    start_client()