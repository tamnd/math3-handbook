---
title: "Bài tập"
source: content/G26-convex-geometry/02-convex-bodies/exercises.md
source_hash: "418de9e1"
translator: agent
reviewed_by: ""
---

::: exercise exr:cbod-four-bodies {level=1}
Tìm các hàm tựa của tam giác $\operatorname{conv}\{0, e_1, e_2\}$, hình tròn $B(c, r)$, hình chữ nhật $[0, a] \times [0, b]$ và đoạn thẳng $[p, q]$ trong $\mathbb{R}^2$, với $a, b, r \ge 0$.
:::

::: exercise exr:cbod-dilates {level=1}
Chứng minh rằng $\lambda K + \mu K = (\lambda + \mu) K$ với một tập lồi $K$ và $\lambda, \mu \ge 0$. Chứng minh rằng $A + A \ne 2A$ với $A = \{0, 1\} \subseteq \mathbb{R}$.
:::

::: exercise exr:cbod-faces-direct {level=1}
Chứng minh $F(K + L, u) = F(K, u) + F(L, u)$ từ các định nghĩa, không dùng đạo hàm. Sau đó tìm các mặt của $[0, 1]^2 + \operatorname{conv}\{0, e_1, e_2\}$ theo các hướng $e_1$, $e_2$ và $(1, 1)$.
:::

::: exercise exr:cbod-square-disc-distance {level=1}
Dùng @eq:cbod-metric, chứng minh rằng khoảng cách giữa hình vuông $[-1, 1]^2$ và hình tròn $B$ là $\sqrt{2} - 1$.
:::

::: exercise exr:cbod-ellipse-width {level=1}
Chứng minh rằng hình elip $x_1^2/a^2 + x_2^2/b^2 \le 1$ có bề rộng $2(a^2 u_1^2 + b^2 u_2^2)^{1/2}$ theo hướng $u$. Tìm bề rộng nhỏ nhất và bề rộng lớn nhất của nó.
:::

::: exercise exr:cbod-ellipse-polygons {level=2 compute=true}
Cho $E$ là hình elip $x_1^2/4 + x_2^2 \le 1$, và cho $P_m$ là đa giác có các đỉnh $(2\cos(2\pi k/m), \sin(2\pi k/m))$, $k = 0, \dots, m - 1$. Tính $d_H(P_m, E)$ từ các hàm tựa với $m = 8, 16, 32, 64, 128$. Đoán giới hạn của $m^2 d_H(P_m, E)$, và giải thích giới hạn đó.
:::

::: exercise exr:cbod-hull-union {level=2}
Chứng minh rằng $h_{\operatorname{conv}(K \cup L)} = \max(h_K, h_L)$. Hàm $\min(h_K, h_L)$ có phải là một hàm tựa không?
:::

::: exercise exr:cbod-abc {level=2}
Với những số thực $a, b, c$ nào thì $h(x) = a|x_1| + b|x_2| + c(x_1^2 + x_2^2)^{1/2}$ là một hàm tựa? Mô tả vật thể đó.
:::

::: exercise exr:cbod-lean-sum {level=2 lean=true}
Trong Lean, lấy không gian `EuclideanSpace` trên tập số thực với kiểu chỉ số `Fin n`. Phát biểu và chứng minh: nếu $a$ là giá trị lớn nhất của $\langle x, u \rangle$ trên một tập $A$ và $b$ là giá trị lớn nhất trên $C$, thì $a + b$ là giá trị lớn nhất trên $A + C$. Dùng `open Pointwise`, `IsGreatest`, `Set.add_mem_add` và `inner_add_left`.
:::

::: exercise exr:cbod-area-h {level=2}
Cho $K \subseteq \mathbb{R}^2$ có hàm tựa $h(\theta)$ thuộc lớp $C^2$ với $h + h'' > 0$. Chứng minh rằng $x(\theta) = h(\theta) u(\theta) + h'(\theta) u^\perp(\theta)$ là điểm của $F(K, u(\theta))$, và rằng $\operatorname{vol}(K) = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta$. Kiểm tra công thức này với một hình elip.
:::

::: exercise exr:cbod-bounded-above {level=2}
Chứng minh rằng một hàm lồi trên $\mathbb{R}^n$ bị chặn trên thì là hàm hằng.
:::

::: exercise exr:cbod-c1 {level=2}
Cho $f$ lồi trên một tập lồi mở $U$, và cho $f$ có đạo hàm tại mỗi điểm của một tập mở $V \subseteq U$. Chứng minh rằng $\nabla f$ liên tục trên $V$.
:::

::: exercise exr:cbod-square-summand {level=3}
Cho $Q = [0, 1]^2$. Chứng minh rằng một vật thể lồi phẳng $M$ bằng $Q + K$ với một vật thể lồi $K$ nào đó khi và chỉ khi $F(M, \pm e_1)$ và $F(M, \pm e_2)$ là các đoạn thẳng có độ dài ít nhất $1$.
:::

::: exercise exr:cbod-farthest {level=3}
Cho $\{x\} = F(K, u)$ với $|u| = 1$, cho $D = \operatorname{diam} K$ và $c_t = x - tu$. Chứng minh rằng mỗi điểm $y_t$ của $K$ xa $c_t$ nhất thỏa $\langle y_t, u \rangle \ge h_K(u) - D^2/(2t)$, và rằng $y_t \to x$ khi $t \to \infty$. Suy ra rằng $K$ là bao lồi đóng của các điểm là điểm xa nhất tính từ một điểm nào đó của $\mathbb{R}^n$.
:::

::: exercise exr:cbod-reuleaux-polygons {level=3}
Cho $N = 2m + 1$ với $m \ge 1$, và cho $v_0, \dots, v_{N-1}$ là các đỉnh của một $N$-giác đều với $|v_0 - v_m| = 1$. Nối $v_k$ với $v_{k+1}$ bằng cung bán kính $1$ có tâm tại đỉnh đối diện. Chứng minh rằng các cung này bao quanh một vật thể có bề rộng không đổi $1$ với diện tích
$$ A_N = \frac{N}{2} R^2 \sin\frac{2\pi}{N} + \frac{N}{2} \Big( \frac{\pi}{N} - \sin\frac{\pi}{N} \Big) , \qquad R = \frac{1}{2\sin(m\pi/N)} . $$
Tính $A_3, A_5, A_7, A_9$ và giới hạn khi $N \to \infty$.
:::

::: exercise exr:cbod-shapley-folkman {level=3}
Cho $A_1, \dots, A_m \subseteq \mathbb{R}^n$ là các tập compact. Chứng minh rằng mỗi điểm của $\operatorname{conv} A_1 + \dots + \operatorname{conv} A_m$ là một tổng $x_1 + \dots + x_m$ với $x_i \in \operatorname{conv} A_i$, và $x_i \in A_i$ với mọi chỉ số trừ nhiều nhất $n$ chỉ số. Dùng $A_i = \{0, e_i\}$, chứng minh rằng không thể thay $n$ bằng $n - 1$.
:::

::: exercise exr:cbod-perimeter-width {level=3}
Chứng minh rằng một vật thể lồi phẳng $K$ có nhiều hơn một điểm thỏa $\operatorname{per}(K) \ge \pi \min_u w_K(u)$, và dấu bằng chỉ xảy ra với các vật thể có bề rộng không đổi. Suy ra rằng một hình elip có cùng chu vi và cùng bề rộng nhỏ nhất với một hình tròn là một ảnh tịnh tiến của hình tròn này.
:::

::: exercise exr:cbod-blaschke-lebesgue {level=4 source=harrell2002}
Chứng minh rằng mỗi vật thể phẳng có bề rộng không đổi $1$ có diện tích ít nhất $(\pi - \sqrt{3})/2$, là diện tích của tam giác Reuleaux.
:::

## Cùng trao đổi

1. Một hàm tựa xác định một vật thể lồi. Với một tập compact $A$ không lồi, $h_A$ xác định được điều gì?
2. Tam giác Reuleaux và hình tròn đường kính $1$ có cùng các bề rộng và cùng chu vi. Hãy giải thích cho một người bạn điều gì phân biệt hai hình này.
3. Những chứng minh nào của chương này dùng tính bị chặn của vật thể? Điều gì không còn đúng với các tập lồi đóng không bị chặn?

Dự án: viết một chương trình lấy các mẫu của một hàm dưới tuyến tính trên đường tròn, dựng vật thể theo @eq:cbod-body-of-h và vẽ vật thể đó. Thử chương trình trên tam giác Reuleaux và trên các hàm của @exr:cbod-abc.
