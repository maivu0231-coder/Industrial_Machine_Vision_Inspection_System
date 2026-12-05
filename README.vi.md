[English](README.md) | [Tiếng Việt](README.vn.md)

# Industrial_Machine_Vision_Inspection_System

Dự án xử lý video nhằm phát hiện và phân loại sản phẩm dựa trên màu sắc, hình dạng và kích thước. Chương trình phát hiện đường viền của vật thể, gán ID theo dõi đơn giản qua các khung hình, đánh dấu những vật thể đã đi qua vạch đếm, hiển thị số lượng vật thể theo từng hình dạng, lưu video đã xử lý và xuất nhật ký phát hiện ra file CSV.

## Pipeline

Đối với mỗi khung hình, chương trình thực hiện các bước sau:

1. Đọc một khung hình từ video.
2. Áp dụng Gaussian Blur để giảm nhiễu.
3. Chuyển đổi không gian màu RGB sang HSV và tạo các mặt nạ (mask) cho ba màu đỏ, xanh lá và vàng; sau đó áp dụng các phép hình thái học Opening và Closing.
4. Phát hiện đường viền (contours), sau đó tính toán bounding box, diện tích và tọa độ tâm (centroid); phân loại hình dạng và kích thước của vật thể.
5. Vẽ vạch đếm và đánh dấu vật thể đã được đếm khi tọa độ tâm của chúng nằm trong phạm vi 10 pixel so với vạch đếm.
6. Đánh giá trạng thái `PASS`/`FAIL` dựa trên các tiêu chí hợp lệ về kích thước, màu sắc và hình dạng.
7. Hiển thị kết quả, lưu video đầu ra và ghi nhật ký phát hiện vào file CSV.

Các module xử lý được đặt trong thư mục `src/`, bao gồm: `preprocess.py`, `color_segmentation.py`, `feature_extraction.py`, `extract_object_counting_feature.py` và `evaluation_object_detection.py`. File `src/tracker.py` cung cấp các import tương thích.

## Yêu cầu

- Python 3.9 trở lên.
- Một video đầu vào. Mặc định, chương trình đọc video từ `Inputs/Input.mp4`.
- Môi trường máy tính để bàn hỗ trợ hiển thị cửa sổ OpenCV nhằm theo dõi video theo thời gian thực.

## Cài đặt

Từ thư mục dự án, tạo môi trường ảo và cài đặt các thư viện cần thiết:

```bash
python -m venv .venv
```

Kích hoạt môi trường ảo tùy theo hệ điều hành của bạn, sau đó chạy lệnh:

```bash
python -m pip install -r requirements.txt
```

## Chạy dự án

Chạy chương trình với video mặc định:

```bash
python main.py
```

Hoặc chỉ định đường dẫn video và vị trí lưu file nhật ký CSV cũng như video đầu ra:

```bash
python main.py "Inputs/Input.mp4" --csv "Outputs/detections.csv" --output-video "Outputs/output.mp4"
```

Cửa sổ hiển thị video sẽ hiển thị bounding box, ID theo dõi, màu sắc, hình dạng và kích thước của các vật thể. Số lượng hình tròn, hình vuông và hình tam giác đã đi qua vạch đếm sẽ được hiển thị ở phía trên màn hình. Nhấn `q` để dừng chương trình.

## Kết quả

- Video đã xử lý: `Outputs/output.mp4`.
- Nhật ký phát hiện: `Outputs/detections.csv`.
- Các cột trong file CSV: `track_id`, `frame`, `color`, `shape`, `size`, `area`, `bbox width`, `bbox height`, `status`.

## Ghi chú

- Các ngưỡng HSV và ngưỡng diện tích trong thư mục `src/` có thể cần được điều chỉnh tùy thuộc vào điều kiện ánh sáng, màu sắc sản phẩm và độ phân giải video.
- Kích thước vật thể được phân loại dựa trên tỷ lệ giữa diện tích đường viền của vật thể và diện tích khung hình:
  - Dưới 1%: `small` (nhỏ).
  - Từ 1% đến dưới 5%: `medium` (trung bình).
  - Từ 5% trở lên: `large` (lớn).
- ID giữa các khung hình được ghép nối dựa trên tọa độ tâm gần nhất và cùng màu sắc. Đây là phương pháp theo dõi đơn giản nên có thể xảy ra nhầm lẫn khi các vật thể chồng lấn hoặc nằm gần nhau.