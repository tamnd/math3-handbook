---
title: Ghi chú
source: content/N2-multivariable-calculus/04-total-derivative/notes.md
source_hash: "97c3b0da"
translator: agent
reviewed_by: ""
---

## Lịch sử

Đạo hàm riêng được dùng từ thế kỷ mười tám, trong các công trình của Euler, Clairaut và d'Alembert về cơ học và về phương trình dây rung. Trong một thời gian dài chúng không có ký hiệu riêng. Chữ $\partial$ tròn cho đạo hàm riêng, như trong $\partial f / \partial x$, trở thành chuẩn sau khi Jacobi dùng nó trong bài báo năm 1841 của ông về định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến [@jacobi1841]. Các định thức này ngày nay được gọi là định thức Jacobi, và các ma trận của @def:jacobian-matrix mang tên ông.

Vào thế kỷ mười chín, định nghĩa khả vi cho hàm nhiều biến chưa được thống nhất, và nhiều sách xây dựng vi phân từ các đạo hàm riêng. Trong một bài báo năm 1912, Fréchet dùng hàm $\sqrt{|xy|}$ để chỉ ra rằng như vậy là chưa đủ [@frechet1912]. Hàm này liên tục, và hai đạo hàm riêng của nó tại gốc tọa độ bằng 0, nhưng nó không có đạo hàm toàn phần tại đó. Định nghĩa của @def:total-derivative, với một ánh xạ tuyến tính và một phần dư nhỏ so với $\lVert \mathbf{h} \rVert$, có trong các giáo trình của Stolz [@stolz1893] và Pierpont [@pierpont1905]. Fréchet tìm lại nó trong hai ghi chú năm 1911, và lúc đầu ông nghĩ rằng nó là mới [@frechet1911]. Trong bài báo năm 1912, ông viết rằng W. H. Young là người đầu tiên chỉ ra mọi ưu điểm của nó, trong cuốn sách năm 1910 và trong một số bài báo [@young1910]. Sau đó Fréchet mở rộng định nghĩa cho các hàm trên không gian các hàm, và đó là lý do đạo hàm toàn phần thường được gọi là đạo hàm Fréchet.

## Đi tiếp từ đây

Chương 5 chứng minh quy tắc dây chuyền cho đạo hàm toàn phần, $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$, và bất đẳng thức giá trị trung bình. Chương 6 lấy đạo hàm của các đạo hàm riêng, và các đạo hàm cấp hai cho định lý Taylor nhiều biến. Chương 7 dùng gradient để tìm cực đại và cực tiểu của hàm số, và trong Chương 9 các nhân tử Lagrange so sánh gradient của một hàm với gradient của một ràng buộc. Chương 8 chứng minh định lý hàm ngược và định lý hàm ẩn, trong đó đạo hàm là một ánh xạ tuyến tính khả nghịch. Chương 11 đổi biến trong tích phân bằng định thức Jacobi, như diện tích trong @fig:tot-jacobian-grid gợi ý.

## Sách khác

[@spivak1965, Chapter 2] định nghĩa đạo hàm là một ánh xạ tuyến tính, chứng minh tính duy nhất của nó và @thm:c1-implies-differentiable, và cho thêm ví dụ. [@rudin1976, Chapter 9] trình bày cùng nội dung cho các ánh xạ giữa các không gian định chuẩn. Trong Mathlib, đạo hàm toàn phần là `fderiv`, với mệnh đề `HasFDerivAt`, đạo hàm theo hướng là `lineDeriv`, gradient là `gradient`, và một ánh xạ thuộc lớp $C^1$ thỏa mãn `ContDiff ℝ 1` [@mathlib2026].
