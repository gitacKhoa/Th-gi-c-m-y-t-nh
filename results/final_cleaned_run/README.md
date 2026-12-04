# Kết quả lượt chạy cuối

- Ảnh trong dataset đang chạy: 66.
- Đo được: 66; không đo được: 0.
- Threshold thành công: 65.
- Canny dự phòng: 1 (test_0043.png).
- Quy tắc: thử threshold trước; chỉ thử Canny nếu threshold lỗi.
- Bàn cờ: 9x6 góc trong, ô 19.2 mm; dùng calibration và khử méo ảnh.
- Calibration: 23 ảnh, RMS 0.329 px.
- max_extrapolation_squares: 30.

Sai số tuyệt đối trung bình so với số đo tham chiếu là 0.765 mm (chiều dài) và 0.895 mm (chiều rộng). Không có ngưỡng dung sai đạt/trượt được cấu hình, nên trạng thái success chỉ có nghĩa là hệ thống đo được; không tự kết luận PASS/FAIL về độ chính xác.

- 9 ca lỗi đại diện để trình bày: xem representative_failures.csv và representative_failure_summary.csv. 60 ảnh lỗi còn lại được cất ngoài dataset đang chạy.
- Holdout đầy đủ, gồm ảnh và failure_inventory.csv, nằm tại datasets/heldout_failures/.
