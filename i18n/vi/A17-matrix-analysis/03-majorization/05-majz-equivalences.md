---
title: Định lý Hardy, Littlewood và Pólya
source: content/A17-matrix-analysis/03-majorization/05-majz-equivalences.md
source_hash: "9f4469a0"
translator: agent
reviewed_by: ""
---

Quan hệ $x \prec y$ có các mô tả bằng các tổng riêng, bằng các phép biến đổi T, bằng các ma trận ngẫu nhiên kép và bằng các trung bình của các danh sách $Py$. Một mô tả khác dùng các [[convex-function|hàm lồi]]. Bao lồi của một tập hữu hạn các điểm là tập mọi tổ hợp lồi của các điểm này.

::: theorem thm:majz-hlp (Hardy, Littlewood và Pólya) {lean="none: Mathlib không có tính trội"}
Với $x, y \in \mathbb{R}^n$, các điều sau tương đương.

1. $x \prec y$.
2. $x = T_r \cdots T_1 y$ với các phép biến đổi T $T_1, \dots, T_r$ nào đó.
3. $x = Dy$ với một ma trận ngẫu nhiên kép $D$ nào đó.
4. $x$ nằm trong bao lồi của các danh sách $Py$, trong đó $P$ chạy qua $n!$ ma trận hoán vị.
5. $\sum_{i = 1}^n \varphi(x_i) \le \sum_{i = 1}^n \varphi(y_i)$ với mọi hàm lồi $\varphi : \mathbb{R} \to \mathbb{R}$.
6. $\sum_{i = 1}^n |x_i - c| \le \sum_{i = 1}^n |y_i - c|$ với mọi $c \in \mathbb{R}$.
:::

::: proof
1 kéo theo 2 theo @lem:majz-transfers. Một tích của các phép biến đổi T là ngẫu nhiên kép, nên 2 kéo theo 3. Nếu $D = \sum_k \theta_kP_k$ như trong @thm:majz-birkhoff, thì $x = \sum_k \theta_k P_ky$, nên 3 kéo theo 4.

4 kéo theo 5. Cho $x = \sum_k \theta_k z^{(k)}$ với $z^{(k)} = P_ky$, $\theta_k \ge 0$ và $\sum_k \theta_k = 1$. Theo @prop:jensen-finite, $\varphi(x_i) \le \sum_k \theta_k \varphi(z^{(k)}_i)$ với mỗi $i$. Mỗi $z^{(k)}$ có các phần tử của $y$ theo một thứ tự nào đó, nên $\sum_i \varphi(z^{(k)}_i) = \sum_i \varphi(y_i)$. Cộng theo $i$:
$$ \sum_i \varphi(x_i) \le \sum_k \theta_k \sum_i \varphi(z^{(k)}_i) = \sum_k \theta_k \sum_i \varphi(y_i) = \sum_i \varphi(y_i) . $$

5 kéo theo 6, vì $t \mapsto |t - c|$ là hàm lồi. Thật vậy, với $0 \le s \le 1$, bất đẳng thức tam giác cho $|(1 - s)a + sb - c| \le (1 - s)|a - c| + s|b - c|$.

6 kéo theo 1. Trước hết là các tổng toàn bộ. Lấy $c$ nhỏ hơn mọi phần tử của $x$ và của $y$. Khi đó $|x_i - c| = x_i - c$, và 6 trở thành $S_n(x) - nc \le S_n(y) - nc$. Lấy $c$ lớn hơn mọi phần tử. Khi đó 6 trở thành $nc - S_n(x) \le nc - S_n(y)$. Vậy $S_n(x) = S_n(y)$, và ta gọi tổng toàn bộ này là $\tau$. Bây giờ cố định $1 \le k \le n - 1$, và đặt $b = y^\downarrow$, $a = x^\downarrow$ và $c = b_k$. Khi đó $b_i - c \ge 0$ với $i \le k$ và $b_i - c \le 0$ với $i > k$, nên
$$ \sum_i |y_i - c| = \sum_{i \le k} (b_i - c) + \sum_{i > k} (c - b_i) = 2S_k(y) - \tau + (n - 2k)c . $$
Với $x$, ta dùng $|u| \ge u$ cho $k$ phần tử đầu tiên của $a$ và $|u| \ge -u$ cho các phần tử còn lại:
$$ \sum_i |x_i - c| \ge \sum_{i \le k} (a_i - c) + \sum_{i > k} (c - a_i) = 2S_k(x) - \tau + (n - 2k)c . $$
Cùng với 6, điều này cho $2S_k(x) \le 2S_k(y)$.
:::

Phần 5 nói về các hàm trên cả đường thẳng thực. Hàm $t \log t$ lồi trên $[0, \infty)$, nhưng không có hàm lồi nào trên $\mathbb{R}$ trùng với nó ở đó, vì độ dốc của nó tiến tới $-\infty$ tại $0$. Vậy ta cũng cần dạng cho một khoảng.

::: corollary cor:majz-convex-interval (Hàm lồi trên một khoảng) {lean="none: Mathlib không có tính trội"}
Cho $I$ là một khoảng, cho $x, y \in I^n$ với $x \prec y$, và cho $\varphi : I \to \mathbb{R}$ là một hàm lồi. Khi đó $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$.
:::

::: proof
Theo định lý, $x = \sum_k \theta_k P_k y$. Các phần tử của mỗi $P_ky$ là các phần tử của $y$, nên chúng nằm trong $I$, và ta có thể áp dụng @prop:jensen-finite trên $I$. Phần còn lại là chứng minh của “4 kéo theo 5”.
:::

@exr:majz-karamata đưa ra một chứng minh thứ hai, đi từ phần 5 tới hệ quả mà không dùng định lý Birkhoff.

## Lục giác

Cho $y = (3, 1, 0)$. Sáu hoán vị của nó nằm trong mặt phẳng $x_1 + x_2 + x_3 = 4$, và bao lồi của chúng là một lục giác, như trong @fig:majz-hexagon. Theo phần 4, lục giác này là tập mọi $x \prec y$. Sáu cạnh của nó đến từ $x_i \le 3$ và từ $x_i + x_j \le 4$, tức là $x_l \ge 0$ với chỉ số thứ ba $l$. Ví dụ, $(2, 1, 1)$ là trung bình của bốn hoán vị $(3, 1, 0)$, $(3, 0, 1)$, $(1, 3, 0)$ và $(1, 0, 3)$, nên nó nằm trong lục giác. Điểm $(3, 3/2, -1/2)$ thì không, vì $S_2 = 9/2 > 4$. Bao lồi của các hoán vị của một danh sách được gọi là một đa diện hoán vị. @exr:majz-hull yêu cầu mô tả nó bằng các bất đẳng thức với mỗi $n$.

::: figure fig:majz-hexagon {fig=a17-majz-hexagon width=0.95}
Sáu hoán vị của $y = (3, 1, 0)$ trong mặt phẳng $x_1 + x_2 + x_3 = 4$, nhìn từ hướng $(1, 1, 1)$. Bao lồi của chúng là một lục giác, tập các danh sách bị trội bởi $y$. Tâm là danh sách đều $(4/3, 4/3, 4/3)$. Điểm $(2, 1, 1)$ nằm bên trong, và điểm $(3, 3/2, -1/2)$ nằm bên ngoài.
:::

::: check chk:majz-hlp
1. Kiểm tra phần 6 với $x = (2, 1, 1)$ và $y = (3, 1, 0)$ tại $c = 1$. Sau đó tìm một số $c$ chỉ ra rằng $(3, 3/2, -1/2) \not\prec (3, 1, 0)$.
2. Hai hàm lồi $\varphi$ nào trong phần 5 cho sự bằng nhau của các tổng toàn bộ?
3. Cho $x \prec y$ trong $(0, \infty)^n$. Chỉ ra rằng $\prod_i x_i \ge \prod_i y_i$, với $\varphi(t) = -\log t$ trên $I = (0, \infty)$.
:::
