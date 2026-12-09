import socket
import pyperclip

def get_local_ipv4():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
<<<<<<< HEAD
        try:
                s.connect(("8.8.8.8", 80))
                        ip = s.getsockname()[0]
                            finally:
                                    s.close()
                                        return ip

                                        local_ip = get_local_ipv4()

                                        # Copy to clipboard
                                        pyperclip.copy(local_ip)

                                        print(f"Local IPv4 Address ({local_ip}) copied to clipboard!")
                
=======
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()
    return ip

local_ip = get_local_ipv4()

# Copy to clipboard
pyperclip.copy(local_ip)

print(f"Local IPv4 Address ({local_ip}) copied to clipboard!")
>>>>>>> 8a589654ee4bc864848a911bd6e7e778ae300194
