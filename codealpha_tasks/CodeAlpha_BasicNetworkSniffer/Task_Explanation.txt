# Task 1 – Packet Sniffer Using Scapy (Working Explanation)

This project demonstrates the basic concepts of network packet analysis using Python and the Scapy library. The program captures live network traffic flowing through the system and analyzes each packet to display important network information.

### Working of the Program

1. The program starts capturing live network packets using Scapy's `sniff()` function.
2. Each captured packet is checked to determine whether it contains an IP layer.
3. If an IP layer is found, the program extracts and displays:

   * Packet Number
   * Source IP Address
   * Destination IP Address
   * Protocol (TCP, UDP, or ICMP)
   * Payload (if available)
4. This process continues until the specified number of packets has been captured.

### Understanding the Output

* **Packet Number:** Indicates the sequence in which packets were captured.
* **Source IP:** The IP address of the device that sent the packet.
* **Destination IP:** The IP address of the device receiving the packet.
* **Protocol:** Identifies the communication protocol being used.

  * **TCP:** Reliable communication (e.g., web browsing, file transfers).
  * **UDP:** Fast communication (e.g., DNS requests, video streaming).
  * **ICMP:** Network diagnostics (e.g., the `ping` command).
* **Payload:** Displays the actual data being carried by the packet whenever it is available and readable.

### Using the Program

1. Run the program with administrator privileges.
2. Perform network activities such as opening websites, running `ping google.com`, or browsing the internet.
3. Observe the captured packets in the terminal.
4. Compare the protocol and IP addresses with the activity you performed to understand how network communication takes place.

This project provides a practical introduction to packet sniffing and helps understand how devices communicate over a network. It also demonstrates the role of different network protocols in everyday internet communication.
