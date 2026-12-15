---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/notes.md
source_hash: "5efd174e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bạn có biết? Trong một thời gian dài, đại số được viết bằng lời. Al-Khwarizmi, ở Baghdad vào nửa đầu thế kỉ thứ chín, viết “một bình phương và mười căn bằng ba mươi chín” cho $x^2 + 10x = 39$ [@oconnor1999a]. Khi viết bằng lời, một đa thức bậc 4 hoặc 5 khó đọc và càng khó nhân hơn. François Viète, một luật sư người Pháp, năm 1591 đã viết một cuốn sách trong đó các chữ cái thay cho các số: nguyên âm cho các số chưa biết và phụ âm cho các số đã biết [@oconnor2000a]. Với các chữ cái thay cho các hệ số, ta có thể phát biểu một quy tắc cho mọi đa thức cùng một loại một lúc, như trong $ax^2 + bx + c$.

Cách viết số mũ ở phía trên xuất hiện muộn hơn. René Descartes viết $x^3$ và $x^4$ trong cuốn Hình học (Géométrie) năm 1637, nhưng ông thường viết $xx$ cho $x^2$, và nhiều tác giả sau ông cũng làm như vậy [@cajori1928]. Descartes cũng khởi đầu thói quen dùng các chữ cái cuối $x$, $y$, $z$ cho các ẩn và các chữ cái đầu $a$, $b$, $c$ cho các số đã biết [@cajori1928].

Cách tính nhanh một giá trị ở Mục 2 mang tên William Horner, người đã công bố các bài báo về nó ở Anh từ năm 1819. Paolo Ruffini ở Ý đã có phương pháp này trước ông, và Chu Thế Kiệt (Zhu Shijie) ở Trung Quốc đã xem xét nó vào thế kỉ thứ mười ba [@oconnor2005h].

Từ “polynomial” (đa thức) được tạo theo mẫu của “binomial” (nhị thức), với từ Hy Lạp poly, “nhiều”, ở vị trí của bi, “hai”. Viète đã dùng từ này, và lần dùng đầu tiên được biết trong tiếng Anh là từ năm 1674 [@miller2026p]. Vậy một đa thức là một biểu thức có nhiều hạng tử, như một nhị thức có hai hạng tử.

## Kiến thức này dẫn tới đâu

Chương 4 cho các công thức ngắn cho những tích như $(a + b)^2$, và Chương 5 làm ngược lại phép nhân: nó viết một đa thức thành một tích. Trong Chương 6, sự kiện một tích bằng 0 chỉ khi một thừa số bằng 0 (@cor:poly-product-nonzero cho các đa thức, và sự kiện tương tự cho các số) trở thành công cụ chính để giải phương trình. Từ Chương 7 trở đi, đa thức bậc hai $ax^2 + bx + c$ là đối tượng chính: các nghiệm của nó, đồ thị của nó và giá trị lớn nhất hoặc nhỏ nhất của nó.

Trong S16, các đa thức được chia có dư, như các số tự nhiên, và định lí số dư liên hệ giá trị $p(r)$ với phép chia cho $x - r$. Trong các sách sau, các đa thức bậc cao xấp xỉ các hàm số khác, như $\sin x$ và $e^x$, và mối liên hệ với giá trị theo vị trí của Mục 5 quay trở lại: các phương pháp nhanh trên máy tính nhân các số lớn như nhân các đa thức.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] trình bày đa thức với nhiều bài toán về hệ số, như @exr:poly-coefficient, và họ giải thích bảng của một tích theo cùng cách. Rusczyk [@rusczyk2007] có một phần dài về đa thức, với phương pháp của @exr:poly-even-coefficients. Jacobs [@jacobs1979] nhân các đa thức bằng mô hình diện tích và bảng, như trong Mục 4. Sách giáo khoa lớp 9 của Nhật Bản [@kodaira1992b] bắt đầu năm học bằng phép khai triển các tích đa thức, trước các hằng đẳng thức đáng nhớ của Chương 4.
