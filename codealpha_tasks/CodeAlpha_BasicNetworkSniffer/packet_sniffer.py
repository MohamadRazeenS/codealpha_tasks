from scapy.all import *

packet_count = 0

def packet_analysis(packet):
    global packet_count
    packet_count += 1

    if packet.haslayer(IP):

        print("\n" + "=" * 50)
        print("Packet Number :", packet_count)
        print("Source IP     :", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        # Display protocol name
        if packet.haslayer(TCP):
            print("Protocol      : TCP")
        elif packet.haslayer(UDP):
            print("Protocol      : UDP")
        elif packet.haslayer(ICMP):
            print("Protocol      : ICMP")
        else:
            print("Protocol      :", packet[IP].proto)

        # Display payload if available
        if packet.haslayer(Raw):
            print("Payload:")
            try:
                print(packet[Raw].load.decode('utf-8', errors='ignore'))
            except:
                print(packet[Raw].load)
        else:
            print("Payload       : No Payload")

# Capture 100 packets
sniff(prn=packet_analysis, count=10)
