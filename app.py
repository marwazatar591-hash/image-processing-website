from flask import Flask, render_template, request, send_from_directory, url_for
import cv2
import numpy as np
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# مسار تحميل الصور
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        file = request.files['image']
        operations = request.form.getlist('operations')

        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            image = cv2.imread(filepath)

            # تطبيق جميع العمليات حسب الاختيار
            if "grayscale" in operations:
                image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            if "flip" in operations:
                image = cv2.flip(image, 1)
            if "flip_v" in operations:
                image = cv2.flip(image, 0)
            if "blur" in operations:
                image = cv2.GaussianBlur(image, (15, 15), 0)
            if "median_blur" in operations:
                image = cv2.medianBlur(image, 15)
            if "edges" in operations:
                image = cv2.Canny(image, 100, 200)
            if "rotate_90" in operations:
                (h, w) = image.shape[:2]
                M = cv2.getRotationMatrix2D((w//2, h//2), 90, 1)
                image = cv2.warpAffine(image, M, (w, h))
            if "rotate_180" in operations:
                (h, w) = image.shape[:2]
                M = cv2.getRotationMatrix2D((w//2, h//2), 180, 1)
                image = cv2.warpAffine(image, M, (w, h))
            if "brightness" in operations:
                image = cv2.convertScaleAbs(image, alpha=1.2, beta=30)
            if "contrast" in operations:
                alpha = 1.5
                beta = 0
                image = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
            if "sharpen" in operations:
                kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
                image = cv2.filter2D(image, -1, kernel)
            if "resize" in operations:
                image = cv2.resize(image, (300, 300))
            if "crop" in operations:
                h, w = image.shape[:2]
                image = image[h//4:h*3//4, w//4:w*3//4]
            if "invert" in operations:
                image = cv2.bitwise_not(image)
            if "sepia" in operations:
                kernel = np.array([[0.272,0.534,0.131],[0.349,0.686,0.168],[0.393,0.769,0.189]])
                image = cv2.transform(image, kernel)
            if "cartoon" in operations:
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                gray = cv2.medianBlur(gray, 5)
                edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                              cv2.THRESH_BINARY, 9, 9)
                color = cv2.bilateralFilter(image, 9, 250, 250)
                image = cv2.bitwise_and(color, color, mask=edges)

            # حفظ الصورة المعدلة
            output_filename = "processed_" + file.filename
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
            cv2.imwrite(output_path, image)

            # تمرير الصور للواجهة
            return render_template("index.html",
                                   original=url_for('uploaded_file', filename=file.filename),
                                   processed=url_for('uploaded_file', filename=output_filename))

    return render_template("index.html")
    
if __name__ == "__main__":
    app.run(debug=True)
