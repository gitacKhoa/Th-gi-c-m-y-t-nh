# Đề xuất đề cương báo cáo VisionGauge

> Phạm vi khảo sát: repo hiện có tại thời điểm 01-12-2026. Đây là đề cương, chưa phải nội dung báo cáo. Các ước lượng trang tính theo báo cáo kỹ thuật khoảng 20–25 trang, chưa tính phụ lục và tài liệu tham khảo.

## Tóm tắt hệ thống và luồng phụ thuộc

VisionGauge là ứng dụng Python dùng OpenCV, NumPy và Streamlit để đo chiều dài/rộng của sản phẩm chữ nhật phẳng từ ảnh có bảng Chessboard. Nhánh quy trình đầy đủ yêu cầu calibration camera để khử méo; thuật toán đo độc lập dùng homography để ánh xạ mặt phẳng sang mm. Hệ thống có kiểm tra dung sai, đánh giá theo dataset, lưu lịch sử SQLite và xuất CSV/PDF. Không thấy nhánh AI/ML hoặc ArUco.

```text
Ảnh / camera → kiểm tra ảnh → calibration & khử méo (luồng đầy đủ)
             → phát hiện Chessboard → homography → contours → kích thước mm
             → kiểm tra dung sai → giao diện / SQLite → lịch sử, CSV, PDF
                                   ↘ đánh giá hàng loạt + số đo tham chiếu → CSV/PNG
```

Các module nghiệp vụ phần lớn độc lập với giao diện Streamlit. `app.py` chuyển vào giao diện; `python -m visiongauge` chạy CLI đo một ảnh; `python -m visiongauge.evaluation` chạy đánh giá hàng loạt.

## Cấu trúc chương đề xuất

### S01 — Giới thiệu bài toán và phạm vi

- **Mục đích:** Nêu bài toán đo không tiếp xúc, mục tiêu phần mềm, đầu vào/đầu ra và giới hạn hiện biết. Phân biệt mục tiêu sản phẩm với bằng chứng kiểm chứng hiện có.
- **Liên quan:** `README.md`, `docs/phan_cong_bao_cao.md`, `docs/full_flow.md`.
- **Cách chạy / ví dụ:** Không áp dụng; minh họa luồng và một ảnh mẫu ở chương sau.
- **Minh họa / trạng thái:** Sơ đồ luồng, ảnh màn hình; [chạy được] theo tài liệu. Kết quả thực nghiệm sản phẩm thật chưa có.
- **Phụ thuộc:** Không.
- **Độ dài:** 1–2 trang.
- **Rủi ro / thiếu thông tin:** Cần chốt tên đề tài, nhóm/tác giả, yêu cầu học phần và phạm vi tuyên bố. Không suy diễn độ chính xác từ test tổng hợp.

### S02 — Kiến trúc và công nghệ

- **Mục đích:** Trình bày cấu trúc module, luồng dữ liệu và quan hệ giữa UI, xử lý ảnh, đo, dung sai, đánh giá, lưu trữ và xuất báo cáo.
- **Liên quan:** `app.py`; `visiongauge/ui/`; `visiongauge/image_io/`; `visiongauge/calibration/`; `visiongauge/processing/`; `visiongauge/measurement/`; `visiongauge/tolerance/`; `visiongauge/evaluation/`; `visiongauge/workflow/`; `visiongauge/storage/`; `visiongauge/reporting/`; `visiongauge/config.py`; `requirements.txt`; `config/settings.toml`.
- **Cách chạy / ví dụ:** ` .\.venv\Scripts\python.exe -m streamlit run app.py`; cấu hình bàn cờ mẫu trong `config/settings.toml` là 9×6 góc trong, cạnh ô 25 mm.
- **Minh họa / trạng thái:** Sơ đồ module, bảng công nghệ và ảnh các trang UI; [cần cấu hình] trong môi trường khảo sát vì interpreter của `.venv` không khởi chạy được.
- **Phụ thuộc:** S01.
- **Độ dài:** 2–3 trang.
- **Rủi ro / thiếu thông tin:** Cấu hình 9×6/25 mm chỉ là ví dụ; cần phân biệt cấu hình này với bộ bàn cờ 7×5/10 mm của ảnh tổng hợp.

### S03 — Hiệu chuẩn camera và chuẩn hóa ảnh

- **Mục đích:** Giải thích hiệu chuẩn nhiều ảnh Chessboard, mô hình pinhole, ma trận camera/hệ số méo, tiêu chí chất lượng và khử méo trước phép đo.
- **Liên quan:** `visiongauge/calibration/camera.py`, `camera_model.py`, `chessboard.py`, `planar.py`; `visiongauge/ui/calibration_page.py`, `calibration_workflow.py`, `calibration_capture.py`, `capture_workflow.py`; `docs/camera_calibration.md`; `data/calibration/`; `data/calibration_images/`; `tests/test_camera_calibration.py`, `tests/test_calibration_capture.py`.
- **Cách chạy / ví dụ:** ` .\.venv\Scripts\python.exe -m streamlit run app.py`; trong trang **Camera Calibration**, nạp tối thiểu 5 ảnh có cùng camera/bàn cờ/độ phân giải (tài liệu khuyến nghị 15–25 ảnh đa dạng), kiểm tra, hiệu chuẩn, lưu JSON và áp dụng. API có ví dụ trong `docs/camera_calibration.md`.
- **Minh họa / trạng thái:** Ảnh bàn cờ được đánh dấu, K/D, RMS và RMSE từng ảnh, JSON calibration, ảnh trước/sau khử méo; [cần cấu hình] vì cần ảnh phù hợp/camera calibration đã được xác minh và runtime hiện lỗi.
- **Phụ thuộc:** S02; là điều kiện bắt buộc của S05. Pipeline CLI riêng ở S04 có thể dùng ảnh tổng hợp vốn không méo.
- **Độ dài:** 3–4 trang.
- **Rủi ro / thiếu thông tin:** Các file calibration có sẵn chưa được xác nhận là calibration của camera/độ phân giải dùng cho demo. Test mô phỏng không thay thế camera vật lý.

### S04 — Pipeline phát hiện và đo kích thước

- **Mục đích:** Trình bày giải mã ảnh, phát hiện góc bàn cờ, dựng hệ tọa độ mm bằng homography, phân đoạn contour, kiểm tra hình học và tính hai kích thước.
- **Liên quan:** `visiongauge/image_io/images.py`; `visiongauge/calibration/chessboard.py`, `planar.py`; `visiongauge/processing/contours.py`; `visiongauge/measurement/geometry.py`, `pipeline.py`, `annotation.py`; `visiongauge/__main__.py`; `tests/synthetic.py`; `data/synthetic/`; `docs/measurement.md`; `reports/synthetic_measurement.png`.
- **Cách chạy / ví dụ:** Tạo fixture: ` .\.venv\Scripts\python.exe -m tests.synthetic --output data/synthetic`. Đo một ảnh: ` .\.venv\Scripts\python.exe -m visiongauge data/synthetic/synthetic_65x35mm_angle57_perspective2.png --columns 7 --rows 5 --square-size-mm 10 --image-geometry undistorted --output reports/synthetic_measurement.png`. Ảnh tổng hợp được thiết kế với vật 65×35 mm, bàn cờ 7×5 góc trong và cạnh ô 10 mm.
- **Minh họa / trạng thái:** Log số đo/RMSE, ảnh PNG chú thích, mask phân đoạn; [cần cấu hình] hiện tại do runtime không mở được. Tài liệu ghi một lần chạy trước đây cho ảnh góc 57°/phối cảnh 2: 65.139×35.083 mm, RMSE 0.115 px; đây là fixture tổng hợp, chưa tái chạy trong lượt khảo sát.
- **Phụ thuộc:** S02; với ảnh camera thực phụ thuộc S03. Ảnh tổng hợp không cần calibration camera.
- **Độ dài:** 4–5 trang.
- **Rủi ro / thiếu thông tin:** Chưa có ảnh sản phẩm thật/đối chiếu thước cặp được xác nhận. Không gọi RMSE homography theo pixel là sai số đo mm.

### S05 — Giao diện, quy trình đo và kiểm tra dung sai

- **Mục đích:** Mô tả cách người dùng chạy luồng đầy đủ, xác nhận điều kiện chụp, xử lý ảnh/lô ảnh, áp dụng calibration và diễn giải ba trạng thái dung sai.
- **Liên quan:** `visiongauge/ui/app.py`, `workflow.py`, `inspection_page.py`, `run_views.py`, `tolerance_panel.py`, `calibration_page.py`; `visiongauge/workflow/service.py`, `quality.py`, `models.py`; `visiongauge/tolerance/inspection.py`, `rules.py`, `models.py`; `docs/ui.md`, `docs/full_flow.md`, `docs/tolerance.md`; `tests/test_full_flow_app.py`, `tests/test_tolerance_app.py`.
- **Cách chạy / ví dụ:** ` .\.venv\Scripts\python.exe -m streamlit run app.py`; trang **Quy trình đo** nhận ảnh + calibration + thông tin mã/danh nghĩa/dung sai; luồng debug **Đo kích thước** vẫn có riêng. Ví dụ dung sai minh họa sẵn trong `docs/tolerance.md`.
- **Minh họa / trạng thái:** Ảnh màn hình các bước, bảng giới hạn/độ lệch/kết luận, thông báo chất lượng; [cần cấu hình] vì cần runtime và calibration tương thích. Có thể trình bày ví dụ dung sai giả định nếu ghi rõ.
- **Phụ thuộc:** S03, S04.
- **Độ dài:** 3–4 trang.
- **Rủi ro / thiếu thông tin:** Chưa có cấu hình danh nghĩa/dung sai thật được người dùng cung cấp. Quy tắc hiện tại chưa xét độ không đảm bảo đo/guard band.

### S06 — Đánh giá hàng loạt và chỉ số sai số

- **Mục đích:** Giải thích định dạng dataset tham chiếu, đo theo lô, MAE/RMSE và nhóm kết quả; nêu rõ dữ liệu cần thiết để đánh giá độ chính xác.
- **Liên quan:** `visiongauge/evaluation/`; `datasets/template/README.md`, `datasets/template/measurements.csv`, `datasets/template/images/`; `docs/evaluation.md`; `tests/test_evaluation_dataset.py`, `test_evaluation_batch.py`, `test_evaluation_metrics.py`.
- **Cách chạy / ví dụ:** Sau khi có dataset đã kiểm tra: ` .\.venv\Scripts\python.exe -m visiongauge.evaluation --images datasets/my_experiment/images --metadata datasets/my_experiment/measurements.csv --calibration datasets/my_experiment/camera.json --columns 8 --rows 5 --square-size-mm 29 --segmentation canny --output reports/evaluation_run_01`. `my_experiment` chỉ là tên ví dụ; mẫu hiện có chưa sẵn sàng làm dataset hợp lệ.
- **Minh họa / trạng thái:** `results.csv`, `overall.csv`, các bảng nhóm, `reference_vs_measured.png`, metadata JSON; [cần cấu hình] vì thiếu dataset thực đã xác minh và môi trường chạy hiện lỗi.
- **Phụ thuộc:** S03–S04 và số đo tham chiếu độc lập; S03 cần thiết nếu ảnh đầu vào còn méo.
- **Độ dài:** 2–3 trang.
- **Rủi ro / thiếu thông tin:** `datasets/template/measurements.csv` chứa nhiều dòng không khớp mô tả mẫu trống (thiếu trường ảnh/mã, số tham chiếu dạng `124/132`); ảnh `test1.jpg`–`test3.jpg` và ZIP chưa được xác minh là dữ liệu thực. Cần làm sạch/tách dữ liệu trước khi chạy, không dùng các dòng hiện có để kết luận độ chính xác.

### S07 — Lịch sử, truy vết và xuất báo cáo

- **Mục đích:** Trình bày dữ liệu mỗi lượt đo được lưu, cách tra cứu/lọc và cách xuất CSV/PDF; phân biệt báo cáo lịch sử với báo cáo đánh giá dataset.
- **Liên quan:** `visiongauge/storage/history.py`; `visiongauge/ui/history_page.py`; `visiongauge/reporting/csv_report.py`, `pdf_report.py`; `data/history.sqlite3`; `docs/full_flow.md`; `tests/test_history_reports.py`.
- **Cách chạy / ví dụ:** Chạy Streamlit, thực hiện một lượt đo hợp lệ ở S05 rồi vào **Lịch sử** để lọc và xuất. DB mặc định `data/history.sqlite3`; có thể đổi bằng `VISIONGAUGE_HISTORY_DB` theo tài liệu.
- **Minh họa / trạng thái:** Bản ghi lịch sử, thống kê ba kết luận, CSV và PDF tiếng Việt; [cần cấu hình] để sinh lượt mới do runtime/calibration. DB hiện có nhưng nội dung chưa được kiểm tra/sử dụng làm dữ liệu báo cáo.
- **Phụ thuộc:** S05.
- **Độ dài:** 2–3 trang.
- **Rủi ro / thiếu thông tin:** Không đưa ảnh/lịch sử có dữ liệu nhận diện hoặc chưa rõ nguồn vào báo cáo nếu chưa rà soát. Tài liệu ghi thời gian xử lý không bao gồm lưu DB/xuất báo cáo.

### S08 — Kiểm chứng phần mềm, giới hạn và hướng phát triển

- **Mục đích:** Tổng hợp test hồi quy và demo tổng hợp, đánh giá tính tái lập phần mềm, đồng thời tách biệt chúng khỏi kiểm định độ chính xác trên sản phẩm thật.
- **Liên quan:** `tests/`; `pyproject.toml`; `requirements.txt`; `README.md`; `docs/measurement.md`, `camera_calibration.md`, `evaluation.md`, `full_flow.md`.
- **Cách chạy / ví dụ:** Repo hướng dẫn ` .\.venv\Scripts\python.exe -m pytest -q` và ` .\.venv\Scripts\python.exe -m pip check`. Không chạy được trong lượt khảo sát: lệnh interpreter thử nghiệm trả “No Python at …”; kiểm tra đường dẫn Python nền bị từ chối truy cập. README ghi lịch sử 398 test đạt trên Python 3.11.9, nhưng đó là kết quả được ghi trong tài liệu, không phải kết quả tái xác nhận hiện tại.
- **Minh họa / trạng thái:** Bảng phạm vi test, số liệu test đã ghi trong README với nguồn dẫn, log chạy mới sau khắc phục môi trường; trạng thái test hiện tại [cần cấu hình].
- **Phụ thuộc:** S02–S07.
- **Độ dài:** 2–3 trang.
- **Rủi ro / thiếu thông tin:** Chưa tái chạy test hoặc `pip check`; chưa có dữ liệu thực nghiệm sản phẩm thật, camera vật lý hay phân tích độ không đảm bảo đo.

### S09 — Kết luận và phụ lục tái lập

- **Mục đích:** Kết luận theo đúng bằng chứng, tóm tắt phần đã hoàn thành và đề xuất kiểm chứng tiếp. Phụ lục lưu lệnh, cấu hình bàn cờ, thuật ngữ và log rút gọn.
- **Liên quan:** `README.md`, `docs/`, `config/settings.toml`, `requirements.txt`, các kết quả sinh từ S04/S06/S07.
- **Cách chạy / ví dụ:** Không có lệnh riêng; phụ lục chỉ chứa lệnh đã được chạy/xác nhận và ghi môi trường tương ứng.
- **Minh họa / trạng thái:** Bảng tổng kết đầu ra, danh sách giới hạn; [cần cấu hình] để bổ sung kết quả chạy tái lập.
- **Phụ thuộc:** S01–S08.
- **Độ dài:** 1–2 trang (phụ lục 2–5 trang tùy quy định).
- **Rủi ro / thiếu thông tin:** Cần chốt yêu cầu độ dài và mẫu trình bày của học phần.

## Mẫu cấu trúc lặp cho các chương kỹ thuật

Trong từng S03–S07, dùng chung thứ tự: **Là gì/làm gì → Làm như thế nào → Cách chạy & ví dụ → Kết quả → Nhận xét**. Mỗi ví dụ cần nêu cấu hình và nguồn dữ liệu; mỗi kết quả phải gắn nhãn dữ liệu tổng hợp/thực nghiệm và môi trường chạy.
