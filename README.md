# Tennis Analyst Project: Colored Object Detection

Dự án xử lý video để phát hiện và phân loại các sản phẩm theo màu sắc, hình dạng và kích thước. Chương trình tìm contour, gán ID theo dõi đơn giản giữa các frame, đánh dấu vật thể đã đi qua counting line, hiển thị số lượng theo hình dạng, lưu video có chú thích và xuất log CSV.

## Pipeline

Với mỗi frame, chương trình thực hiện:

1. Đọc frame từ video.
2. Làm mờ Gaussian để giảm nhiễu.
3. Chuyển RGB sang HSV và tạo mask cho màu đỏ, xanh lá, vàng; áp dụng morphological opening và closing.
4. Tìm contour, sau đó tính bounding box, diện tích và centroid; phân loại shape và size.
5. Vẽ counting line từ `(880, 61)` đến `(880, 666)` và đánh dấu vật thể đã đếm khi centroid nằm trong phạm vi 10 pixel của line.
6. Đánh giá `PASS`/`FAIL` theo size, màu và shape hợp lệ.
7. Hiển thị kết quả, lưu video output và ghi log CSV.
![ảnh demo kết quả](Images/image.png)
Các module xử lý nằm trong `src/`: `preprocess.py`, `color_segmentation.py`, `feature_extraction.py`, `extract_object_counting_feature.py` và `evaluation_object_detection.py`. `src/tracker.py` cung cấp các import tương thích.

## Yêu cầu

- Python 3.9 trở lên.
- Video đầu vào. Mặc định chương trình đọc `Inputs/Input.mp4`.
- Môi trường desktop có hỗ trợ cửa sổ OpenCV để xem video trực tiếp.

## Cài đặt

Từ thư mục dự án, tạo môi trường và cài các thư viện:

```bash
python -m venv .venv
```

Kích hoạt môi trường ảo phù hợp với hệ điều hành, sau đó chạy:

```bash
python -m pip install -r requirements.txt
```

## Chạy

Chạy bằng video mặc định:

```bash
python main.py
```

Hoặc truyền đường dẫn video và nơi lưu CSV/video:

```bash
python main.py "Inputs/Input.mp4" --csv "Outputs/detections.csv" --output-video "Outputs/output.mp4"
```

Cửa sổ hiển thị video có bounding box, track ID, color, shape và size. Số lượng circle, square và triangle đã qua line được hiển thị ở phía trên. Nhấn `q` để dừng.

## Kết quả

- Video đã chú thích: `Outputs/output.mp4`.
- Log phát hiện: `Outputs/detections.csv`.
- Các cột CSV: `track_id`, `frame`, `color`, `shape`, `size`, `area`, `bbox width`, `bbox height`, `status`.

`.gitignore` bỏ qua các file sinh ra trong `Outputs/`, ngoại trừ `Outputs/output.mp4`, để video có thể được thêm vào Git và đẩy lên GitHub. CSV và ảnh debug không được thêm tự động.

## Ghi chú

- Ngưỡng HSV và ngưỡng diện tích trong `src/` có thể cần điều chỉnh theo ánh sáng, màu sản phẩm và kích thước video.
- Size được phân loại theo tỷ lệ diện tích contour trên diện tích frame: dưới 1% là `small`, từ 1% đến dưới 5% là `medium`, từ 5% trở lên là `large`.
- ID giữa các frame được ghép theo centroid gần nhất và cùng màu; đây là cách theo dõi đơn giản, có thể nhầm khi vật thể giao nhau hoặc ở gần nhau.
