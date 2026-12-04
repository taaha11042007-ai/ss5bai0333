SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    return [parcel[:] for parcel in SAMPLE_PARCELS]


def clean(text):
    if text == "":
        return ""

    char = text[0]

    if char == " " or char == "-":
        return clean(text[1:])

    if "a" <= char <= "z":
        char = chr(ord(char) - 32)

    return char + clean(text[1:])


def luhn_sum(digits, double):
    if digits == "":
        return 0

    value = int(digits[-1])

    if double:
        value = value * 2
        if value > 9:
            value -= 9

    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    if len(body) != 9 or not body.isdigit():
        raise ValueError("9 chữ số đầu phải gồm đúng 9 chữ số")

    total = luhn_sum(body, True)
    digit = (10 - total % 10) % 10

    return body + str(digit)


def normalize(text):
    code = clean(text)

    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        return False

    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    if len(codes) == 0:
        return []

    original = codes[0].strip()

    try:
        code = normalize(original)
        valid = is_valid(code)
    except ValueError:
        valid = False

    remaining = invalid_codes(codes[1:])

    if valid:
        return remaining

    return [original] + remaining


def receive(parcels, code_text, name):
    code = normalize(code_text)

    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    if name.strip() == "":
        raise ValueError("Người nhận không được để trống")

    def find_parcel(index):
        if index >= len(parcels):
            return False

        if parcels[index][0] == code:
            return True

        return find_parcel(index + 1)

    if find_parcel(0):
        raise ValueError(f"Mã {code} đã được nhận")

    parcel = [code, name.strip()]
    parcels.append(parcel)

    return parcel