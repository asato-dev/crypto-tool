# ==============================
# Caesar暗号
# ==============================

def caesar_encrypt(text, shift):
    """
    text  : 暗号化したい文字列
    shift : 何文字ずらすか（例: 3）
    """
    result = ""

    for char in text:
        if char.isalpha():
            # 大文字か小文字かで基準点を変える
            # ord() でASCIIコードの数値に変換し、基準点を引くことで
            # アルファベット上の0〜25の位置に変換する
            base = ord("A") if char.isupper() else ord("a")

            # (数値 - 基準点 + shift) % 26 で26文字を円状に循環させる
            # 最後に基準点を足して元の大文字・小文字の範囲に戻す
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            # アルファベット以外（スペース・数字・記号）はそのまま
            result += char

    return result


def caesar_decrypt(text, shift):
    # 復号はずらす方向を逆にするだけ
    return caesar_encrypt(text, -shift)