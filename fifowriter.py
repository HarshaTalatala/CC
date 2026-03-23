with open("/tmp/myfifo", "w") as fifo:
    fifo.write("Hello through FIFO")
