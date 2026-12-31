---
title: "Khó đến đâu, mạnh đến đâu"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/09-ttp-frontier.md
source_hash: "1e031bc9"
translator: agent
reviewed_by: ""
---

## Điểm khó và điểm dễ

Tổng @eq:ttp-tutte có $2^{\lvert E \rvert}$ hạng tử, và công thức truy hồi của @thm:ttp-recursion có thể cần nhiều bước như vậy. Dù vậy, một số giá trị vẫn dễ tính: theo định lý ma trận-cây, $T(G; 1, 1)$ là một định thức, và trên hypebol $(x - 1)(y - 1) = 1$, đa thức là một tích đơn giản (@exr:ttp-hyperbola). Năm 1990, Jaeger, Vertigan và Welsh đã chứng minh rằng với đồ thị, đây gần như là tất cả các điểm dễ [@jaegervertiganwelsh1990]. Giá trị của $T(G)$ tại một điểm $(x, y)$ là #P-khó, trừ trên hypebol này và tại tám điểm
$$ (1, 1), \ (-1, -1), \ (0, -1), \ (-1, 0), \ (i, -i), \ (-i, i), \ (j, j^2), \ (j^2, j) , $$
trong đó $i^2 = -1$ và $j = e^{2 \pi i / 3}$. Ở đây #P-khó có nghĩa là một phương pháp nhanh cho các giá trị này sẽ cho một phương pháp nhanh cho mọi bài toán đếm của lớp #P. Chẳng hạn, theo @eq:ttp-chromatic, $P(G, 3) = \pm 3^{c} \, T(G; -2, 0)$, và $(-2, 0)$ không là một điểm ngoại lệ, nên việc đếm các cách tô màu bằng ba màu là #P-khó. Bài tổng quan [@ellismonaghanmerino2011] cho biết thêm rằng tại các điểm ngoại lệ, giá trị tính được trong thời gian đa thức. Điểm $(-1, -1)$ là chủ đề của @exr:ttp-bicycle.

## Nút và vật lý

Đa thức Jones là một bất biến của các nút và các vòng móc trong không gian. Cùng bài báo đó chỉ ra rằng việc tính đa thức này cho các vòng móc đan xen là #P-khó, như một trường hợp riêng của các kết quả của bài báo về $T$ [@jaegervertiganwelsh1990]. Trong vật lý, mô hình Potts gán cho mỗi đỉnh của một đồ thị một trạng thái lấy từ một tập hữu hạn cố định. Ở nhiệt độ không, dạng phản sắt từ của mô hình này được mô tả bởi đa thức sắc độ, và vì lý do đó các nhà vật lý nghiên cứu các nghiệm phức của đa thức này [@ellismonaghanmerino2011].

## Trong cuốn sách này và xa hơn

Hai chương tiếp theo của cuốn sách này bắt đầu từ đa thức đặc trưng, tức là giá trị của $T$ trên đường thẳng $y = 0$. Chương 12 tìm đa thức này cho một sắp xếp siêu phẳng. Chương 13 chỉ ra rằng nó đếm các miền của sắp xếp đó, và với sắp xếp siêu phẳng của một đồ thị, các miền là các định hướng không chu trình, tức là giá trị $T(G; 2, 0)$ của @prop:ttp-acyclic. D5, cuốn sách về mã, trình bày các đa thức trọng số và đồng nhất thức MacWilliams theo dạng mà lý thuyết mã dùng.
