---
title: "Có bao nhiêu mã ngắn?"
source: content/F13-proof-theory/03-ordinal-notations/04-onot-norm.md
source_hash: "4a3bfa85"
translator: agent
reviewed_by: ""
---

Có vô hạn mã nhỏ hơn $\omega$, và có vô hạn mã nằm giữa $\omega$ và $\omega \cdot 2$. Thứ tự không nói gì về độ dài của một tên. Mã của số 1000 có một nghìn ký hiệu $\omega$, còn $\omega^{\omega^\omega}$ có bốn ký hiệu mà đứng cao hơn mã đó rất nhiều. Trong mục này ta đo độ dài. Phép đo này sẽ cho ta các tập mã hữu hạn, và với các tập hữu hạn thì ta đếm được.

## Chuẩn

::: definition def:onot-norm (Chuẩn của một mã) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Viết $\alpha$ không dùng các dạng viết gọn. Khi đó **chuẩn của một ký hiệu số thứ tự** $\alpha$ là số $N(\alpha)$ các ký hiệu $\omega$ trong $\alpha$:
$$ N(0) = 0, \qquad N(\omega^{\alpha_1} + \dots + \omega^{\alpha_k}) = k + N(\alpha_1) + \dots + N(\alpha_k) . $$ {#eq:onot-norm}
:::

Vậy $N(1) = N(\omega^0) = 1$ và $N(n) = n$. Tiếp theo, $N(\omega) = 1 + N(1) = 2$, rồi $N(\omega^2) = 1 + N(2) = 3$, và $N(\omega^\omega) = 1 + N(\omega) = 3$. Với hai mã của @ex:onot-compare, ta được
$$ N(\omega^{\omega^2 + 1} + \omega^3) = (1 + 4) + (1 + 3) = 9, \qquad N(\omega^{\omega^2 + 1} + \omega^2 \cdot 5) = 5 + 5 \cdot 3 = 20 . $$
Mã nhỏ hơn có chuẩn lớn hơn. Chuẩn không tương thích với thứ tự, và nó cũng không được đặt ra để làm việc đó.

## Mã và cây

Trong @fig:onot-codes, mỗi đỉnh trừ gốc ứng với một ký hiệu $\omega$. Vậy một mã có chuẩn $n$ là một cây có $n + 1$ đỉnh. Có phải mỗi cây là một mã không? Các nhánh của một mã được xếp theo thứ tự giảm dần. Một cây có gốc trong tổ hợp thì không có thứ tự giữa các nhánh. Những cây như vậy được gọi là cây có gốc không gán nhãn: hai cây là một nếu cây này trở thành cây kia khi ta đổi thứ tự các nhánh (D2, @sec:smb-trees). Ta có thể sắp các nhánh, và chỉ có một cách sắp.

::: proposition prop:onot-trees (Mã là cây có gốc) {lean="none: Mathlib không có cây có gốc không gán nhãn"}
Gọi $t_n$ là số mã có chuẩn $n$.

1. Các mã có chuẩn $n$ tương ứng một-một với các cây có gốc không gán nhãn có $n + 1$ đỉnh.
2. Ta có $t_0 = 1$, và với $n \ge 1$
$$ t_n = \sum \; \binom{t_0 + i_1 - 1}{i_1} \binom{t_1 + i_2 - 1}{i_2} \cdots \binom{t_{n - 1} + i_n - 1}{i_n} , $$ {#eq:onot-trees}
trong đó tổng lấy trên mọi số $i_1, \dots, i_n \ge 0$ có $1 \cdot i_1 + 2 \cdot i_2 + \dots + n \cdot i_n = n$.
3. Với mỗi $n$, chỉ có hữu hạn mã có chuẩn nhiều nhất là $n$.
:::

::: proof

1. Cho $\alpha$ có các số mũ $\alpha_1, \dots, \alpha_k$. Cây của $\alpha$ gồm một gốc với các nhánh mang các cây của $\alpha_1, \dots, \alpha_k$. Bằng quy nạp theo chuẩn, ta chỉ ra rằng cây này có $N(\alpha) + 1$ đỉnh. Cây có $1$ đỉnh là gốc và $N(\alpha_i) + 1$ đỉnh cho mỗi nhánh, tổng cộng là $1 + k + N(\alpha_1) + \dots + N(\alpha_k) = 1 + N(\alpha)$. Bằng quy nạp theo số đỉnh, ta chỉ ra rằng mỗi cây có gốc không gán nhãn ứng với đúng một mã. Một cây như vậy được xác định bởi đa tập hữu hạn các nhánh của nó, tức là danh sách các nhánh mà không kể đến thứ tự. Theo giả thiết quy nạp, mỗi nhánh ứng với đúng một mã, nên cây được xác định bởi một đa tập hữu hạn các mã. Các mã được sắp thứ tự tuyến tính, nên một đa tập các mã có đúng một danh sách trong đó các mã không tăng. Danh sách này là danh sách các số mũ của đúng một mã.
2. Một mã có chuẩn $n \ge 1$ được xác định bởi đa tập các số mũ của nó. Gọi $i_j$ là số các số mũ có chuẩn $j - 1$, mỗi số mũ được đếm đúng bằng số lần nó xuất hiện. Mỗi số mũ trong số đó đóng góp $j$ vào chuẩn của tổng, nên $1 \cdot i_1 + 2 \cdot i_2 + \dots + n \cdot i_n = n$. Khi đã cho các số $i_j$, với mỗi $j$ ta chọn một đa tập gồm $i_j$ mã trong số $t_{j - 1}$ mã có chuẩn $j - 1$. Có $\binom{t_{j - 1} + i_j - 1}{i_j}$ đa tập như vậy (@thm:stars-and-bars).
3. Mỗi $t_n$ hữu hạn, theo phần 2 và quy nạp theo $n$.
:::

Từ @eq:onot-trees ta được lần lượt từng số. Với $n = 4$, có năm tổng: $4 = 1 + 1 + 1 + 1$ với một cách chọn, $2 + 1 + 1$ với một cách, $2 + 2$ với một cách, $3 + 1$ với $t_2 = 2$ cách, và $4$ với $t_3 = 4$ cách. Tổng cộng có chín cách. Chương trình của @sec:onot-computing liệt kê mọi mã, và nó tìm được

| Chuẩn $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số mã có chuẩn $n$ | 1 | 1 | 2 | 4 | 9 | 20 | 48 | 115 | 286 |

D2 đếm các cây có gốc theo một cách khác, bằng một phương trình cho hàm sinh của chúng (@thm:smb-rooted-trees), và được cùng các số này. Các số này cũng có trong bách khoa toàn thư về các dãy số nguyên [@oeisa000081].

::: example ex:onot-nine-codes (Chín mã có chuẩn 4)
Theo thứ tự tăng dần, chúng là
$$ 4, \quad \omega + 2, \quad \omega \cdot 2, \quad \omega^2 + 1, \quad \omega^3, \quad \omega^\omega + 1, \quad \omega^{\omega + 1}, \quad \omega^{\omega^2}, \quad \omega^{\omega^\omega} . $$
@fig:onot-trees cho thấy các cây của chúng. Mã nhỏ nhất có chuẩn $n$ là số $n$, với cây gồm một gốc có $n$ nhánh. Khi viết không dùng các dạng viết gọn, mã lớn nhất là một tháp gồm $n$ ký hiệu $\omega$, với cây là một đường không rẽ nhánh.
:::

::: figure fig:onot-trees {fig=f13-onot-trees width=1.0}
Chín mã có chuẩn 4 theo thứ tự tăng dần, cùng với các cây của chúng. Mỗi cây có năm đỉnh. Gốc là đỉnh ở dưới cùng, và các nhánh giảm dần từ trái sang phải.
:::

## Mã ngắn cho một cận của độ dài đường đi

Một dãy mã đi xuống từ $\omega$ có thể dài tùy ý, vì phần tử thứ hai có thể là bất kỳ số nào. Nếu các phần tử phải ngắn thì độ dài có một cận mà ta biết trước. Cho $\alpha_0 > \alpha_1 > \dots > \alpha_s$ là các mã có $N(\alpha_i) \le n$ với mỗi $i$. Chúng khác nhau, nên có nhiều nhất $t_0 + t_1 + \dots + t_n$ mã. Với $n = 5$, có nhiều nhất $1 + 1 + 2 + 4 + 9 + 20 = 37$ mã, và cả 37 mã có chuẩn nhiều nhất là 5, xếp theo thứ tự giảm dần, tạo thành một dãy như vậy.

Trong Chương 5, cận cho chuẩn được phép tăng chậm dọc theo dãy, chẳng hạn $N(\alpha_i) \le n + i$. Khi đó các dãy vẫn có một độ dài lớn nhất có thể đạt được. Với các mã dưới $\varepsilon_0$, độ dài này, xem như một hàm của $n$, tăng nhanh hơn mọi hàm mà số học Peano chứng minh được là toàn phần.

::: check chk:onot-norm

1. Tính $N(\omega^{\omega \cdot 2} \cdot 3 + \omega + 4)$.
2. Có những mã nào có chuẩn 3, và cây của chúng là những cây nào?
3. Với tổng thông thường, có phải $N(\alpha + \beta) = N(\alpha) + N(\beta)$ không?
:::
