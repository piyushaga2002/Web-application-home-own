import sys
try:
    import fitz
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "PyMuPDF"])
    import fitz

import os

pdf_path = "Ballu Chatte Wala.pdf"
try:
    doc = fitz.open(pdf_path)
    page = doc[0]
    image_list = page.get_images()

    if image_list:
        xref = image_list[0][0]
        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]
        with open("logo.png", "wb") as f:
            f.write(image_bytes)
        print("Logo successfully extracted as logo.png from the embedded image.")
    else:
        pix = page.get_pixmap(dpi=300)
        pix.save("logo.png")
        print("Logo successfully extracted as logo.png by rendering the PDF page.")
except Exception as e:
    print(f"Error: {e}")
