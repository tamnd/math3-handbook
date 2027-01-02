---
title: Phép chuyển và ma trận ngẫu nhiên kép
source: content/A17-matrix-analysis/03-majorization/03-majz-transfers.md
source_hash: "544380a9"
translator: agent
reviewed_by: ""
---

Một phép chuyển của @sec:majz-opening thay đổi hai phần tử và giữ nguyên tổng của chúng. Ở dạng ma trận, nó là một trung bình của ma trận đơn vị và một phép đổi chỗ.

::: definition def:majz-t-transform (Phép biến đổi T) {lean="none: Mathlib có các ma trận hoán vị và các tổ hợp lồi, nhưng không có tên cho ma trận này"}
Cho $1 \le j < k \le n$ và $0 \le t \le 1$, và gọi $P_{jk}$ là ma trận hoán vị đổi chỗ các phần tử $j$ và $k$ của một danh sách. Ma trận
$$ T = tI + (1 - t)P_{jk} $$
là một **phép biến đổi T**. Nó thay các phần tử $y_j$ và $y_k$ của $y$ bằng $ty_j + (1 - t)y_k$ và $(1 - t)y_j + ty_k$, và nó giữ nguyên các phần tử khác.
:::

Với $t = 1$, phép biến đổi T là $I$, và với $t = 0$, nó là phép đổi chỗ $P_{jk}$. Một ma trận vuông là ngẫu nhiên kép khi các phần tử của nó đều $\ge 0$ và mỗi hàng và mỗi cột của nó có tổng $1$. Mỗi ma trận hoán vị là ngẫu nhiên kép, và mỗi phép biến đổi T cũng vậy. Với $\mathbf{1} = (1, \dots, 1)$, các tổng này nói rằng $D\mathbf{1} = \mathbf{1}$ và $\mathbf{1}^{\mathsf T}D = \mathbf{1}^{\mathsf T}$. Vậy một tích $DE$ của các ma trận ngẫu nhiên kép là ngẫu nhiên kép.

## Bổ đề về các phép chuyển

::: lemma lem:majz-transfers (Các phép chuyển) {lean="none: Mathlib không có tính trội"}
Cho $x, y \in \mathbb{R}^n$ với $x \prec y$.

1. Giả sử $x$ và $y$ giảm. Khi đó có các phép biến đổi T $T_1, \dots, T_r$ với $r \le n - 1$ và $x = T_r \cdots T_1 y$. Mỗi danh sách $y^{(m)} = T_m \cdots T_1 y$ đều giảm, và $x \prec y^{(m)} \prec y^{(m - 1)}$, trong đó $y^{(0)} = y$. Bước $T_m$ tác động lên hai vị trí $j < k$ mà ở đó $y^{(m - 1)}$ khác $x$, và sau bước này, ít nhất một trong hai vị trí đó trùng với $x$ và không bước nào về sau thay đổi vị trí đó.
2. Trong trường hợp tổng quát, có các phép biến đổi T $T_1, \dots, T_r$ với $r \le 2n - 2$ và $x = T_r \cdots T_1 y$. Ở đây một số $T_m$ có thể là phép đổi chỗ, và mỗi danh sách $T_m \cdots T_1 y$ bị trội bởi $y$ và trội $x$.

Nếu $x = y$, cả hai dạng đều đúng với $r = 0$ và tích rỗng $I$. Với $n = 1$, ta có $x = y$ và $r = 0$.
:::

::: proof
Phần 1. Cho $x$ và $y$ giảm với $x \prec y$ và $x \ne y$. Gọi $j$ là chỉ số lớn nhất với $y_j > x_j$. Chỉ số này tồn tại: nếu $y_i \le x_i$ với mọi $i$, thì các tổng toàn bộ bằng nhau buộc $y = x$. Gọi $k$ là chỉ số nhỏ nhất $k > j$ với $y_k < x_k$. Để thấy $k$ tồn tại, hãy để ý rằng $y_i \le x_i$ với $i > j$ và các tổng toàn bộ bằng nhau, nên
$$ \sum_{i > j} (x_i - y_i) = \sum_{i \le j} (y_i - x_i) = S_j(y) - S_j(x) \ge 0 . $$
Nếu mọi số hạng ở vế trái đều bằng $0$, thì $S_j(y) = S_j(x)$ và $S_{j - 1}(y) = S_j(y) - y_j < S_j(x) - x_j = S_{j - 1}(x)$. Điều này sai với $j = 1$, khi cả hai vế đều bằng $0$, và nó trái với $x \prec y$ khi $j > 1$. Vậy có một $i > j$ với $y_i < x_i$, và $k$ tồn tại.

Với $j < i < k$, ta có $y_i = x_i$, theo cách chọn $j$ và $k$. Vậy
$$ y_j > x_j \ge x_k > y_k . $$
Đặt $\delta = \min(y_j - x_j, \; x_k - y_k) > 0$ và $t = 1 - \delta/(y_j - y_k)$. Khi đó $0 \le t < 1$, và phép biến đổi T $T_1 = tI + (1 - t)P_{jk}$ cho danh sách $y'$ với $y'_j = y_j - \delta$, $y'_k = y_k + \delta$ và $y'_i = y_i$ với các $i$ khác.

Danh sách $y'$ giảm: $y'_j \le y_j \le y_{j - 1}$ và $y'_k \ge y_k \ge y_{k + 1}$, và $y'_j \ge x_j \ge x_k \ge y'_k$. Nếu $j + 1 < k$, ta cũng có $y'_j \ge x_j \ge x_{j + 1} = y_{j + 1}$ và $y_{k - 1} = x_{k - 1} \ge x_k \ge y'_k$.

Ta kiểm tra $x \prec y' \prec y$. Với $i < j$ và với $i \ge k$, ta có $S_i(y') = S_i(y)$, và với $j \le i < k$, ta có $S_i(y') = S_i(y) - \delta$. Với các $i$ này, các vị trí $j + 1, \dots, i$ mang các phần tử bằng nhau trong $x$ và $y$, nên
$$ S_i(y') - S_i(x) = S_{j - 1}(y) - S_{j - 1}(x) + (y_j - \delta - x_j) \ge 0 . $$
Vậy $x \prec y'$, và $y' \prec y$ vì các tổng riêng của $y'$ nhiều nhất bằng các tổng riêng của $y$, với cùng tổng toàn bộ.

Theo cách chọn $\delta$, vị trí $j$ hoặc vị trí $k$ bây giờ trùng với $x$, và các vị trí đã trùng trước đó vẫn trùng. Lặp lại với $y'$ thay cho $y$. Mỗi bước về sau tác động tại hai vị trí mà ở đó danh sách hiện tại khác $x$, nên nó không bao giờ thay đổi một vị trí đã trùng. Quá trình dừng khi danh sách là $x$. Gọi $N_m$ là số vị trí mà ở đó $y^{(m)}$ khác $x$. Khi đó $N_0 \le n$ và $N_m \le N_{m - 1} - 1$. Một danh sách có cùng tổng toàn bộ với $x$ mà khác $x$ thì khác $x$ ở ít nhất hai vị trí, nên $N_{r - 1} \ge 2$. Do đó $2 \le N_{r - 1} \le n - (r - 1)$, và $r \le n - 1$.

Phần 2. Gọi $Q$ và $R$ là các ma trận hoán vị với $x = Qx^\downarrow$ và $y^\downarrow = Ry$. Theo phần 1, $x^\downarrow = T_s \cdots T_1 y^\downarrow$ với $s \le n - 1$, nên
$$ x = QT_s \cdots T_1 Ry = (QT_sQ^{-1}) \cdots (QT_1Q^{-1}) \, (QR) \, y . $$
Nếu $Q$ đưa vị trí $j$ tới $\pi(j)$, thì $QP_{jk}Q^{-1}$ là phép đổi chỗ các vị trí $\pi(j)$ và $\pi(k)$, nên mỗi $QT_iQ^{-1}$ là một phép biến đổi T. Ma trận hoán vị $QR$ là một tích của nhiều nhất $n - 1$ phép đổi chỗ. Mỗi phép đổi chỗ đặt phần tử đúng vào thêm một vị trí, và khi $n - 1$ vị trí đã đúng thì vị trí cuối cùng cũng đúng. Vậy $r \le 2n - 2$. Mỗi danh sách trên đường đi là một hoán vị của một danh sách $y^{(m)}$ của phần 1, hoặc một hoán vị của $y$, nên nó nằm giữa $x$ và $y$ theo @prop:majz-order.
:::

Cận $n - 1$ đạt được với $x = (1/n, \dots, 1/n)$ và $y = (1, 0, \dots, 0)$. Một phép biến đổi T làm cho nhiều nhất một phần tử nữa trở thành khác không: nó chỉ thay đổi hai phần tử, và nếu cả hai bằng không thì chúng vẫn bằng không. Danh sách $y$ có một phần tử khác không và $x$ có $n$ phần tử khác không, nên cần ít nhất $n - 1$ bước. Ta không khẳng định rằng $2n - 2$ trong phần 2 là số nhỏ nhất.

## Tính trội và ma trận ngẫu nhiên kép

::: theorem thm:majz-doubly-stochastic (Ma trận ngẫu nhiên kép) {lean="none: Mathlib có các ma trận ngẫu nhiên kép, nhưng không có tính trội"}
Cho $x, y \in \mathbb{R}^n$. Khi đó $x \prec y$ khi và chỉ khi $x = Dy$ với một ma trận ngẫu nhiên kép $D$ cỡ $n \times n$ nào đó. Nếu $x \prec y$, thì có thể chọn $D$ là một tích của nhiều nhất $2n - 2$ phép biến đổi T, và của nhiều nhất $n - 1$ phép biến đổi T khi $x$ và $y$ giảm.
:::

::: proof
Nếu $x \prec y$, thì @lem:majz-transfers cho $x = T_r \cdots T_1 y$, và tích của các phép biến đổi T là ngẫu nhiên kép.

Ngược lại, cho $x = Dy$ với $D = (d_{ij})$ ngẫu nhiên kép. Gọi $R$ là một ma trận hoán vị với $b = Ry$ giảm. Khi đó $x = (DR^{-1})b$, và $DR^{-1}$ là ngẫu nhiên kép, nên ta có thể giả sử rằng $y = b$ giảm. Tổng toàn bộ là $\mathbf{1}^{\mathsf T}x = \mathbf{1}^{\mathsf T}Db = \mathbf{1}^{\mathsf T}b$. Cố định $1 \le k \le n - 1$ và một tập $I$ có $k$ phần tử, và đặt $w_j = \sum_{i \in I} d_{ij}$. Khi đó $0 \le w_j \le 1$, vì cột $j$ có các phần tử $\ge 0$ và có tổng $1$, và $\sum_j w_j = k$, vì mỗi hàng có tổng $1$. Bây giờ
$$ \begin{aligned} \sum_{i \in I} x_i - \sum_{j \le k} b_j &= \sum_j w_jb_j - \sum_{j \le k} b_j \\ &= \sum_{j \le k} (b_j - b_k)(w_j - 1) + \sum_{j > k} (b_j - b_k)w_j + b_k \Big( \sum_j w_j - k \Big) . \end{aligned} $$ {#eq:majz-weights}
Với $j \le k$, các thừa số thỏa mãn $b_j - b_k \ge 0$ và $w_j - 1 \le 0$. Với $j > k$, các thừa số thỏa mãn $b_j - b_k \le 0$ và $w_j \ge 0$. Số hạng cuối bằng $0$. Vậy $\sum_{i \in I} x_i \le S_k(b) = S_k(y)$, và @eq:majz-max-form cho $S_k(x) \le S_k(y)$.
:::

::: example ex:majz-opening-steps (Lại là ví dụ mở đầu)
Với $y = (7, 3, 2, 0)$ và $x = (4, 4, 2, 2)$, chứng minh của phần 1 trước hết lấy $j = 1$, vị trí duy nhất với $y_j > x_j$, và $k = 2$. Khi đó $\delta = \min(3, 1) = 1$ và $t = 1 - 1/4 = 3/4$, và danh sách mới là $(6, 4, 2, 0)$. Tiếp theo, lại có $j = 1$, và $k = 4$, vì vị trí 3 trùng với $x$. Khi đó $\delta = \min(2, 2) = 2$ và $t = 1 - 2/6 = 2/3$. Đây là hai phép chuyển của @sec:majz-opening, và $r = 2 \le 3$.
:::

::: check chk:majz-transfers
1. Viết phép biến đổi T với $j = 1$, $k = 3$ và $t = 1/2$ thành một ma trận $3 \times 3$, và áp dụng nó cho $(5, 3, 1)$.
2. Chạy chứng minh của phần 1 với $x = (2, 2, 0)$ và $y = (4, 0, 0)$. Chứng minh cần bao nhiêu bước?
3. Chỉ ra rằng một tích của hai phép biến đổi T không nhất thiết là một phép biến đổi T. Hãy thử các phép biến đổi T với $t = 1/2$ trên các vị trí $(1, 2)$ và $(2, 3)$.
:::
