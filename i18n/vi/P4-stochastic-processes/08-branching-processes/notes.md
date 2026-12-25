---
title: Ghi chú
source: content/P4-stochastic-processes/08-branching-processes/notes.md
source_hash: "08641ce9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của P1 kể lại việc Galton và Watson đặt câu hỏi về các họ, và việc Watson chọn nhầm nghiệm [@watson1875]. Bài viết lịch sử của Kendall theo dõi chủ đề này tới năm 1966 [@kendall1966]. Năm 1931, Lotka đưa số liệu thực vào câu hỏi này, với bảng ở @sec:brp-opening [@lotka1931]. Các định lý giới hạn cho các dòng tới hạn mang tên Andrey Kolmogorov và Akiva Yaglom.

Harry Kesten và Bernt Stigum công bố định lý của họ năm 1966, cho nhiều loại ngay từ đầu [@kestenstigum1966]. Russell Lyons, Robin Pemantle và Yuval Peres đưa ra chứng minh dùng xương sống năm 1995 [@lyonspemantleperes1995]. Meyer Dwass (1969) viết về tổng số con cháu và bước ngẫu nhiên của nó [@dwass1969].

William Kermack và Anderson McKendrick công bố lý thuyết dịch bệnh của họ năm 1927 [@kermack1927]. Mô hình chuỗi theo thế hệ được đặt theo tên Lowell Reed và Wade Hampton Frost.

## Đi tiếp từ đây

Các chương tiếp theo của tập này chuyển sang quá trình Gauss và chuyển động Brown. D18 khám phá một đồ thị ngẫu nhiên từ một đỉnh. Phép khám phá này là một danh sách với một bước ngẫu nhiên, như trong @sec:brp-progeny, và thành phần khổng lồ xuất hiện tại trung bình 1. C23 dùng quá trình phân nhánh và số $R_0$ cho dịch bệnh trong các quần thể có cấu trúc. D2 nhìn cùng các cây đó bằng phép đếm, và mục cuối của chương này so sánh hai góc nhìn.

## Sách khác

Theodore Harris (1963) viết một cuốn sách sớm về chủ đề này [@harris1963]. Cuốn sách của Krishna Athreya và Peter Ney (1972) bàn về các định lý giới hạn [@athreyaney1972]. Håkan Andersson và Tom Britton (2000) bàn về dịch bệnh ngẫu nhiên và quy mô cuối cùng của chúng [@anderssonbritton2000].

## Lean

Sự hội tụ của martingale $W_n$ là `MeasureTheory.Submartingale.ae_tendsto_limitProcess` trong Mathlib. Tính lồi trên một khoảng là `ConvexOn`, được dùng trong @exr:brp-lean-chord. Chúng tôi chưa biết đến quá trình phân nhánh, xác suất tuyệt chủng hay tổng số con cháu nào trong Mathlib [@mathlib2026].
