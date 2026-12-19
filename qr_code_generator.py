
import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H
)

def get_wifi_data():
    ssid = input("Enter Wi-Fi network name: ")
    password = input("Enter Wi-Fi password: ")
    security = input("Security type (WPA/WEP/nopass): ").upper()

    if security not in ("WPA", "WEP", "NOPASS"):
        print("Invalid security type. Using WPA.")
        security = "WPA"

    # Escape special characters in Wi-Fi values
    def escape(value):
        for char in ['\\', ';', ',', ':', '"']:
            value = value.replace(char, '\\' + char)
        return value

    return (
        f"WIFI:T:{security};S:{escape(ssid)};"
        f"P:{escape(password)};;"
        if security != "NOPASS"
        else f"WIFI:T:nopass;S:{escape(ssid)};;"
    )


def get_vcard_data():
    name = input("Enter full name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    organization = input("Enter organization: ")

    return (
        "BEGIN:VCARD\n"
        "VERSION:3.0\n"
        f"FN:{name}\n"
        f"ORG:{organization}\n"
        f"TEL:{phone}\n"
        f"EMAIL:{email}\n"
        "END:VCARD"
    )


def get_content():
    print("\nChoose QR Code Type:")
    print("1. Text")
    print("2. Website URL")
    print("3. Wi-Fi Credentials")
    print("4. Contact Details (vCard)")

    choice = input("Enter choice (1-4): ")

    if choice == "1":
        return input("Enter your text: ")

    elif choice == "2":
        url = input("Enter website URL: ")
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        return url

    elif choice == "3":
        return get_wifi_data()

    elif choice == "4":
        return get_vcard_data()

    else:
        raise ValueError("Invalid QR code type selected.")


def generate_qr():
    print("\n===== QR CODE GENERATOR =====")

    data = get_content()

    print("\nError Correction Levels:")
    print("L - Low (7%)")
    print("M - Medium (15%)")
    print("Q - Quartile (25%)")
    print("H - High (30%)")

    level = input("Choose correction level (L/M/Q/H): ").upper()

    error_levels = {
        "L": ERROR_CORRECT_L,
        "M": ERROR_CORRECT_M,
        "Q": ERROR_CORRECT_Q,
        "H": ERROR_CORRECT_H
    }

    if level not in error_levels:
        level = "M"

    foreground = input("Enter QR foreground color (black): ")
    background = input("Enter background color (white): ")

    border = int(input("Enter border thickness (minimum 4): "))

    if border < 4:
        raise ValueError("Border thickness must be at least 4.")

    qr = qrcode.QRCode(
        version=None,
        error_correction=error_levels[level],
        box_size=10,
        border=border
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color=foreground,
        back_color=background
    ).convert("RGB")

    print("\nChoose image format:")
    print("1. PNG")
    print("2. JPEG")

    image_format = input("Enter choice (1/2): ")

    if image_format == "1":
        filename = input("Enter filename (without extension): ")
        image.save(filename + ".png", format="PNG")
        print("QR Code saved as", filename + ".png")

    elif image_format == "2":
        filename = input("Enter filename (without extension): ")
        image.save(filename + ".jpg", format="JPEG")
        print("QR Code saved as", filename + ".jpg")

    else:
        raise ValueError("Invalid image format selected.")


if __name__ == "__main__":
    try:
        generate_qr()
    except (ValueError, TypeError) as error:
        print("Error:", error)
    except Exception as error:
        print("Something went wrong:", error)
