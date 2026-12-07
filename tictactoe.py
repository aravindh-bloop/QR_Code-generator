import qrcode


def main():
    show_qr()

def ask():
    link = input("enter the url you want: ")
    return link
def show_qr():
    qr = qrcode.QRCode(
        version=1,
        box_size=100,
        border=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
    )
    qr.add_data(ask())
    qr.make(fit=False)
    img=qr.make_image(fill_color = "black", back_color = "white")
    img.save("qr.png")
    img.show()

main()