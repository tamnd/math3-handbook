---
title: "Ghi chú"
source: content/N9-partial-differential-equations/03-laplace-equation/notes.md
source_hash: "d23e1b58"
translator: agent
reviewed_by: ""
---

## Lịch sử

Laplace nghiên cứu lực hút của các phỏng cầu trong một chuyên khảo xuất bản năm 1785 [@laplace1785]. Ở đó ông dùng một phương trình cho thế trong tọa độ cầu, và về sau ông viết nó dưới dạng $V_{xx} + V_{yy} + V_{zz} = 0$. Newton đã tìm ra lực hút của các vỏ cầu từ một thế kỷ trước đó [@newton1687].

Năm 1840, Gauss chứng minh rằng trung bình của một thế trên một mặt cầu không chứa khối lượng nào bên trong bằng giá trị tại tâm. Ông kết luận rằng một thế không thể có cực đại hay cực tiểu trong một miền không gian không có khối lượng [@gauss1840]. Cuốn sách năm 1887 của Harnack về thế lôgarit chứa bất đẳng thức cho các hàm dương và nguyên lý cho các dãy đơn điệu, trong mặt phẳng [@harnack1887].

Eberhard Hopf tìm ra nguyên lý cực đại mạnh cho các phương trình có hệ số biến thiên vào năm 1927. Năm 1952, ông công bố bổ đề về điểm biên, trong một bài báo dài ba trang [@hopf1952]. Olga Oleinik chứng minh nó một cách độc lập trong cùng năm đó. Bài báo năm 1940 của Weyl chứa bổ đề của @sec:plp-weyl [@weyl1940].

## Đi tiếp từ đây

Chương 4 giải bài toán Dirichlet, bằng công thức Poisson cho các hình cầu và sau đó bằng phương pháp Perron cho các tập tổng quát. Chương 5 chứng minh các tính chất giá trị trung bình và một nguyên lý cực đại cho phương trình truyền nhiệt. Chương 7 tìm các hàm riêng của toán tử Laplace trong một không gian các hàm khả tích, và @thm:plp-weyl cho thấy chúng trơn. Chương 8 tìm các nghiệm có năng lượng nhỏ nhất.

## Sách khác

[@evans2010, Section 2.2] trình bày tính chất giá trị trung bình, các đánh giá và bất đẳng thức Harnack theo cùng thứ tự. Mục 6.4.2 của sách này có bổ đề Hopf cho các phương trình eliptic tổng quát. [@john1982, Chapter 4] ngắn gọn và dùng nghiệm cơ bản từ sớm. [@gilbargtrudinger2001, Chapters 2 and 3] là tài liệu tham khảo chuẩn cho nguyên lý cực đại, phương pháp Perron và bổ đề Hopf.

Mathlib định nghĩa `InnerProductSpace.HarmonicOnNhd`. Nó có tính chất giá trị trung bình trong mặt phẳng dưới tên `HarmonicOnNhd.circleAverage_eq`, và định lý Liouville trong mặt phẳng dưới tên `InnerProductSpace.bounded_harmonic_on_complex_plane_is_constant` [@mathlib2026]. Tính chất giá trị trung bình trong $\mathbb{R}^n$, nguyên lý cực đại mạnh cho hàm điều hòa trong $\mathbb{R}^n$ và bổ đề Weyl chưa có trong Mathlib.
