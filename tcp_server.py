from socket import*

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

while True:
	connectionSocket, addr = serverSocket.accept()
	print(f"Connection established with {addr}")

	sentence = connectionSocket.recv(1024).decode()
	print(f"Received from client: {sentence}")

	capitalizedSentence = sentence.upper()
	connectionSocket.send(capitalizedSentence.encode())
	print(f"Sent back: {capitalizedSentence}")

	connectionSocket.close()
	print("Connection closed, waiting for next client...\n")
