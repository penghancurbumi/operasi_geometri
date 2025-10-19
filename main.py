import cv2
import numpy as np
import os

# ---- Load Image ----
img = cv2.imread('foto_papantulis.jpg')
clone = img.copy()
pts = []

# ---- Mouse Callback untuk memilih 4 titik ----
def select_point(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pts.append((x, y))
        cv2.circle(img, (x, y), 5, (0, 0, 255), -1)
        cv2.imshow("Klik 4 Sudut Papan Tulis", img)

# ---- Step 1: Pilih 4 titik ----
cv2.imshow("Klik 4 Sudut Papan Tulis", img)
cv2.setMouseCallback("Klik 4 Sudut Papan Tulis", select_point)

print("Silakan KLIK 4 SUDUT papan tulis secara berurutan:")
print("1. Sudut kiri atas")
print("2. Sudut kanan atas")
print("3. Sudut kanan bawah")
print("4. Sudut kiri bawah")

while True:
    cv2.imshow("Klik 4 Sudut Papan Tulis", img)
    if cv2.waitKey(1) & 0xFF == 27 or len(pts) == 4:
        break

cv2.destroyAllWindows()

# ---- Step 2: Transformasi Perspektif ----
pts1 = np.float32(pts)
width, height = 1000, 500
pts2 = np.float32([[0,0],[width,0],[width,height],[0,height]])

matrix = cv2.getPerspectiveTransform(pts1, pts2)
perspective = cv2.warpPerspective(clone, matrix, (width, height))

# ---- Step 3: Scaled ----
scaled = cv2.resize(clone, None, fx=1.2, fy=1.2, interpolation=cv2.INTER_LINEAR)

# ---- Step 4: Rotasi 30° searah jarum jam ----
rows, cols = clone.shape[:2]
M = cv2.getRotationMatrix2D((cols/2, rows/2), 30, 1)
rotated = cv2.warpAffine(clone, M, (cols, rows))

# ---- Step 5: Flip horizontal ----
flip_h = cv2.flip(clone, 1)

# ---- Tampilkan hasil satu per satu ----
cv2.imshow("Scaled (1.2x)", scaled)
cv2.imshow("Rotated (30°)", rotated)
cv2.imshow("Flip Horizontal", flip_h)
cv2.imshow("Perspective Correction", perspective)

# ---- Simpan ke folder 'images' ----
cv2.imwrite("images/scaled.jpg", scaled)
cv2.imwrite("images/rotated.jpg", rotated)
cv2.imwrite("images/flip_horizontal.jpg", flip_h)
cv2.imwrite("images/perspective.jpg", perspective)

print("✅ Semua hasil telah disimpan di folder 'images'!")

cv2.waitKey(0)
cv2.destroyAllWindows()
