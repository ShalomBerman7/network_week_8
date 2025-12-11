def get_IP():
    ip = input('Enter your IP:\n')
    return ip


def split_IP():
    ip = get_IP()
    split_ip = ip.split('.')
    return split_ip


def check_len_IP():
    ip = split_IP()
    while len(ip) != 4:
        print('Please enter a IPv4 address')
        ip = split_IP()
    return ip


def check_IP_is_number():
    ip = check_len_IP()
    for i in range(len(ip)):
        while not ip[i].isdigit():
            print('please enter a valid IP')
            ip = check_len_IP()
    return ip


def check_range_IP():
    ip = check_IP_is_number()
    for i in range(len(ip)):
        while int(ip[i]) < 0 or int(ip[i]) > 255:
            print('please enter a valid IP between 0 and 255')
            ip = check_IP_is_number()
    return ip

def mesh_mask():
    mask = check_range_IP()


print(check_range_IP())
