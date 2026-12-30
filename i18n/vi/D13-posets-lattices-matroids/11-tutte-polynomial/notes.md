---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/notes.md
source_hash: "aeeb1667"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1954 của W. T. Tutte về đa thức sắc độ định nghĩa *đa thức lưỡng sắc* $\chi(G, x, y)$ của một đồ thị liên thông [@tutte1954b]. Ông đánh số các cạnh, định nghĩa độ hoạt động trong và độ hoạt động ngoài của mỗi cây khung, và đặt $\chi(G, x, y) = \sum x^{r(T)} y^{s(T)}$ theo các cây khung $T$, trong đó $r(T)$ và $s(T)$ đếm các cạnh hoạt động. Sau đó ông chứng minh rằng tổng không phụ thuộc vào cách đánh số. Trong bài báo của ông, một cạnh là hoạt động khi nó là cạnh *lớn nhất* của chu trình của nó hoặc của lát cắt của nó. Chương này dùng cạnh nhỏ nhất, như trong @sec:glt-broken-circuits, và theo @thm:ttp-activities, hai cách chọn cho cùng một đa thức. Cùng bài báo đó ghi nhận rằng $\chi(G, 1, 1)$ là số cây khung. Bài báo đếm các *chu trình màu* trên các lớp thặng dư modulo $n$, chính là các $\mathbb{Z}_n$-luồng khác không khắp nơi của @def:ttp-flow, và biểu diễn số của chúng qua đa thức lưỡng sắc. Bài báo phỏng đoán rằng mọi đồ thị không có cầu đều có một luồng như vậy với mọi $n \ge 5$, và chỉ ra rằng không thể thay $5$ bằng $4$, vì đồ thị Petersen [@tutte1954b].

Bài tổng quan của J. A. Ellis-Monaghan và C. Merino ghi công đa thức này cho các bài báo năm 1947, 1954 và 1967 của Tutte [@ellismonaghanmerino2011]. Bài tổng quan nêu bài báo năm 1947 của ông [@tutte1947b], luận án năm 1948 của ông và bài báo năm 1967 của ông cho luật xóa và co. Về các chứng minh của tính chất phổ dụng, bài tổng quan dẫn người đọc đến T. Brylawski [@brylawski1972] và các tác giả sau đó, và gọi matroid là miền xác định tự nhiên của $T$ và nêu một bài báo của H. H. Crapo [@crapo1969] cho các lý do của điều đó. Chúng tôi không mở các bài báo năm 1947, 1967, 1969 và 1972, nên các ghi chú này không nói mỗi bài báo đó chứng minh điều gì.

Cùng bài tổng quan đó cho biết năm 1976 F. Jaeger đã chứng minh rằng mọi đồ thị không có cầu đều có một luồng khác không khắp nơi với tám giá trị, trước khi P. D. Seymour giảm tám xuống sáu [@seymour1981]. T. Johnsen, J. Roksvold và H. Verdure phát biểu rằng hệ thức giữa các đa thức trọng số và đa thức Tutte được C. Greene thiết lập đầu tiên [@greene1976; @johnsenroksvoldverdure2016]. J. MacWilliams đã chứng minh đồng nhất thức mang tên bà cho các trọng số của một mã và mã đối ngẫu của nó năm 1963 [@macwilliams1963].

## Đi tiếp từ đây

Đa thức đặc trưng, tức là giá trị của $T$ trên đường thẳng $y = 0$, là chủ đề của hai chương tiếp theo về sắp xếp siêu phẳng. Chứng minh của @thm:ttp-universal bằng quy nạp là mẫu cho nhiều bất biến khác có một luật xóa và co. Bài tổng quan [@ellismonaghanmerino2011] liệt kê nhiều bất biến như vậy, trong đó có các đa thức từ lý thuyết mạng, sinh học và vật lý.

## Sách khác

- J. Oxley, Matroid Theory (Lý thuyết matroid), ấn bản thứ hai [@oxley2011]. Sách chuẩn về matroid. Sách trình bày minor, tính đối ngẫu và matroid biểu diễn được, những thứ mà chương này dùng.
- J. A. Ellis-Monaghan và C. Merino, “Graph polynomials and their applications I: the Tutte polynomial” (Các đa thức đồ thị và ứng dụng của chúng I: đa thức Tutte) [@ellismonaghanmerino2011]. Một bài tổng quan cho đồ thị, với tính chất phổ dụng, luồng, độ tin cậy và độ phức tạp của các giá trị, và với một danh sách tài liệu tham khảo dài.
