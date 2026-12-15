# Import module
import wifi_qrcode_generator.generator

qr_code = wifi_qrcode_generator.generator.wifi_qrcode(
    ssid=' WiFi Name', hidden=False, authentication_type='WPA', password='Password'
)

qr_code.print_ascii()

qr_code.make_image().save('qr.png')

print("Qr code created!")