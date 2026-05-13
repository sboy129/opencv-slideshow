import cv2 as cv
import os

# Đường dẫn tới thư mục ảnh
folder = "images"

# Lấy danh sách file ảnh
image_files = os.listdir(folder)

# Danh sách lưu ảnh
images = []

# Đọc từng ảnh
for file in image_files:

    path = os.path.join(folder, file)

    img = cv.imread(path)

    if img is not None:

        # Resize ảnh về cùng kích thước
        img = cv.resize(img, (600, 400))

        images.append(img)

# Chạy slideshow
for i in range(len(images) - 1):

    img1 = images[i]
    img2 = images[i + 1]

    # Hiệu ứng chuyển mượt
    for alpha in range(0, 101):

        a = alpha / 100
        b = 1 - a

        blend = cv.addWeighted(img1, b, img2, a, 0)

        cv.imshow("Slide Show", blend)

        cv.waitKey(30)

# Đợi nhấn phím rồi thoát
cv.waitKey(0)

cv.destroyAllWindows()