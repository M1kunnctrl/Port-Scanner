import socket

# Ask user for target IP or domain
target = input("Enter target IP or domain: ")

print(f"\nScanning target: {target}\n")

# List to store open ports
open_ports = []

# Scan common ports (1–1024)
for port in range(1, 1025):
    try:
        # Create socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set timeout so it doesn't hang too long
        socket.setdefaulttimeout(0.5)

        # Try to connect to the port
        result = s.connect_ex((target, port))

        # If result is 0, port is open
        if result == 0:
            open_ports.append(port)

        # Close socket connection
        s.close()

    except KeyboardInterrupt:
        print("\nScan interrupted by user")
        break

    except socket.gaierror:
        print("Hostname could not be resolved")
        break

    except socket.error:
        print("Could not connect to server")
        break

# Print results
print("\nOpen Ports:")
if open_ports:
    for port in open_ports:
        print(f"Port {port} is open")
else:
    print("No open ports found")
