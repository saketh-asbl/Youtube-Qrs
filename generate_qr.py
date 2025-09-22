import pandas as pd
import qrcode
import os

# === Configuration ===
excel_file = "products.xlsx"
sheet_name = "Sheet1"
output_folder = "qr_codes"

# === Load Excel ===
df = pd.read_excel(excel_file, sheet_name=sheet_name)

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# === Loop through products and generate QR ===
for index, row in df.iterrows():
    product_name = str(row[1]).strip().replace(" ", "_")   # 2nd column = ProductName
    video_link = str(row[2]).strip()                       # 3rd column = YouTubeLink

    # Skip if YouTube link is empty or NaN
    if not video_link or video_link.lower() in ["nan", "none"]:
        print(f"⚠️ Skipping {product_name} (no link provided)")
        continue

    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(video_link)
    qr.make(fit=True)

    # Save QR code as image
    img = qr.make_image(fill_color="black", back_color="white")
    file_path = os.path.join(output_folder, f"{product_name}.png")
    img.save(file_path)

    print(f"✅ QR generated for {product_name}: {file_path}")

print("🎉 All QR codes generated successfully!")
