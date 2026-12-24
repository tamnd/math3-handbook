---
title: "Đồ thị con chính quy"
source: content/D7-extremal-combinatorics/09-polynomial-method/03-capm-regular-subgraph.md
source_hash: "5bc64590"
translator: agent
reviewed_by: ""
---

## Nghiệm của các hệ bậc thấp

Một hệ phương trình tuyến tính thuần nhất có nhiều biến hơn phương trình thì có một nghiệm khác 0. Định lý tiếp theo nói rằng điều này cũng đúng modulo một số nguyên tố với các phương trình bậc cao hơn, nếu mỗi phương trình được đếm theo bậc của nó. Ở đây ta đặt $\deg 0 = 0$.

::: theorem thm:capm-chevalley (Chevalley)
Cho $p$ là một số nguyên tố, và cho $f_1, \dots, f_k \in \mathbb{F}_p[x_1, \dots, x_m]$ là các đa thức thỏa mãn $f_i(0) = 0$ với mọi $i$ và
$$ \deg f_1 + \dots + \deg f_k < m . $$
Khi đó có một điểm $s \ne 0$ trong $\mathbb{F}_p^m$ với $f_1(s) = \dots = f_k(s) = 0$.
:::

::: proof
Theo định lý nhỏ Fermat, $a^{p-1} = 1$ với mỗi $a \ne 0$ trong $\mathbb{F}_p$, và $0^{p-1} = 0$. Vậy $1 - a^{p-1}$ bằng 1 với $a = 0$ và bằng 0 với mọi $a$ khác. Đặt
$$ P(x) = \prod_{i=1}^{k} \big( 1 - f_i(x)^{p-1} \big) - \prod_{j=1}^{m} \big( 1 - x_j^{p-1} \big) . $$
Tích thứ nhất bằng 1 tại các nghiệm chung của các $f_i$ và bằng 0 tại mọi điểm khác. Tích thứ hai bằng 1 tại gốc tọa độ và bằng 0 tại mọi điểm khác. Do đó $P(0) = 1 - 1 = 0$, và chỉ còn phải tìm một điểm $s$ với $P(s) \ne 0$. Một điểm như vậy khác 0, nên tích thứ hai bằng 0 tại đó. Khi đó tích thứ nhất khác 0, và $s$ là một nghiệm chung.

Tích thứ nhất có bậc toàn phần không vượt quá $(p-1)(\deg f_1 + \dots + \deg f_k) < (p-1) m$. Vậy $P$ có bậc toàn phần $(p-1) m$, và hệ số của $x_1^{p-1} \cdots x_m^{p-1}$ là $-(-1)^m \ne 0$. Ta dùng @thm:capm-nullstellensatz với $t_j = p - 1$ và $S_j = \mathbb{F}_p$. Tập này có $p > t_j$ phần tử, nên điểm $s$ tồn tại.
:::

Điều kiện $f_i(0) = 0$ là cần thiết: các phương trình $x_1 = 0$ và $x_1 + 1 = 0$ với ba biến không có nghiệm chung. Cận của các bậc cũng cần thiết. Với $p = 3$, đa thức $x_1^2 + x_2^2$ có bậc 2 với hai biến, và nghiệm duy nhất của nó là gốc tọa độ.

## Bậc không hoặc bậc ba

Khi nào một đồ thị chứa một đồ thị con chính quy bậc 3, tức là một đồ thị con khác rỗng mà mỗi đỉnh có bậc 3? Chắc chắn cần có bậc trung bình lớn, nhưng không rõ phải chọn các cạnh như thế nào. Ta để một phương trình modulo 3 chọn chúng.

Trong mục này, một đồ thị là hữu hạn và không có khuyên, nhưng hai đỉnh có thể được nối bằng nhiều cạnh. Bậc của một đỉnh là số cạnh tại đỉnh đó.

::: theorem thm:capm-regular-subgraph (Alon-Friedland-Kalai)
Cho $G$ là một đồ thị hữu hạn không có khuyên, cho phép có cạnh bội. Giả sử bậc trung bình của $G$ lớn hơn 4 và bậc lớn nhất không vượt quá 5. Khi đó $G$ chứa một đồ thị con chính quy bậc 3.
:::

Ý tưởng là gán cho mỗi cạnh $e$ một biến $x_e$ trong $\mathbb{F}_3$ và giữ lại các cạnh có $x_e \ne 0$. Số $x_e^2$ bằng 1 với các cạnh này và bằng 0 với các cạnh khác. Vậy tổng của các số $x_e^2$ tại một đỉnh là bậc mới của đỉnh đó, tính modulo 3.

::: proof
Giả sử $G$ có $n$ đỉnh và $m$ cạnh. Bậc trung bình là $\frac{2m}{n} > 4$, nên $m > 2n$. Với mỗi đỉnh $v$, đặt
$$ f_v = \sum_{e \ni v} x_e^2 \in \mathbb{F}_3[x_e : e \text{ là một cạnh}] , $$
trong đó tổng lấy theo mọi cạnh tại $v$. Đây là $n$ đa thức của $m$ biến với $f_v(0) = 0$. Mỗi đa thức có bậc không vượt quá 2, nên tổng các bậc không vượt quá $2n < m$. Theo @thm:capm-chevalley với $p = 3$, có một nghiệm chung $s \ne 0$.

Gọi $H$ là tập các cạnh $e$ có $s_e \ne 0$. Tập này khác rỗng. Với mỗi đỉnh $v$, số cạnh của $H$ tại $v$ là $\sum_{e \ni v} s_e^2 = 0$ trong $\mathbb{F}_3$, nên số này chia hết cho 3. Số này không vượt quá 5, nên nó bằng 0 hoặc 3. Các đỉnh có ba cạnh thuộc $H$ và các cạnh của $H$ tạo thành một đồ thị con chính quy bậc 3.
:::

Bậc trung bình chỉ được dùng để có $2n < m$, và bậc lớn nhất chỉ để loại bậc 6 và các bội lớn hơn của 3. Chứng minh không dùng cấu trúc nào của $G$, và không cho biết cách tìm đồ thị con đó một cách nhanh chóng.

::: corollary cor:capm-four-regular (Thêm một cạnh)
Cho $G$ là một đồ thị hữu hạn không có khuyên mà mỗi đỉnh có bậc 4, và thêm một cạnh giữa hai đỉnh khác nhau. Đồ thị mới chứa một đồ thị con chính quy bậc 3.
:::

::: proof
Bây giờ có hai đỉnh bậc 5 và các đỉnh còn lại có bậc 4. Vậy bậc trung bình lớn hơn 4, và bậc lớn nhất là 5.
:::

@fig:capm-regular cho thấy một ví dụ. Cạnh mới không nhất thiết phải nằm trong đồ thị con chính quy bậc 3.

::: figure fig:capm-regular {fig=d7-capm-regular width=1}
Các đỉnh là $0, \dots, 6$, và đỉnh $i$ được nối với $i + 1$ và $i + 2$ modulo 7. Đồ thị này chính quy bậc 4. Ta thêm cạnh giữa $0$ và $3$. Sáu cạnh đậm nối từng cặp trong các đỉnh 0, 1, 2, 3. Vậy chúng tạo thành một đồ thị con chính quy bậc 3 có bốn đỉnh, và các đỉnh 4, 5, 6 bị bỏ lại.
:::

::: pitfall pit:capm-average-four (Bậc trung bình 4 là chưa đủ)
Lấy ba đỉnh và nối từng cặp đỉnh bằng hai cạnh. Mỗi đỉnh có bậc 4. Một đồ thị con chính quy bậc 3 trên 3 đỉnh sẽ có $\frac{3 \cdot 3}{2}$ cạnh, và đây không phải là số nguyên. Trên 2 đỉnh thì chỉ có 2 cạnh. Vậy đồ thị này không có đồ thị con chính quy bậc 3, và không thể thay cận 4 của bậc trung bình trong @thm:capm-regular-subgraph bằng một cận nhỏ hơn hoặc bằng điều kiện “ít nhất là 4”.
:::

::: remark rem:capm-other-primes (Các số nguyên tố khác)
Cùng chứng minh đó, với $x_e^{p-1}$ thay cho $x_e^2$, dùng được cho mỗi số nguyên tố $p$. Một đồ thị hữu hạn không có khuyên, có bậc trung bình lớn hơn $2p - 2$ và bậc lớn nhất không vượt quá $2p - 1$, chứa một đồ thị con chính quy bậc $p$. N. Alon, S. Friedland và G. Kalai chứng minh điều này cho cả mọi lũy thừa của số nguyên tố [@alonfriedland1984]. Khi đó ta cần một định lý của J. Olson thay cho @thm:capm-chevalley, và @exr:capm-olson chứng minh định lý ấy bằng đa thức.
:::

## Số nghiệm {#sec:capm-link-t5 link=T5}

@thm:capm-chevalley cho thêm một nghiệm ngoài nghiệm tầm thường. [[chevalley-warning-theorem|Định lý Chevalley-Warning]] trong T5 nói nhiều hơn: số nghiệm chung chia hết cho $p$, cả trên các trường hữu hạn lớn hơn và không cần điều kiện $f_i(0) = 0$ (@thm:lpos-chevalley-warning). Nếu $f_i(0) = 0$ với mọi $i$, thì số này ít nhất là 1, nên nó ít nhất là $p$. T5 dùng định lý này để chứng minh rằng trên $\mathbb{F}_q((t))$, mỗi đa thức thuần nhất bậc $d$ có nhiều hơn $d^2$ biến có một nghiệm khác 0.

::: check chk:capm-regular-subgraph
1. Chứng minh của @thm:capm-regular-subgraph có bao nhiêu phương trình và bao nhiêu biến với đồ thị của @fig:capm-regular?
2. Tại sao ta dùng $x_e^2$ mà không dùng $x_e$?
3. Cho một đồ thị có bậc trung bình lớn hơn 4 và bậc lớn nhất là 6. Chứng minh vẫn cho ta điều gì?
:::
