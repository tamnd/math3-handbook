---
title: "Một mã không cần sắp xếp"
source: content/P5-information-theory/05-source-coding/06-srcd-elias.md
source_hash: "00befb88"
translator: agent
reviewed_by: ""
---

Thuật toán Huffman cần tất cả các xác suất cùng một lúc và sắp xếp chúng. Chứng minh của bất đẳng thức Kraft sắp xếp các độ dài. Có một mã không cần sắp xếp gì. Mã này tìm từ mã của một chữ cái dựa vào vị trí của chữ cái đó trong bảng chữ cái, và ý tưởng này dẫn tới các mã số học.

Cho $\mathcal{X}$ là một bảng chữ cái hữu hạn với một thứ tự cố định. Cắt khoảng đơn vị thành các đoạn, mỗi chữ cái một đoạn, theo thứ tự này. Đoạn của chữ cái $x$ là
$$ I(x) = \big[ F(x), \; F(x) + p(x) \big) , \qquad F(x) = \sum_{a < x} p(a) . $$ {#eq:srcd-piece}
Số $F(x)$ là tổng các xác suất của mọi chữ cái đứng trước $x$. Các đoạn không có điểm chung, và hợp của chúng là $[0, 1)$. Các chữ cái có $p(x) = 0$ có đoạn rỗng.

Khoảng của một từ nằm vừa trong $I(x)$ nếu từ đó đủ dài. Lấy điểm giữa của đoạn, và cắt danh sách các chữ số của điểm này sau đủ nhiều vị trí.

::: theorem thm:srcd-elias (Mã Shannon-Fano-Elias) {lean="none: chưa có trong Mathlib"}
Với mỗi chữ cái $x$ có $p(x) > 0$, gọi $m_x = F(x) + \frac12 p(x)$ là điểm giữa của đoạn của nó. Gọi $c(x)$ là từ gồm
$$ \ell_x = \Big\lceil \log \frac1{p(x)} \Big\rceil + 1 $$
chữ số nhị phân đầu tiên của $m_x$. Khi đó $J(c(x)) \subseteq I(x)$. Mã này là mã tiền tố, và nó giữ thứ tự: nếu $x < y$, thì $c(x)$ đứng trước $c(y)$ trong thứ tự từ điển. Độ dài trung bình của mã thỏa mãn $L < H(X) + 2$.
:::

::: proof
Đặt $z = 0.c(x)$. Ta cắt bỏ các chữ số, nên $z \le m_x < z + 2^{-\ell_x}$. Cách chọn $\ell_x$ cho $2^{-\ell_x} \le \frac12 p(x)$. Do đó
$$ z > m_x - 2^{-\ell_x} \ge m_x - \tfrac12 p(x) = F(x) , \qquad z + 2^{-\ell_x} \le m_x + \tfrac12 p(x) = F(x) + p(x) . $$
Vậy $J(c(x)) = [z, z + 2^{-\ell_x}) \subseteq I(x)$. Các đoạn không có điểm chung, nên theo @lem:srcd-intervals không từ nào là đoạn đầu của một từ khác. Với $x < y$, khoảng $J(c(x))$ nằm bên trái $J(c(y))$. Tại chữ số đầu tiên mà hai từ khác nhau, $c(x)$ có chữ số nhỏ hơn, vì số $0.c(x)$ nhỏ hơn số $0.c(y)$. Trung bình của $\ell_x < \log \frac1{p(x)} + 2$ nhỏ hơn $H(X) + 2$.
:::

Đây là **mã Shannon-Fano-Elias**. Các độ dài của mã này lớn hơn các độ dài của mã Shannon một đơn vị. Chữ số thêm này là cái giá cho thứ tự: không có nó, các từ có độ dài $\lceil \log(1/p(x)) \rceil$ cần một danh sách đã sắp xếp.

::: example ex:srcd-elias (Trở lại năm chữ cái)
Theo thứ tự $a, b, c, d, e$, các điểm giữa là 0.2, 0.5, 0.7, 0.85 và 0.95. Các độ dài là 3, 4, 4, 5, 5. Các từ là 001, 1000, 1011, 11011 và 11110. Trung bình là 3.8, kém hơn độ dài cố định 3. @fig:srcd-elias cho thấy các điểm giữa.
:::

::: figure fig:srcd-elias {fig=p5-srcd-elias width=0.9}
Mã Shannon-Fano-Elias của năm chữ cái. Chiều cao của một bậc là xác suất của chữ cái tương ứng. Dấu chấm là điểm giữa của bậc, và thanh đậm là khoảng của từ mã. Mỗi thanh nằm bên trong bậc của nó.
:::

Đối với từng chữ cái riêng lẻ, mã này kém. Ưu điểm của mã này là dùng được cho mọi bảng chữ cái, kể cả bảng chữ cái gồm tất cả các từ có độ dài $n$, mà không cần danh sách các từ khác. Hai chữ số cho cả khối là $\frac2n$ chữ số cho mỗi chữ cái. Chương trình chỉ cần số $F(x^n)$. Mục tiếp theo tính số này.

::: check chk:srcd-elias
1. Tính mã cho phân phối $(\frac12, \frac14, \frac14)$. Những từ nào có thể rút ngắn?
2. Vì sao chứng minh lấy điểm giữa của đoạn mà không lấy đầu mút trái?
:::
