---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/07-matrix-concentration/notes.md
source_hash: "985a1fa0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Löwner mô tả các hàm đơn điệu toán tử năm 1934 [@loewner1934]. Sidney Golden và Colin Thompson tìm ra bất đẳng thức mang tên hai ông một cách độc lập năm 1965, cả hai đều nhằm phục vụ cơ học thống kê [@golden1965; @thompson1965].

Elliott Lieb chứng minh định lý về tính lõm năm 1973, trong một bài báo về một giả thuyết của Wigner, Yanase và Dyson [@lieb1973]. Năm 1974, Göran Lindblad suy ra tính lồi đồng thời của entropy tương đối từ các kết quả của Lieb [@lindblad1974]. Edward Effros đưa ra một chứng minh ngắn của kết quả này năm 2009, bằng các hàm lồi của một ma trận [@effros2009]. Con đường từ tính lồi đồng thời đến định lý Lieb trong @sec:mci-lieb là của Joel Tropp [@tropp2012b], dựa theo một lập luận của Eric Carlen và Lieb.

Rudolf Ahlswede và Andreas Winter đưa phương pháp hàm mũ sang ma trận năm 2002, trong lý thuyết thông tin [@ahlswedewinter2002]. Roberto Oliveira cải tiến phương pháp của họ [@oliveira2010]. Joel Tropp nhận ra rằng định lý Lieb cho đúng phương sai, và chứng minh bất đẳng thức chính cùng các cận của @sec:mci-bernstein ở dạng này [@tropp2012].

Bất đẳng thức cho các dấu có từ trước đó. Françoise Lust-Piquard chứng minh bất đẳng thức này cho các chuẩn Schatten năm 1986 [@lustpiquard1986], và Artur Buchholz tìm ra các hằng số tốt nhất với các số mũ chẵn [@buchholz2001; @buchholz2005]. Mark Rudelson dùng bất đẳng thức này năm 1999 để lấy mẫu các vectơ [@rudelson1999]. Afonso Bandeira, March Boedihardjo và Ramon van Handel chứng minh @eq:mci-free bằng xác suất tự do [@bandeira2023].

## Đi tiếp từ đây

Chương 11 dùng hạng hữu hiệu để ước lượng một ma trận hiệp phương sai từ một mẫu. Cuốn C26 dùng các tích được lấy mẫu để tính toán với các ma trận lớn, và cuốn P9 tìm các phân phối giới hạn của các giá trị riêng.

## Sách khác

Cuốn chuyên khảo của Tropp có nhiều cận và ứng dụng hơn [@tropp2015]. Mục 5.4 trong cuốn sách của Vershynin là một phần trình bày ngắn [@vershynin2018]. Về các hàm của ma trận và bất đẳng thức Golden-Thompson, hãy xem các Chương V và IX trong cuốn sách của Rajendra Bhatia [@bhatia1997].

## Lean

Mathlib có thứ tự của @def:mci-loewner trong phạm vi `MatrixOrder`, và `CFC.log_le_log` là phần về lôgarit của @thm:mci-log-monotone [@mathlib2026]. Chúng tôi không tìm thấy ở đó bất đẳng thức Golden-Thompson và định lý Lieb. Chúng tôi dự định thêm quy tắc của @exr:mci-lean-congruence làm một liên kết mới.
