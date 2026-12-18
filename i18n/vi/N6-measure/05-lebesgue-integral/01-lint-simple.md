---
title: Tích phân của một hàm đơn giản
source: content/N6-measure/05-lebesgue-integral/01-lint-simple.md
source_hash: "d4940eba"
translator: agent
reviewed_by: ""
---

Hàm đơn giản $\varphi$ của @fig:lint-opening nhận giá trị $2$ trên một tập có độ đo khoảng $0.56$. Trên tập đó, phần diện tích dưới $\varphi$ là một hợp các hình chữ nhật cao $2$ với tổng bề rộng $0.56$, nên nó bằng $2 \cdot 0.56$. Các mức khác góp thêm các hình chữ nhật của chúng. Vậy diện tích dưới một hàm đơn giản là một tổng các giá trị nhân với các độ đo, và tổng này không cần giới hạn nào.

## Định nghĩa

Trên một không gian độ đo $(X, \mathcal{A}, \mu)$, độ đo của một tập có thể bằng $\infty$. Vì vậy ta dùng các phép tính của $[0, \infty]$: $a + \infty = \infty$, $a \cdot \infty = \infty$ với $a > 0$, và $0 \cdot \infty = 0$. Quy tắc cuối nói rằng giá trị $0$ trên một tập có độ đo vô hạn không thêm diện tích nào, như với hàm $0$ trên $\mathbb{R}$.

::: definition def:lint-simple-integral (Tích phân của một hàm đơn giản)
Cho $\varphi \ge 0$ là một hàm đơn giản trên một không gian độ đo $(X, \mathcal{A}, \mu)$, với dạng chuẩn $\varphi = \sum_{i=1}^k a_i \mathbf{1}_{A_i}$ của @def:mfn-simple. **Tích phân của hàm đơn giản** $\varphi$ là
$$ \int \varphi \, d\mu = \sum_{i=1}^k a_i \, \mu(A_i) \in [0, \infty] . $$
:::

Chẳng hạn, $\mathbf{1}_{\mathbb{Q}}$ trên $\mathbb{R}$ với độ đo Lebesgue $m$ có tích phân $1 \cdot m(\mathbb{Q}) + 0 \cdot m(\mathbb{R} \setminus \mathbb{Q}) = 0 + 0 \cdot \infty = 0$. Tích phân Riemann của N1 hoàn toàn không xử lý được hàm này (@prop:ri-dirichlet).

## Các dạng khác của cùng một hàm

Trong Chương 4, hàm $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$ có dạng chuẩn với giá trị $1$ trên $[0, 1)$, $3$ trên $[1, 2]$ và $2$ trên $(2, 3]$. Định nghĩa cho $1 \cdot 1 + 3 \cdot 1 + 2 \cdot 1 = 6$. Dạng thứ nhất cho ngay cùng số đó: $1 \cdot m([0, 2]) + 2 \cdot m([1, 3]) = 2 + 4 = 6$. @fig:lint-refinement cho thấy lý do. Các mảnh của phép làm mịn chung là cùng những hình chữ nhật, được xếp chồng theo hai cách.

::: figure fig:lint-refinement {fig=n6-lint-refinement width=0.9}
Hai dạng của $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$. Bên trái: hai số hạng, một khối cao $1$ trên $[0, 2]$ và một khối cao $2$ trên $[1, 3]$, xếp chồng lên nhau. Bên phải: dạng chuẩn, với các giá trị $1$, $3$ và $2$ trên ba mảnh $[0, 1)$, $[1, 2]$ và $(2, 3]$. Cả hai hình có diện tích $6$.
:::

::: proposition prop:lint-well-defined (Tích phân của một hàm đơn giản)
Cho $\varphi, \psi \ge 0$ là các hàm đơn giản trên $(X, \mathcal{A}, \mu)$.

1. Nếu $\varphi = \sum_{j=1}^m c_j \mathbf{1}_{E_j}$ với $c_j \ge 0$ và các tập đo được $E_j$, có thể chồng lên nhau, thì $\int \varphi \, d\mu = \sum_{j=1}^m c_j \, \mu(E_j)$.
2. Với $a, b \ge 0$, $\int (a\varphi + b\psi) \, d\mu = a \int \varphi \, d\mu + b \int \psi \, d\mu$.
3. Nếu $\varphi \le \psi$ thì $\int \varphi \, d\mu \le \int \psi \, d\mu$.
:::

::: proof
1. Với mỗi tập $J \subseteq \{1, \dots, m\}$, gọi $B_J$ là tập các điểm nằm trong $E_j$ đúng với các $j \in J$. Các tập $B_J$ đo được và rời nhau, và $\varphi = \sum_{j \in J} c_j$ trên $B_J$. Mỗi $E_j$ là hợp rời của các $B_J$ với $j \in J$. Mỗi tập $A_i$ của dạng chuẩn là hợp rời của các $B_J$ với $\sum_{j \in J} c_j = a_i$. Theo tính cộng tính của $\mu$,
$$ \sum_i a_i \, \mu(A_i) = \sum_J \Big( \sum_{j \in J} c_j \Big) \mu(B_J) = \sum_j c_j \sum_{J \ni j} \mu(B_J) = \sum_j c_j \, \mu(E_j) . $$
Mọi số hạng đều nằm trong $[0, \infty]$, nên thứ tự của các tổng không quan trọng.

2. Viết $\varphi = \sum a_i \mathbf{1}_{A_i}$ và $\psi = \sum b_l \mathbf{1}_{B_l}$ ở dạng chuẩn. Khi đó $a\varphi + b\psi = \sum_i a a_i \mathbf{1}_{A_i} + \sum_l b b_l \mathbf{1}_{B_l}$ là một dạng với các tập chồng lên nhau, và phần 1 cho điều cần chứng minh.

3. Hàm $\psi - \varphi \ge 0$ là hàm đơn giản, và $\psi = \varphi + (\psi - \varphi)$. Phần 2 cho $\int \psi = \int \varphi + \int (\psi - \varphi) \ge \int \varphi$.
:::

Mục sau dùng thêm một sự kiện. Cố định một hàm đơn giản $\varphi = \sum a_i \mathbf{1}_{A_i} \ge 0$, và đặt $\nu(E) = \int \varphi \mathbf{1}_E \, d\mu = \sum_i a_i \, \mu(A_i \cap E)$ với $E$ đo được. Mỗi ánh xạ $E \mapsto \mu(A_i \cap E)$ là một độ đo, và một tổng hữu hạn các độ đo với các trọng số $a_i \ge 0$ là một độ đo. Vậy $\nu$ là một độ đo, và tính liên tục của @thm:salg-continuity áp dụng được cho nó.

## Tính toán với phân số chính xác

Gói `examples/N6/integral` lưu một hàm đơn giản trên đường thẳng dưới dạng một biểu diễn: một danh sách các số hạng $c \, \mathbf{1}_E$, trong đó $E$ là một hợp các khoảng $[a, b)$ với các đầu mút hữu tỉ. Nó tính tích phân theo hai cách, từ biểu diễn đó và từ dạng chuẩn, bằng phân số chính xác, và các bài kiểm thử kiểm tra rằng hai kết quả trùng nhau.

::: algorithm alg:lint-simple (Tích phân của một hàm đơn giản từ hai dạng)
1. cho các số hạng $c_j \mathbf{1}_{E_j}$, mỗi $E_j$ là một hợp các khoảng rời nhau $[a, b)$
2. từ biểu diễn: trả về $\sum_j c_j \, m(E_j)$, với $m([a, b)) = b - a$
3. từ phép làm mịn: sắp xếp mọi đầu mút $a$ và $b$ thành $p_0 < p_1 < \dots < p_r$
4. với mỗi mảnh $[p_{s-1}, p_s)$
5. | tìm giá trị $v = \sum \{ c_j : [p_{s-1}, p_s) \subseteq E_j \}$
6. | cộng $p_s - p_{s-1}$ vào độ đo của mức $v$
7. trả về $\sum_v v \cdot m(\{\varphi = v\})$
:::

Bước 2 là

```go file=examples/N6/integral/integral.go region=form
s := new(big.Rat)
for _, t := range form {
    s.Add(s, new(big.Rat).Mul(t.C, Measure(t.Set)))
}
return s
```

Với hàm của @fig:lint-refinement, khi thay các khoảng đóng bằng các khoảng nửa mở, cả hai cách đều cho $6$. Các đầu mút của các khoảng có độ đo $0$, nên chúng không làm thay đổi tích phân. Với $\frac12 \mathbf{1}_{[0, 1/3) \cup [1/2, 1)} - \frac34 \mathbf{1}_{[1/4, 3/4)} + \frac13 \mathbf{1}_{[0, 1)}$ cả hai đều cho $\frac38$. Biểu diễn này có một hệ số âm. Những hàm như vậy khả tích theo nghĩa của @sec:lint-integrable, và thuật toán cũng đúng với chúng.

::: check chk:lint-simple
1. Tính $\int \varphi \, dm$ với $\varphi = 3 \cdot \mathbf{1}_{[0, 1]} + \mathbf{1}_{[0, 4]}$ theo hai cách.
2. Cho $\mu$ là độ đo đếm trên $\mathbb{N}$. Tính $\int \mathbf{1}_{\{1, 2, 3\}} \, d\mu$ và $\int \mathbf{1}_{\mathbb{N}} \, d\mu$.
3. Vì sao cần quy tắc $0 \cdot \infty = 0$ cho tích phân của $\mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$?
:::
