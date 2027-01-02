---
title: Bài tập
source: content/A17-matrix-analysis/03-majorization/exercises.md
source_hash: "ed477a37"
translator: agent
reviewed_by: ""
---

::: exercise exr:majz-order-five {level=1}
Sắp các danh sách $a = (4, 4, 4)$, $b = (6, 4, 2)$, $c = (6, 6, 0)$, $d = (8, 2, 2)$ và $e = (7, 5, 0)$ theo tính trội. Những cặp nào không so sánh được?
:::

::: exercise exr:majz-transfer-three {level=1}
Chạy chứng minh của phần 1 của @lem:majz-transfers với $x = (3, 3, 3)$ và $y = (5, 3, 1)$. Viết mỗi phép biến đổi T thành một ma trận.
:::

::: exercise exr:majz-birkhoff-three {level=1}
Viết $D = \begin{pmatrix} 1/3 & 2/3 & 0 \\ 1/3 & 0 & 2/3 \\ 1/3 & 1/3 & 1/3 \end{pmatrix}$ thành một tổ hợp lồi của các ma trận hoán vị.
:::

::: exercise exr:majz-entropy-max {level=1}
Cố định $1/3 \le m \le 1$. Trong các vectơ xác suất $p$ có độ dài $3$ với phần tử lớn nhất bằng $m$, tìm các vectơ có entropy lớn nhất và các vectơ có entropy nhỏ nhất. Gợi ý: tìm một vectơ như vậy bị trội bởi mọi vectơ khác, và một vectơ trội mọi vectơ khác.
:::

::: exercise exr:majz-antisymmetric {level=2}
Cho $x \prec y$ và $y \prec x$. Chỉ ra rằng $x^\downarrow = y^\downarrow$, nên $x$ là một hoán vị của $y$.
:::

::: exercise exr:majz-variance {level=2}
Cho $\bar x = (x_1 + \dots + x_n)/n$. Chỉ ra rằng $f(x) = \sum_i (x_i - \bar x)^2$ là hàm lồi Schur trên $\mathbb{R}^n$.
:::

::: exercise exr:majz-sum-sorted {level=2}
Chỉ ra rằng $x + y \prec x^\downarrow + y^\downarrow$ với mọi $x, y \in \mathbb{R}^n$.
:::

::: exercise exr:majz-difference {level=2}
Chỉ ra rằng $x^\downarrow - y^\downarrow \prec x - y$ với mọi $x, y \in \mathbb{R}^n$. Gợi ý: đưa về trường hợp $x$ giảm. Nếu hai phần tử của $y$ ở sai thứ tự, hãy đổi chỗ chúng, và chỉ ra rằng danh sách mới $x - y$ nhận được từ danh sách cũ bằng một phép biến đổi T.
:::

::: exercise exr:majz-hull {level=2}
Cho $y \in \mathbb{R}^n$. Chỉ ra rằng bao lồi của các danh sách $Py$, với mọi ma trận hoán vị $P$, là tập mọi $x$ với $\sum_i x_i = \sum_i y_i$ và $\sum_{i \in I} x_i \le S_{|I|}(y)$ với mỗi tập $I \subseteq \{1, \dots, n\}$ khác rỗng.
:::

::: exercise exr:majz-esym {level=2}
Chỉ ra rằng $e_k$ là hàm lõm Schur trên $[0, \infty)^n$. Gợi ý: $\partial_i e_k - \partial_j e_k = (x_j - x_i) e_{k - 2}(x^{(ij)})$ với $k \ge 2$, trong đó $x^{(ij)}$ bỏ đi các phần tử $i$ và $j$. Sau đó cộng thêm $\varepsilon\mathbf{1}$.
:::

::: exercise exr:majz-caratheodory {level=3}
Bài tập này cải thiện cận cho số ma trận hoán vị trong @thm:majz-birkhoff thành $(n - 1)^2 + 1$.

1. Chỉ ra rằng các ma trận thực $n \times n$ mà mọi hàng và mọi cột đều có tổng $0$ tạo thành một không gian có số chiều $(n - 1)^2$.
2. Cho $D = \sum_{k = 1}^m \theta_kP_k$, một tổ hợp lồi với $m > (n - 1)^2 + 1$. Tìm các số $\lambda_k$, không đồng thời bằng $0$, với $\sum_k \lambda_kP_k = 0$ và $\sum_k \lambda_k = 0$, và dùng chúng để bỏ đi một $P_k$.

Bước này là định lý Carathéodory. Trong một không gian có số chiều $d$, mỗi điểm của bao lồi của một tập là một tổ hợp lồi của nhiều nhất $d + 1$ điểm của tập đó.
:::

::: exercise exr:majz-substochastic {level=3}
Cho $S$ là dưới ngẫu nhiên kép. Chỉ ra rằng có một ma trận ngẫu nhiên kép $D$ với $S \le D$ theo từng phần tử. Gợi ý: nếu một tổng hàng nhỏ hơn $1$, thì một tổng cột nào đó cũng nhỏ hơn $1$.
:::

::: exercise exr:majz-regular {level=3 source=konig1916}
Cho $M$ là một ma trận vuông có các phần tử trong $\{0, 1, 2, \dots\}$ mà mọi hàng và mọi cột đều có tổng $k > 0$. Chỉ ra rằng $M$ là một tổng của $k$ ma trận hoán vị.
:::

::: exercise exr:majz-karamata {level=3}
Chứng minh @cor:majz-convex-interval từ phần 5 của @thm:majz-hlp, mà không dùng định lý Birkhoff. Gợi ý: cho $\psi$ trùng với $\varphi$ tại các phần tử của $x$ và $y$, tuyến tính giữa các điểm đó, và kéo dài hai đoạn ở hai đầu thành các đường thẳng. Dùng @lem:mvt-three-chords. Sau đó chứng minh điều ngược lại cho các hàm lồi trên $I$.
:::

::: exercise exr:majz-degree {level=4}
Một đồ thị trên các đỉnh $1, \dots, n$ là một tập các cặp $\{i, j\}$ với $i \ne j$, gọi là các cạnh. Bậc $d_i$ là số cạnh chứa $i$. Cho $d$ giảm, và cho $d^*_j$ là số các chỉ số $i$ với $d_i \ge j$, với $j = 1, \dots, n$.

1. Chỉ ra rằng $\sum_{j \le k} d^*_j = \sum_i \min(d_i, k)$.
2. Đếm các cạnh nằm bên trong $\{1, \dots, k\}$ và các cạnh đi ra khỏi tập đó, và chỉ ra rằng $S_k(d) \le \sum_{i \le k} \min(d_i, k - 1) + \sum_{i > k} \min(d_i, k)$.
3. Suy ra rằng $d \prec d^*$.
:::

::: exercise exr:majz-lean-t-transform {level=2 lean=true}
Dùng tập `doublyStochastic ℝ (Fin n)` của Mathlib. Chứng minh trong Lean rằng mỗi ma trận hoán vị là ngẫu nhiên kép. Sau đó chứng minh rằng $tI + (1 - t)P$ là ngẫu nhiên kép với mỗi ma trận hoán vị $P$ và mỗi $t \in [0, 1]$.
:::

## Cùng trao đổi

- Với @fig:majz-transfer, hãy giải thích cho một người bạn vì sao một phép chuyển từ một người giàu hơn sang một người nghèo hơn phải nhiều nhất bằng hiệu của hai số tiền.
- Các danh sách $(6, 1, 1)$ và $(5, 3, 0)$ không so sánh được. Phương sai và entropy của các vectơ xác suất $p = x/8$ có xếp hạng chúng theo cùng một cách không?
- Dự án nhỏ: với `examples/A17/majorize`, lấy các ma trận ngẫu nhiên kép $4 \times 4$ được chọn ngẫu nhiên có các phần tử hữu tỉ, phân tích chúng bằng phương pháp của @thm:majz-birkhoff, và so sánh số ma trận hoán vị với cận $(n - 1)^2 + 1 = 10$.
