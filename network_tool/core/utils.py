def ip_address():
    while True:
        binary_input = input("enter IP address: ")
        if len(binary_input) != 10:
            print("must to be 10 digits.")
            continue
        return binary_input

def subnet_masc():
    while True:
        subnet_masc = input("enter subnet nasc(e.g: 255.255.255.192: )")
        if subnet_masc[0]> "255" or subnet_masc[1] > "255" or subnet_masc[2] > "255" or subnet_masc[3] > "255":
            print("The number must be between 0-255.")
            continue

def get_network_address(prefix):
    network = "1" * prefix
    host = "0" * (32 - network)
    return network, host

def get_broadcast(ip,prefix):
    pass

def get_class(octat):
    octat = int(octat)
    if 0 <= octat <= 127:
        return "A"
    elif 128 <= octat <= 191:
        return "B"
    elif 192 <= octat <= 223:
        return "C"
    else:
        return "not in class"

