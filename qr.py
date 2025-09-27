import qrcode
from PIL import Image

def generate_qr_code_with_logo(link, logo_path=None, filename="qrcode.png"):
    # Création du QR code
    qr = qrcode.QRCode(
        version=4,  # augmente pour supporter plus de données
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # H = meilleure tolérance aux erreurs (utile pour logo)
        box_size=10,
        border=4,
    )
    qr.add_data(link)
    qr.make(fit=True)

    # Génération du QR code de base
    img_qr = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    if logo_path:
        try:
            logo = Image.open(logo_path)

            # Redimensionner le logo (20% de la taille du QR code)
            qr_width, qr_height = img_qr.size
            logo_size = qr_width // 4
            logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

            # Positionner le logo au centre
            pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
            img_qr.paste(logo, pos, mask=logo if logo.mode == "RGBA" else None)

        except Exception as e:
            print(f"⚠️ Impossible d’ajouter le logo : {e}")

    # Sauvegarde du QR code final
    img_qr.save(filename)
    print(f"✅ QR code généré avec succès : {filename}")


if __name__ == "__main__":
    lien = input("Entre le lien que tu veux transformer en QR code : ")
    logo_path = input("Chemin de l'image/logo à insérer (laisser vide si aucun) : ").strip()

    if logo_path == "":
        logo_path = None

    generate_qr_code_with_logo(lien, logo_path, "mon_qrcode_logo.png")


# ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓██████▓▒░░▒▓███████▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓██████▓▒░  ░▒▓██████▓▒░   ░▒▓█▓▒░  ░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓█▓▒░         ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
# ░▒▓████████▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒