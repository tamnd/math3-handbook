---
title: Tập lồi
source: content/G2-classical-geometry/05-affine-geometry/06-afg-convexity.md
source_hash: "532990d0"
translator: agent
reviewed_by: ""
---

Trong mục này, $\mathcal{A}$ là một không gian afin trên $\mathbb{R}$ có số chiều $n$, chẳng hạn $\mathbb{R}^n$. Đoạn thẳng từ $P$ đến $Q$ là tập các điểm $(1 - t) P + t Q$ với $0 \le t \le 1$.

Một tập điểm $C$ là [lồi]{.idx sub="tập"} nếu nó chứa đoạn thẳng nối mỗi hai điểm của nó. Một tổ hợp afin $\sum_i \lambda_i P_i$ với mọi $\lambda_i \ge 0$ là một [tổ hợp lồi]{.idx}. Các hình tròn, các nửa mặt phẳng và các không gian con afin đều lồi, và một giao của các tập lồi là lồi.

::: proposition prop:afg-convex-combinations (Tập lồi và tổ hợp)
Một tập lồi chứa mọi tổ hợp lồi của các điểm của nó.
:::

::: proof
Quy nạp theo số điểm $k$. Cho $X = \sum_{i=1}^{k} \lambda_i P_i$ với $\lambda_i \ge 0$ và $\lambda_k < 1$, và cho $s = 1 - \lambda_k$. Khi đó $Y = \sum_{i < k} (\lambda_i / s) P_i$ là một tổ hợp lồi của $k - 1$ điểm, nên $Y \in C$, và $X = sY + (1 - s) P_k$ nằm trên đoạn thẳng từ $Y$ đến $P_k$. Nếu $\lambda_k = 1$, thì $X = P_k$.
:::

::: lean prop:afg-convex-combinations
:::

::: definition def:afg-convex-hull (Bao lồi)
**Bao lồi** $\operatorname{conv} X$ của một tập điểm $X$ là giao của mọi tập lồi chứa $X$.
:::

::: lean def:afg-convex-hull
:::

Theo @prop:afg-convex-combinations, $\operatorname{conv} X$ là tập các tổ hợp lồi của các điểm của $X$. Một ánh xạ afin $f$ giữ nguyên các tổ hợp lồi, nên $f(\operatorname{conv} X) = \operatorname{conv} f(X)$.

::: theorem thm:afg-caratheodory (Định lý Carathéodory)
Mỗi điểm của $\operatorname{conv} X$ là một tổ hợp lồi của nhiều nhất $n + 1$ điểm của $X$.
:::

::: lean thm:afg-caratheodory
:::

Chứng minh là @exr:afg-caratheodory. Constantin Carathéodory chứng minh định lý này năm 1907 [@caratheodory1907].

## Định lý Radon

::: theorem thm:afg-radon (Định lý Radon)
Mỗi danh sách $n + 2$ điểm của $\mathcal{A}$ có thể chia thành hai phần có các bao lồi gặp nhau.
:::

::: proof
$n + 1$ vectơ $X_i - X_1$, $i \ge 2$, trong một không gian có số chiều $n$ là phụ thuộc, nên $\sum_i c_i X_i = 0$ với các trọng số $c_i$ có tổng $0$, không phải tất cả bằng không. Cho $I$ là tập các chỉ số $i$ với $c_i > 0$ và $J$ là phần còn lại. Cả hai đều khác rỗng, và
$$ s = \sum_{i \in I} c_i = - \sum_{j \in J} c_j > 0 . $$
Chuyển các số hạng của $J$ sang vế kia và chia cho $s$:
$$ \sum_{i \in I} \frac{c_i}{s} X_i = \sum_{j \in J} \frac{-c_j}{s} X_j . $$
Cả hai vế đều là các tổ hợp lồi, nên điểm mà chúng biểu diễn nằm trong cả hai bao lồi.
:::

::: lean thm:afg-radon
:::

Cách chia trong định lý là một [phân hoạch Radon]{.idx}. @fig:afg-radon cho thấy ba loại phân hoạch của các điểm trong mặt phẳng.

::: figure fig:afg-radon {fig=g2-afg-radon}
Các phân hoạch Radon trong mặt phẳng. (a) Một điểm nằm trong tam giác của ba điểm kia. (b) Hai đường chéo của một tứ giác lồi cắt nhau. (c) Trong một ngũ giác lồi, một quan hệ phụ thuộc của cả năm điểm cho một đoạn thẳng cắt một tam giác.
:::

## Định lý Helly

Ba tập lồi trong mặt phẳng có thể gặp nhau từng đôi một mà không có điểm chung, như các dải của @fig:afg-helly (a) cho thấy.

::: theorem thm:afg-helly (Định lý Helly)
Cho $C_1, \dots, C_m$ là các tập lồi trong $\mathcal{A}$ với $m \ge n + 1$. Nếu mỗi $n + 1$ tập trong số chúng có một điểm chung, thì cả $m$ tập có một điểm chung.
:::

::: proof
Quy nạp theo $m$. Với $m = n + 1$, khẳng định chính là giả thiết. Cho $m \ge n + 2$, và giả sử khẳng định đúng với $m - 1$ tập. Với mỗi $k$, $m - 1$ tập khác $C_k$ có một điểm chung $X_k$. Có $m \ge n + 2$ điểm $X_1, \dots, X_m$, nên chúng phụ thuộc afin, và chứng minh của @thm:afg-radon chia các chỉ số thành hai phần $I$ và $J$ với một điểm $X$ nằm trong $\operatorname{conv} \{ X_i : i \in I \}$ và trong $\operatorname{conv} \{ X_j : j \in J \}$.

Ta chứng minh $X$ nằm trong mỗi $C_k$. Nếu $k \notin I$, thì mỗi $X_i$ với $i \in I$ nằm trong $C_k$, vì $X_i$ nằm trong mọi tập, có thể trừ $C_i$. Vì $C_k$ lồi, nó chứa $\operatorname{conv} \{ X_i : i \in I \}$, và do đó chứa $X$. Nếu $k \in I$, thì $k \notin J$, và cùng lập luận với $J$ cho $X \in C_k$.
:::

::: lean thm:afg-helly
:::

::: figure fig:afg-helly {fig=g2-afg-helly}
Định lý Helly trong mặt phẳng. (a) Ba dải gặp nhau từng đôi một, nhưng không điểm nào nằm trong cả ba. (b) Bốn hình tròn, mỗi ba hình gặp nhau, nên cả bốn gặp nhau.
:::

Eduard Helly công bố định lý năm 1923 [@helly1923], sau khi Johann Radon đã chứng minh nó năm 1921 bằng lập luận ở trên [@radon1921].

::: check chk:afg-convexity
1. Tập $\{ (x, y) : xy \ge 1, \ x > 0 \}$ có lồi không? Còn $\{ (x, y) : xy \ge 1 \}$?
2. Tìm một phân hoạch Radon của các điểm $(0, 0)$, $(2, 0)$, $(0, 2)$, $(2, 2)$.
3. Cho bốn tập lồi trong mặt phẳng, và mỗi ba tập trong số chúng có một điểm chung. Cả bốn có nhất thiết có một điểm chung không? Điều tương tự có đúng với bốn tập lồi trong không gian không?
:::
