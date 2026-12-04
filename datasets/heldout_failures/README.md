﻿# Ảnh lỗi đã loại khỏi dataset đang chạy

Thư mục datasets/images và datasets/measurements.csv hiện chỉ còn 66 ảnh đo được bằng threshold hoặc Canny ở lần đối chiếu trước. Chạy pipeline với datasets/images sẽ không quét các ảnh trong holdout.

Có 9 ảnh lỗi đại diện ở representative/images và nhãn cùng lỗi ở representative/representative_failures.csv: 6 ảnh ProductNotFoundError theo 6 điều kiện chụp và 3 ảnh UnreliableMappingError. 60 ảnh lỗi còn lại nằm trong archive_nonrepresentative/images, ngoài phạm vi dataset đang chạy để dự phòng khôi phục; không dùng trong báo cáo kiểm thử đại diện.

failure_inventory.csv ghi trạng thái threshold/Canny của đủ 69 ảnh lỗi. measurements_before_filter.csv là bản manifest trước khi lọc. Các thư mục holdout này không nằm trong datasets/images.
