import os

# Create pipe
r, w = os.pipe()   # creates pipe with read and write descriptors

pid = os.fork()    # creates child process

if pid > 0:
    # Parent process
    os.close(r)                 # parent doesn't read
    os.write(w, b"Hello from parent")
    os.close(w)

else:
    # Child process
    os.close(w)                 # child doesn't write
    msg = os.read(r, 1024)
    print("Child received:", msg.decode())
    os.close(r)
