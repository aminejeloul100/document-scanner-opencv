import tkinter as tk
from tkinter import filedialog
import cv2
import numpy as np
import imutils
from imutils.perspective import four_point_transform

# ========================
# Variables globales
# ========================
image_path = None
scanned_image = None

# ========================
# Trier les points
# ========================
def order_points(pts):
    rect = np.zeros((4, 2), dtype="float32")

    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]      # top-left
    rect[2] = pts[np.argmax(s)]      # bottom-right

    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]   # top-right
    rect[3] = pts[np.argmax(diff)]   # bottom-left

    return rect

# ========================
# Choisir image
# ========================
def choose_image():
    global image_path
    image_path = filedialog.askopenfilename(
        title="Choisir une image",
        filetypes=[("Images", "*.jpg *.png *.jpeg")]
    )
    print("Image choisie :", image_path)

# ========================
# SCAN FINAL (redressement)
# ========================
def scan_final():
    global scanned_image

    if image_path is None:
        print("❌ Aucune image choisie")
        return

    image = cv2.imread(image_path)
    orig = image.copy()

    # 1. Gris
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Flou
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # 3. Canny
    edges = cv2.Canny(blur, 75, 200)

    # 4. Contours
    cnts = cv2.findContours(edges.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    cnts = imutils.grab_contours(cnts)
    cnts = sorted(cnts, key=cv2.contourArea, reverse=True)

    doc = None

    for c in cnts:
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)

        if len(approx) == 4:
            doc = approx
            break

    if doc is None:
        print("❌ Document non détecté")
        return

    # ========================
    # REDRESSEMENT
    # ========================
    pts = doc.reshape(4, 2)
    rect = order_points(pts)

    scanned_image = four_point_transform(orig, rect)

    # Affichage
    cv2.imshow("Scan final", scanned_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# ========================
# Aperçu
# ========================
def preview_image():
    if image_path is None:
        print("❌ Aucune image")
        return

    image = cv2.imread(image_path)
    cv2.imshow("Aperçu", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# ========================
# Sauvegarde
# ========================
def save_image():
    if scanned_image is None:
        print("❌ Rien à sauvegarder (fait le scan d'abord)")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG", "*.png"), ("JPG", "*.jpg")],
        title="Sauvegarder le scan"
    )

    if save_path:
        cv2.imwrite(save_path, scanned_image)
        print("✅ Image sauvegardée :", save_path)

# ========================
# INTERFACE
# ========================
root = tk.Tk()
root.title("Scanner de Documents")
root.geometry("330x500")

tk.Button(root, text="1️⃣ Choisir image", command=choose_image, width=25).pack(pady=10)
tk.Button(root, text="2️⃣ Scan final", command=scan_final, width=25).pack(pady=10)
tk.Button(root, text="3️⃣ Aperçu", command=preview_image, width=25).pack(pady=10)
tk.Button(root, text="4️⃣ Sauvegarder", command=save_image, width=25).pack(pady=10)

root.mainloop()