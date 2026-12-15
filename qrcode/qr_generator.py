import qrcode as qr

text = "We are developers"

code = qr.make(text)
code.save("Picture.png")
print("qr code created!")
