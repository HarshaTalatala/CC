with open("/tmp/myfifo", "r") as fifo:
    print("Reader received:", fifo.read())
