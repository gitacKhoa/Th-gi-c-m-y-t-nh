# Lời thoại thuyết trình: kết quả đánh giá VisionGauge

Kính thưa thầy, em xin trình bày kết quả đánh giá pipeline đo chiều dài và chiều rộng sản phẩm từ ảnh, sử dụng bàn cờ làm chuẩn kích thước.

Pipeline phát hiện 9x6 góc trong của bàn cờ, với mỗi ô dài 19,2 mm. Ảnh được khử méo bằng file hiệu chỉnh camera; sau đó hệ thống lập ánh xạ mặt phẳng, tách biên sản phẩm bằng threshold và chỉ dùng Canny dự phòng khi threshold không tìm thấy sản phẩm. Ngưỡng ngoại suy hiện đặt là 30 ô bàn cờ.

Ban đầu có 135 ảnh. Theo hai lượt chạy trước, threshold đo được 65 ảnh, Canny đo được 43 ảnh; gộp các ảnh đo được bởi ít nhất một phương pháp thì có 66 ảnh. Có 69 ảnh không đo được bằng cả hai phương pháp. Em giữ đủ 66 ảnh đo được trong dataset chính. Chín ảnh lỗi tiêu biểu được chuyển sang holdout để trình bày kiểm thử: sáu ảnh lỗi không tìm thấy vật thể ở các điều kiện chụp khác nhau và ba ảnh lỗi ánh xạ bàn cờ. Sáu mươi ảnh lỗi còn lại được lưu ngoài dataset đang chạy để dự phòng.

Ở lượt chạy lại trên 66 ảnh còn lại, cả 66 ảnh đều đo được: 65 ảnh bằng threshold và một ảnh cần Canny dự phòng (test_0043.png). Sai số tuyệt đối trung bình so với số đo tham chiếu là 0.765 mm ở chiều dài và 0.895 mm ở chiều rộng. Sai số lớn nhất lần lượt là 8.754 mm và 2.286 mm.

Các con số 66 trên 66 nói rằng pipeline trả được kết quả đo cho tập ảnh đã chọn; đây không phải kết luận mọi phép đo đều đạt chuẩn chính xác. Dataset hiện chưa có ngưỡng dung sai để phân loại PASS/FAIL theo độ chính xác, nên em báo cáo sai số và giữ riêng các ảnh không đo được làm ca kiểm thử lỗi.

Toàn bộ bảng kết quả, ảnh có khung đo, mặt nạ phân đoạn và chi tiết xử lý từng ảnh được lưu trong thư mục kết quả của lượt chạy cuối.
