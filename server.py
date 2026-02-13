import os
import socket
from faker import Faker


def start_server():
    faker = Faker("ja_JP")

    server_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server_address = "./server_socket.sock"

    try:
        os.unlink(server_address)
    except FileNotFoundError:
        pass

    print(f"{server_address} との通信を開始します。")

    server_socket.bind(server_address)
    server_socket.listen(1)

    try:
        while True:
            connection, client_address = server_socket.accept()
            try:
                if client_address:
                    print(f"{client_address} から接続がありました。") 
                else:
                    print("接続がありました。")

                while True:
                    data = connection.recv(1024)
                    if not data:
                        break

                    data_str = data.decode("utf-8").strip()
                    print(f"受信した語は {data_str} です.")

                    if data:
                        if data_str == "名前":
                            response = faker.name()
                        elif data_str == "住所":
                            response = faker.address()
                        elif data_str == "電話番号":
                            response = faker.phone_number()
                        else:
                            response = "名前、住所、電話番号のいずれかを送ってください。"

                        connection.sendall(response.encode("utf_8"))                   
                    
                    else:
                        print("データが途切れたため, {client_address} との通信を終了します")
                        break

            finally:
                print("接続を切断します")
                connection.close()
    finally:
        os.unlink(server_address)

if __name__ == "__main__":
    start_server()