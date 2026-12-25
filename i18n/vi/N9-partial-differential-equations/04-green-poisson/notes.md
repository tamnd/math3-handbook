---
title: "Ghi chú"
source: content/N9-partial-differential-equations/04-green-poisson/notes.md
source_hash: "583c6f8b"
translator: agent
reviewed_by: ""
---

## Lịch sử

George Green là một người xay bột ở Nottingham, ít được đi học. Năm 1828, ông tự bỏ tiền xuất bản một tiểu luận về điện và từ [@green1828]. Tiểu luận đưa vào thuật ngữ “hàm thế”, chứng minh đồng nhất thức thứ hai, và dùng hàm mà ngày nay mang tên ông. Ít người đọc nó. William Thomson tìm được một bản vào năm 1845 và cho in lại nó trên một tạp chí toán học.

Poisson chứng minh rằng thế $V$ của một khối vật chất có mật độ $\rho$ thỏa mãn $\Delta V = -4\pi\rho$ bên trong khối đó, ở chỗ Laplace đã viết $0$. Tên ông cũng gắn với tích phân trong hình tròn, tích phân mà ông dùng trong những năm 1820 để tính tổng các chuỗi lượng giác. Bài báo [@poisson1823] của ông về các tích phân xác định thuộc về công trình đó. Schwarz đưa ra chứng minh đầy đủ đầu tiên rằng tích phân trong hình tròn đạt các giá trị biên. Năm 1870, ông giải bài toán cho hợp của các miền bằng phương pháp luân phiên của mình [@schwarz1870].

Thomson, về sau là Lord Kelvin, đã phát minh ra phương pháp ảnh cho một mặt cầu và một điện tích điểm. Ông giải thích phép nghịch đảo qua mặt cầu trong các lá thư gửi Liouville, được công bố năm 1847 [@thomson1847].

Zaremba và Lebesgue đã tìm ra những miền mà bài toán không có nghiệm [@zaremba1911; @lebesgue1912]. Điều này làm thay đổi câu hỏi: người ta phải tách việc dựng một hàm điều hòa ra khỏi việc nghiên cứu các giá trị biên của nó. Bài báo năm 1923 của Perron làm điều đó [@perron1923]. Wiener đã đưa ra một nghiệm cho mọi miền bị chặn và tiêu chuẩn chính xác cho các điểm biên của nó [@wiener1924].

## Đi tiếp từ đây

Chương 5 tìm nhân của phương trình truyền nhiệt, nhân này đóng vai trò của $\Phi$. Chương 6 giải phương trình sóng, cũng bằng các tích phân trên mặt cầu. Chương 7 tìm các hàm riêng của $-\Delta$ trên mỗi tập mở bị chặn, và không cần biên chính quy. Chương 8 trở lại với $-\Delta u = f$ và tìm $u$ như hàm có năng lượng nhỏ nhất. Chương 11 tìm một nghiệm cơ bản cho mỗi toán tử có hệ số hằng. Cuốn N11 Phương trình eliptic chứng minh rằng $u$ thuộc lớp $C^2$ đến tận một biên trơn, điều mà ta đã dùng làm giả thiết trong @eq:pgn-green-solution.

## Sách khác

[@evans2010, Section 2.2.4] dẫn ra các hàm Green của nửa không gian và của hình cầu theo cùng cách này. [@john1982, Chapter 4] trình bày công thức Poisson và phương pháp Perron trong vài trang. [@gilbargtrudinger2001, Sections 2.4 to 2.9] trình bày các hàm Green, công thức Poisson, phương pháp Perron và tiêu chuẩn Wiener. [@morters2010, Chapter 3] giải bài toán Dirichlet bằng chuyển động Brown.

Mathlib có công thức Poisson trong hình tròn, dưới tên `HarmonicOnNhd.circleAverage_poissonKernel_smul` và `HarmonicContOnCl.circleAverage_poissonKernel_smul`. Nó có định lý divergence trên một hình hộp, dưới tên `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. Thế vị Newton, công thức Poisson cho một hình cầu trong $\mathbb{R}^n$ và phương pháp Perron chưa có trong Mathlib.
