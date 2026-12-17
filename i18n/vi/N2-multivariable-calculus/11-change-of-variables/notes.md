---
title: Ghi chú
source: content/N2-multivariable-calculus/11-change-of-variables/notes.md
source_hash: "ba958c0e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler đổi biến trong tích phân kép trong một bài báo năm 1769 [@euler1769], và ông tìm ra thừa số cho hai biến. Lagrange làm điều tương tự cho tích phân bội ba năm 1773, khi ông tính lực hút của một ellipsoid trong tọa độ cầu [@lagrange1773]. Mỗi người tự tìm ra thừa số cho trường hợp của mình bằng tính toán tay [@katz1982]. Carl Gustav Jacob Jacobi nghiên cứu định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến trong một bài báo dài năm 1841 [@jacobi1841]. Ông chứng minh các tính chất chính của nó, trong đó có quy tắc tích cho hai ánh xạ và sự kiện định thức bằng 0 khi các hàm phụ thuộc lẫn nhau. Ông cũng viết ra công thức đổi biến trong một tích phân bội. James Joseph Sylvester đặt cho định thức này tên gọi Jacobian (định thức Jacobi) trong một bài báo năm 1853 [@sylvester1853].

Một chứng minh đúng cho mọi ánh xạ thuộc lớp $C^1$ có định thức khác 0 xuất hiện muộn hơn nhiều. Các chứng minh thông thường trong nửa đầu thế kỷ hai mươi dùng quy nạp theo số chiều và phân tích ánh xạ thành các ánh xạ đơn giản, mỗi ánh xạ chỉ thay đổi một tọa độ. Jacob Schwartz đưa ra một chứng minh trực tiếp ngắn năm 1954 [@schwartz1954]. Ông so sánh ảnh của một hình lập phương nhỏ với hình hộp bình hành của đạo hàm và dùng ánh xạ ngược cho bất đẳng thức chiều ngược lại, như trong @sec:cov-theorem.

Laplace tính giá trị $\int e^{-x^2} \, dx = \sqrt\pi$ trong một công trình năm 1774 về xác suất [@laplace1774], và Gauss dùng cùng tích phân đó năm 1809 cho luật sai số của ông [@gauss1809]. Chứng minh bằng tọa độ cực trong @prop:gaussian-integral-polar thường được gán cho Poisson. Ludwig Schläfli viết một hình học $n$ chiều từ năm 1850 đến năm 1852, với các đa diện đều nhiều chiều và với thể tích trên các mặt cầu [@schlafli1901]. Ít nhà toán học thời đó coi trọng hình học nhiều hơn ba chiều, và công trình này chỉ được in năm 1901, sau khi ông mất.

## Đi tiếp từ đây

Các chương 12 đến 15 lấy tích phân trên các đường cong và mặt cong, là ảnh của các khoảng và hình chữ nhật qua các ánh xạ. Ở đó thừa số là độ dài của một vectơ tiếp tuyến, hoặc diện tích của hình bình hành dựng trên hai vectơ tiếp tuyến, thay cho giá trị tuyệt đối của một định thức. Chương 16 viết thừa số $\det J_{\boldsymbol{\Phi}} \, du_1 \cdots du_n$ thành kéo lùi của một dạng vi phân, không có giá trị tuyệt đối, và dấu trở thành định hướng. Tập N6 Độ đo chứng minh công thức đổi biến cho tích phân Lebesgue, trong đó $f$ chỉ cần khả tích. Trong xác suất, hàm mật độ của một vectơ ngẫu nhiên $\boldsymbol{\Phi}(\mathbf{X})$ được suy ra từ hàm mật độ của $\mathbf{X}$ bằng cùng công thức đó, và phân phối chuẩn trong $n$ chiều là nền tảng của thống kê nhiều chiều.

## Sách khác

[@spivak1965, Chapter 3] chứng minh định lý đổi biến bằng quy nạp theo số chiều với phân hoạch đơn vị, trong vài trang cô đọng. [@munkres1991, Chapter 4] chứng minh nó bằng cách phân tích vi phôi thành các ánh xạ thay đổi từng tọa độ một, với đầy đủ chi tiết. [@lebl2023, Chapter 10] trình bày định lý với các tập đo được Jordan của Chương 10 và có nhiều bài tập. Mathlib phát biểu định lý cho tích phân Lebesgue và một ánh xạ khả vi và đơn ánh trên một tập đo được, dưới tên `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`, và tọa độ cực dưới tên `integral_comp_polarCoord_symm` [@mathlib2026].
