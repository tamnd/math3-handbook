---
title: "Độ lớn của các số"
source: content/C17-convex-analysis/07-polyhedra-complexity/04-lpcx-bits.md
source_hash: "6bd113fe"
translator: agent
reviewed_by: ""
---

Hệ $x_1 = 2$ và $x_{i + 1} = 2 x_i$ với $i < n$ có nghiệm duy nhất $x_i = 2^i$. Dữ liệu là các số nguyên nhỏ, nhưng $x_n = 2^n$ cần $n + 1$ chữ số nhị phân. Các số trong một đỉnh có thể lớn đến mức nào, khi đo theo độ dài của dữ liệu? Và một thành phần khác không có thể nhỏ đến mức nào? Mục này cho cả hai cận. Phương pháp ellipsoid của @sec:lpcx-ellipsoid cần chúng.

## Độ dài bit

::: definition def:lpcx-bit-size (Độ dài bit) {lean="none: Mathlib không có độ dài mã hóa của các ma trận hữu tỉ"}
Với một số hữu tỉ $r = p/q$ ở dạng tối giản với $q \ge 1$, đặt
$$ \operatorname{size}(r) = 1 + \lceil \log_2(\lvert p \rvert + 1) \rceil + \lceil \log_2(q + 1) \rceil . $$
Với $A \in \mathbb{Q}^{m \times n}$ và $b \in \mathbb{Q}^m$, đặt $\operatorname{size}(A) = m n + \sum_{i, j} \operatorname{size}(a_{i j})$ và $\operatorname{size}(b) = m + \sum_i \operatorname{size}(b_i)$. **Độ dài bit của quy hoạch tuyến tính** với dữ liệu $A$, $b$ và $c$ là $\operatorname{size}(A) + \operatorname{size}(b) + \operatorname{size}(c)$, và độ dài bit của hệ $A x \le b$ là $L = \operatorname{size}(A) + \operatorname{size}(b)$.
:::

Số $1$ đầu tiên dùng để lưu dấu. Vậy $\operatorname{size}(0) = 2$, $\operatorname{size}(\pm 1) = 3$, $\operatorname{size}(2) = 4$ và $\operatorname{size}(\frac12) = 4$. Mỗi phần tử có độ dài ít nhất $2$. Đặt
$$ L_0 = \sum_{i, j} (\operatorname{size}(a_{i j}) - 1) + \sum_i (\operatorname{size}(b_i) - 1) = L - 2 m (n + 1) . $$
Cho $\sigma_i$ là phần của tổng này đến từ hàng $i$ của $[A \ b]$, nên $\sum_i \sigma_i = L_0$ và $\sigma_i \ge n + 1$.

Với $r = p/q$, $(\lvert p \rvert + q) \le (\lvert p \rvert + 1) q < (\lvert p \rvert + 1)(q + 1) \le 2^{\operatorname{size}(r) - 1}$. Nhân hàng $i$ của $[A \ b]$ với tích $q_i$ của các mẫu số trong hàng đó. Ta được một hàng nguyên $[a_i'^{\mathsf T} \ b_i']$, và hệ $A' x \le b'$ có cùng tập nghiệm. Nếu hàng đó chứa $p_k/q_k$ với $k = 1, \dots, n + 1$, thì tổng các giá trị tuyệt đối của các phần tử mới của nó là $\sum_k \lvert p_k \rvert \prod_{l \ne k} q_l < \prod_k (\lvert p_k \rvert + q_k)$, nên
$$ \lVert [a_i'^{\mathsf T} \ b_i'] \rVert_1 < 2^{\sigma_i} , \qquad q_i < 2^{\sigma_i} . $$ {#eq:lpcx-row-bound}
Một ma trận vuông $D$ có $\lvert \det D \rvert \le \prod_i \lVert d_i \rVert_1$, với tích lấy trên các hàng $d_i$ của nó: hãy khai triển định thức thành các tích của một phần tử từ mỗi hàng. Vậy mỗi ma trận con vuông $D$ của $[A' \ b']$, với ít nhất một hàng, thỏa mãn
$$ \lvert \det D \rvert < 2^{L_0} . $$ {#eq:lpcx-det-bound}

::: lemma lem:lpcx-vertex-bits (Độ lớn của các đỉnh) {lean="none: Mathlib không có độ dài mã hóa của các ma trận hữu tỉ"}
Cho $A x \le b$ là một hệ hữu tỉ và $P = \{ x : A x \le b \}$.

1. Mỗi đỉnh $v$ của $P$ có dạng $v = \alpha/\beta$ với một vectơ nguyên $\alpha$ và một số nguyên $\beta \ne 0$ thỏa mãn $\lvert \alpha_j \rvert < 2^{L_0}$ và $\lvert \beta \rvert < 2^{L_0}$. Vậy mỗi thành phần $v_j$ bằng $0$ hoặc thỏa mãn $2^{-L_0} < \lvert v_j \rvert < 2^{L_0}$.
2. Nếu $P \ne \emptyset$, thì $P$ có một điểm có dạng như trong (1).
:::

::: proof
(1) Theo @prop:lpcx-faces, $I(v)$ chứa $n$ hàng độc lập $J$, và $A'_J v = b'_J$. Theo quy tắc Cramer, $v_j = \det D_j / \det A'_J$, trong đó $D_j$ là $A'_J$ với cột $j$ được thay bằng $b'_J$. Cả hai đều là ma trận con vuông của $[A' \ b']$, nếu không kể thứ tự các cột, nên @eq:lpcx-det-bound áp dụng được. Một số nguyên khác không có giá trị tuyệt đối ít nhất là $1$, và điều này cho các cận của $v_j$.

(2) Cho $r = \operatorname{rank} A$. Nếu $r = 0$, thì $A = 0$, $b \ge 0$, và $x = 0$ thỏa mãn. Trong trường hợp ngược lại, chọn $r$ cột độc lập $K$ của $A$, và cho $A_{\cdot K}$ là ma trận gồm các cột này. Với $x \in P$, $A x$ nằm trong không gian cột của $A$, và không gian này cũng là không gian cột của $A_{\cdot K}$. Vậy $A x = A_{\cdot K} z$ với một $z$ nào đó, và $Q = \{ z \in \mathbb{R}^K : A_{\cdot K} z \le b \}$ khác rỗng. Một đường thẳng trong $Q$ sẽ có một vectơ chỉ phương $e \ne 0$ với $A_{\cdot K} e = 0$, trái với tính độc lập của các cột. Vậy $Q$ có một đỉnh $z$ theo @prop:cvxs-pointed. Hệ của $Q$ có ít phần tử hơn, nên số $L_0$ của nó không vượt quá số $L_0$ của $A x \le b$, và (1) áp dụng được cho $z$. Đặt $x_K = z$ và $x_j = 0$ với $j \notin K$. Khi đó $A x = A_{\cdot K} z \le b$.
:::

::: example ex:lpcx-powers (Một hệ có một thành phần $2^n$)
Viết $x_1 = 2$ và $2 x_i - x_{i + 1} = 0$ thành các cặp bất đẳng thức. Các phần tử của $2n$ hàng này là $0$, $\pm 1$ và $\pm 2$. Mỗi hàng có $\sigma_i = n + 4$, nên $L_0 = 2n(n + 4)$, và nghiệm $x_i = 2^i$ thỏa mãn (1). Độ dài của $x_n$ tăng tuyến tính theo $n$, nên số chữ số của một đỉnh không bị chặn bởi một hằng số nhân với số chữ số của một phần tử của dữ liệu. Phép thử `TestPowerOfTwo` tìm đỉnh này với $n = 10$ bằng số nguyên chính xác.
:::

## Nới lỏng hệ

Viết $\mathbf{1}$ cho vectơ gồm các số $1$ và $B(z, r)$ cho hình cầu đóng.

::: lemma lem:lpcx-relaxation (Nới lỏng) {lean="none: Mathlib không có độ dài mã hóa của các ma trận hữu tỉ"}
Cho $A x \le b$ là một hệ hữu tỉ có độ dài bit $L$, và đặt $\varepsilon = 2^{-2L}$ và $P_\varepsilon = \{ x : A x \le b + \varepsilon \mathbf{1} \}$.

1. Nếu $A x \le b$ có nghiệm, thì $P_\varepsilon$ chứa một hình cầu $B(\bar x, 2^{-3L})$ nằm trong $B(0, 2^L)$.
2. Nếu $A x \le b$ vô nghiệm, thì $A x \le b + \varepsilon \mathbf{1}$ vô nghiệm.
:::

::: proof
(1) Cho $\bar x$ là điểm của phần (2) của @lem:lpcx-vertex-bits, và $r = 2^{-3L}$. Vì $q_i \ge 1$, @eq:lpcx-row-bound cho $\lVert a_i \rVert \le \lVert a_i \rVert_1 \le \lVert a_i' \rVert_1 < 2^{\sigma_i} \le 2^{L}$. Với $\lVert z - \bar x \rVert \le r$, điều này cho $a_i^{\mathsf T} z \le b_i + \lVert a_i \rVert r < b_i + 2^{-2L}$. Ngoài ra $\lVert \bar x \rVert + r \le \sqrt n \, 2^{L_0} + 1 \le (\sqrt n + 1) 2^{L_0}$, và $\sqrt n + 1 \le 2^{2(n + 1)} \le 2^{L - L_0}$. Vậy hình cầu nằm trong $B(0, 2^L)$.

(2) Hệ nguyên $A' x \le b'$ vô nghiệm. Theo @cor:cvxs-farkas-inequalities, tập đa diện $U = \{ u \ge 0 : A'^{\mathsf T} u = 0, \ b'^{\mathsf T} u = -1 \}$ khác rỗng. Nó nằm trong góc tọa độ không âm, nên nó không chứa đường thẳng nào, và nó có một đỉnh $u$ theo @prop:cvxs-pointed. Đây là một hệ dạng chuẩn với ma trận $M = \bigl[\begin{smallmatrix} A'^{\mathsf T} \\ b'^{\mathsf T} \end{smallmatrix}\bigr]$, và việc bỏ các phương trình phụ thuộc tuyến tính không làm mất tính tổng quát. Vậy theo @prop:lpsx-bfs-extreme, các cột của $M$ tại các thành phần dương của $u$ là độc lập. Có nhiều nhất $n + 1$ cột như vậy. Theo quy tắc Cramer, mỗi $u_i$ dương là một thương có mẫu số là một số nguyên khác không. Tử số của nó có một cột gồm một phần tử $-1$ và các số không, nên nó bằng $\pm 1$ nhân với định thức của một ma trận con vuông của $[A' \ b']^{\mathsf T}$, hoặc bằng $\pm 1$. Vậy $0 \le u_i \le 2^{L_0}$. Bây giờ cho $A x \le b + \varepsilon \mathbf{1}$. Khi đó $A' x \le b' + \varepsilon q$, trong đó $q_i < 2^{L_0}$ theo @eq:lpcx-row-bound. Nhân với $u \ge 0$:
$$ 0 = u^{\mathsf T} A' x \le -1 + \varepsilon \sum_i u_i q_i \le -1 + 2^{-2L} (n + 1) 2^{2 L_0} < 0 , $$
vì $2L - 2L_0 = 4m(n + 1) > \log_2(n + 1)$. Đây là một mâu thuẫn.
:::

Số $\varepsilon$ phải phụ thuộc vào dữ liệu. Hệ $x \le 0$ và $-x \le -2^{-k}$ vô nghiệm. Với $\varepsilon \ge 2^{-k-1}$, hệ nới lỏng có nghiệm $x = 2^{-k-1}$. Ở đây $\operatorname{size}(2^{-k}) = k + 3$, nên $L \ge k$, và $\varepsilon = 2^{-2L}$ nhỏ hơn $2^{-k-1}$.

::: check chk:lpcx-bits
1. Tính $\operatorname{size}(-3/4)$ và $\operatorname{size}(8)$.
2. Với một hàng duy nhất $2 x_1 + 3 x_2 \le 5$, hãy tìm $L$, $L_0$ và $\sigma_1$.
3. Trong phần (2) của chứng minh của @lem:lpcx-relaxation, vì sao ta có thể lấy $b'^{\mathsf T} u = -1$ chứ không chỉ $b'^{\mathsf T} u < 0$?
:::
