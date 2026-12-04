# Đề xuất quy ước trình bày báo cáo

> Đây là đề xuất để nhóm duyệt trước khi viết nội dung. Chưa tạo file LaTeX hoặc chốt theo mẫu của cơ sở đào tạo.

## 1. Engine, gói và thiết lập trang

| Hạng mục | Phương án | Khuyến nghị / lý do |
|---|---|---|
| Engine | (1) XeLaTeX + `fontspec` + `babel`/`polyglossia`; (2) LuaLaTeX + `fontspec` + `babel`; (3) pdfLaTeX + bộ mã tiếng Việt | **XeLaTeX**, dễ dùng font hệ thống và tiếng Việt Unicode. Cần kiểm tra TeX Live/MiKTeX có engine và font trước khi chốt. |
| Lớp tài liệu | `report` hoặc mẫu do trường cung cấp | Dùng mẫu trường nếu có; nếu không, `report` phù hợp báo cáo nhiều chương. |
| Font | Times New Roman; hoặc TeX Gyre Termes nếu không có font hệ thống | Times New Roman nếu cài sẵn; TeX Gyre Termes là phương án thay thế dễ phân phối. Không trộn font tùy tiện. |
| Cỡ chữ | 12 pt hoặc 13 pt | **12 pt** cho phần thân; tiêu đề phân cấp bằng cỡ/chữ đậm. |
| Giãn dòng | 1.3 hoặc 1.5 | **1.3** nếu giới hạn trang chặt; **1.5** nếu quy định khoa yêu cầu/ưu tiên dễ đọc. Chờ chốt theo mẫu chính thức. |
| Lề A4 | Trái 3.0–3.5 cm; phải 2.0–2.5 cm; trên/dưới 2.0–2.5 cm | Khuyến nghị trái 3.0 cm, phải 2.0 cm, trên/dưới 2.0 cm; đổi theo yêu cầu đóng quyển của trường. |
| Đánh số | Chương.mục.tiểu mục; hình/bảng theo chương | Ví dụ `3.2`, `Hình 4.1`, `Bảng 5.2`. Dùng đánh số tự động bằng LaTeX. |
| Cấp tiêu đề | Tối đa 3 cấp được đánh số | `\chapter`, `\section`, `\subsection`; tránh tạo tiểu mục sâu hơn trong mục lục. |

## 2. Mã nguồn, lệnh và log

- **Mã nguồn:** Khuyến nghị `listings` cho đoạn Python ngắn, có số dòng và tên file. Giữ đoạn trích tập trung vào chức năng được phân tích, thường 5–20 dòng; không chép nguyên module. Các chuỗi tiếng Việt Unicode trong mã nên hạn chế trong khung `listings`; nếu cần, dùng `fancyvrb`/`fvextra` hoặc ảnh chụp có thể tìm kiếm bằng văn bản ở phần mô tả. `minted` đẹp và hỗ trợ tô màu tốt nhưng yêu cầu Pygments và bật `-shell-escape`, nên chỉ chọn nếu môi trường biên dịch cho phép.
- **Lệnh terminal:** Dùng `Verbatim`/`fancyvrb` với prompt tối giản hoặc khung nhẹ; mỗi khối kèm hệ điều hành, thư mục chạy, môi trường Python và dữ liệu đầu vào. Ghi lệnh đã chạy thực tế, không để đường dẫn máy cá nhân trong báo cáo.
- **Output:** Chỉ đưa phần cần giải thích. Giới hạn thông thường 10–20 dòng; thay phần lặp bằng `… (các dòng còn lại lược bỏ)` và nêu rõ cách rút gọn. Giữ dòng lỗi, số đo, mã thoát và cảnh báo quan trọng.
- **Phân biệt nguồn:** Đặt nhãn `[DỮ LIỆU TỔNG HỢP]`, `[DỮ LIỆU THỰC]` hoặc `[TRÍCH TỪ TÀI LIỆU REPO]`. Không gọi ảnh fixture hay số chạy đơn lẻ là kết quả thực nghiệm/benchmark.
- **Môi trường riêng:** Khuyến nghị dùng `.venv` theo README; ghi Python, Windows/Linux, phiên bản thư viện chủ đạo và câu lệnh. Không đưa nội dung `.venv`, traceback dài hoặc thông tin riêng của máy vào phụ lục.

## 3. Hình, bảng và nhãn tham chiếu

- **Tên file:** `figures/fig-<chu-de>.png` hoặc `.pdf`, chữ thường, không dấu, nối bằng gạch ngang; ví dụ `figures/fig-pipeline.png`, `figures/fig-measurement-synthetic.png`. Tạo thư mục này trong giai đoạn viết LaTeX nếu nhóm duyệt quy ước.
- **Caption và nguồn:** Caption ngắn, mô tả được hình khi đọc riêng; ghi nguồn dưới caption hoặc trong caption: tự dựng, chụp giao diện, hay lấy từ repo. Ghi rõ fixture tổng hợp.
- **Nhãn:** `fig:<ten>`, `tab:<ten>`, `lst:<ten>`, `sec:<ten>`; chỉ dùng ASCII thường và gạch ngang/underscore thống nhất. Ví dụ `fig:pipeline`, `tab:modules`, `lst:cli-measurement`, `sec:calibration`.
- **Vị trí:** Đặt hình/bảng sau lần đầu được nhắc gần nhất; dùng `[htbp]` hoặc `\FloatBarrier` khi cần giữ cụm minh họa cạnh diễn giải. Không cố định mọi hình bằng `[H]` vì dễ tạo khoảng trắng và ngắt trang xấu.
- **Chất lượng:** Ảnh pipeline/screenshot đủ độ phân giải, cắt nội dung thừa; không thay đổi số liệu hoặc trạng thái giao diện để làm đẹp. Bảng rộng nên rút gọn cột hoặc tách bảng, không giảm chữ quá nhỏ.

## 4. Tài liệu tham khảo, ký hiệu và đơn vị

- **Trích dẫn:** Khuyến nghị `biblatex` + `biber` với phong cách IEEE nếu giảng viên không yêu cầu chuẩn khác. Dùng một file `.bib`; lưu nguồn OpenCV, Streamlit và thuật toán/tài liệu nền đã thực sự tham khảo. Ghi ngày truy cập cho tài liệu web khi quy định yêu cầu.
- **Phương án khác:** BibTeX kiểu IEEE nếu mẫu trường đã cấu hình sẵn; ưu tiên mẫu cơ sở đào tạo hơn tùy chọn trong đề xuất này.
- **Ký hiệu toán:** Định nghĩa ký hiệu ở lần xuất hiện đầu: `m_i` là số đo, `r_i` là tham chiếu, `e_i=m_i-r_i`; giữ riêng chiều dài/chiều rộng và không trộn RMSE pixel với sai số kích thước mm.
- **Đơn vị:** Dùng `siunitx`; trình bày nhất quán `\si{\milli\metre}`, `\si{\pixel}` nếu cấu hình hỗ trợ (pixel không phải đơn vị SI), `\si{\degree}` và `%`. Số thập phân trong văn bản tiếng Việt dùng dấu phẩy; lệnh terminal/CSV giữ nguyên dấu chấm theo định dạng đầu vào.
- **Làm tròn:** Nêu quy tắc làm tròn, giữ đủ chữ số khi so sánh dung sai; không để số đã làm tròn trong bảng tạo ấn tượng chính xác hơn dữ liệu.

## 5. Bảng thuật ngữ Việt–Anh đề xuất

| Thuật ngữ dùng thống nhất | Dạng tiếng Anh / ghi chú |
|---|---|
| Thị giác máy tính | computer vision |
| Hiệu chuẩn camera | camera calibration; dùng “hiệu chuẩn” thay cho “calibration” trong lời văn |
| Khử méo ống kính | lens undistortion |
| Bàn cờ / bảng Chessboard | Chessboard (checkerboard); lần đầu ghi “bàn cờ Chessboard” |
| Góc trong | inner corner; không gọi là số ô vuông |
| Phép biến đổi phối cảnh phẳng (homography) | homography; giữ thuật ngữ tiếng Anh trong ngoặc ở lần đầu |
| Mặt phẳng đo | measurement plane |
| Phân đoạn ảnh | image segmentation |
| Đường viền (contour) | contour; giữ “contour” trong tên API/mã |
| Sai số chiếu lại | reprojection error; kèm đơn vị pixel |
| Sai số tuyệt đối trung bình (MAE) | mean absolute error |
| Căn sai số bình phương trung bình (RMSE) | root mean square error |
| Dung sai | tolerance; giới hạn dưới/trên có dấu |
| Số đo tham chiếu | reference measurement / ground truth; nêu rõ dụng cụ cung cấp tham chiếu |
| Dữ liệu tổng hợp | synthetic data; không gọi là dữ liệu thực nghiệm |
| Lịch sử lượt đo | measurement history |
| Khung dữ liệu (dataset) | dataset; dùng “bộ dữ liệu” trong văn xuôi |
| Giao diện người dùng | user interface (UI) |
| Dòng lệnh (CLI) | command-line interface |
| Cơ sở dữ liệu SQLite | SQLite database |

Tên module, hàm, biến, trang giao diện và tùy chọn CLI giữ nguyên cách viết trong code, ví dụ `measure_rectangle`, `--image-geometry`, `Camera Calibration`; lần đầu giải thích bằng tiếng Việt.

## 6. Văn phong và biên tập

- **Ngôi kể:** Khuyến nghị dùng “nhóm chúng em” xuyên suốt; nếu báo cáo không yêu cầu ngôi nhóm, có thể chọn câu bị động/phi cá nhân. Không đổi ngôi giữa các chương.
- **Thì:** Mô tả thiết kế/hiện trạng bằng hiện tại (“hệ thống sử dụng…”); mô tả thao tác đã thực hiện và số liệu đã thu bằng quá khứ (“nhóm đã chạy…”). Phân biệt rõ trạng thái hiện tại với kế hoạch tương lai.
- **Viết tắt:** Viết đầy đủ kèm chữ viết tắt ở lần đầu, ví dụ “giao diện người dùng (UI)”; đưa viết tắt lặp lại vào danh sách ký hiệu nếu nhiều.
- **Tên sản phẩm/thành phần:** Dùng “VisionGauge” làm tên hệ thống; thống nhất **Đo kích thước**, **Quy trình đo**, **Camera Calibration**, **Lịch sử** theo đúng tên trang trong UI. Dùng `Chessboard` nhất quán, không đưa ArUco vào như thành phần dự án.
- **Diễn đạt kết quả:** Mỗi con số ghi nguồn, đơn vị, kích thước mẫu và loại dữ liệu. Kết luận độ chính xác chỉ được đưa ra sau đánh giá bằng dữ liệu thật có số đo tham chiếu phù hợp.

## 7. Câu hỏi cần chốt trước khi tạo bộ khung LaTeX

1. Trường/khoa có mẫu bìa, lề hoặc chuẩn trích dẫn bắt buộc không? Nếu chưa có, dùng đề xuất trên.
2. Chọn ngôi “nhóm chúng em” hay văn phong phi cá nhân? Khuyến nghị “nhóm chúng em” nếu đây là báo cáo nhóm.
3. Chốt giới hạn trang chính/phụ lục và yêu cầu giãn dòng? Tạm tính thân bài 20–25 trang, giãn dòng 1.3.
4. Máy biên dịch có XeLaTeX và font Times New Roman không? Nếu không, dùng TeX Gyre Termes; engine dự phòng LuaLaTeX.
