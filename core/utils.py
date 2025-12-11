def input_ip():
    ip = input('Enter your IP:\n')
    return ip


def split_IP():
    ip = input_ip()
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


def get_IP():
    ip = check_range_IP()
    return ip


#################################
def get_mask():
    count = 0
    print('Please enter a mask')
    mask = check_range_IP()
    for i in range(len(mask)):
        if mask[i] != '255':
            return count, mask[i]
        elif mask[3] == '255':
            return count, mask[3]
        count += 1


def decimal_to_binary():
    num = int(get_mask()[1])
    print(num)
    bin = ''
    while num:
        bin = str(num % 2) + bin
        num //= 2
    while len(bin) < 8:
        bin = '0' + bin
    return bin


def right_left_mask():
    mask = decimal_to_binary()
    count = 0
    for i in range(len(mask)):
        if mask[i] == '1':
            count += 1
    return count


def cidr_mask():
    count = get_mask()[0]
    print(count)
    if count == '0':
        count = 1
    cidr = 8 * count + right_left_mask()
    return cidr


print(cidr_mask())


def write_to_file():
    file = open('subnet_info_192.168.10.130_212797740.txt', 'w')
    with open('subnet_info_192.168.10.130_212797740.txt') as f:
        file.write('')
