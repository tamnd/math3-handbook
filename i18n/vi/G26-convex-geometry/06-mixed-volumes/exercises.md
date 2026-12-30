---
title: "Bài tập"
source: content/G26-convex-geometry/06-mixed-volumes/exercises.md
source_hash: "0412e7fa"
translator: agent
reviewed_by: ""
---

::: exercise exr:mixv-perimeter {level=1}
Cho $K$ là một vật thể lồi trong mặt phẳng. Hãy chứng minh rằng $V(K, B)$ bằng một nửa chu vi của $K$, và kiểm tra điều này với hình vuông đơn vị bằng @ex:mixv-cube.
:::

::: exercise exr:mixv-segments {level=1}
Cho $a_1, \dots, a_n \in \mathbb{R}^n$. Hãy chứng minh rằng $n! \, V([0, a_1], \dots, [0, a_n]) = |\det(a_1, \dots, a_n)|$.
:::

::: exercise exr:mixv-box-steiner {level=1}
Hãy tìm đa thức Steiner và các thể tích nội tại của hộp $[0, a] \times [0, b] \times [0, c]$.
:::

::: exercise exr:mixv-diagonal {level=1}
Chỉ dùng @eq:mixv-alternating, hãy chứng minh rằng $V(K, \dots, K) = \operatorname{vol}(K)$.
:::

::: exercise exr:mixv-disc-space {level=1}
Hãy tìm $V_0, \dots, V_3$ trong $\mathbb{R}^3$ của một đoạn thẳng có độ dài $\ell$ và của một hình tròn bán kính $r$, bằng @prop:mixv-intrinsic và @exr:mixv-perimeter.
:::

::: exercise exr:mixv-edge-formula {level=2 compute=true}
Với các đa giác $P$ và $Q$, @eq:mixv-facet-formula có dạng $2V(P, Q) = \sum_u h_Q(u) \, \ell_u$, trong đó $\ell_u$ là độ dài của cạnh của $P$ có pháp tuyến ngoài $u$. Hãy tính $2V(P, Q)$ theo cách này cho hình vuông $P = [0, 1]^2$ và tam giác $Q = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. Sau đó kiểm tra kết quả bằng hàm `MixedArea` của gói Go, hàm này trả về $V(P, Q)$, và kiểm tra cả khi đổi chỗ $Q$ và $P$.
:::

::: exercise exr:mixv-reflection {level=2}
Cho $T$ là một tam giác. Hãy chứng minh rằng $T - T$ là một hình lục giác có diện tích $6 \operatorname{vol}(T)$, và $V(T, -T) = 2 \operatorname{vol}(T)$.
:::

::: exercise exr:mixv-three {level=2}
Trong $\mathbb{R}^3$, hãy tính $V([0, e_1], [0, e_2], B)$ bằng @eq:mixv-alternating và công thức Steiner.
:::

::: exercise exr:mixv-lean-polar {level=2 lean=true}
Cho $A$ là một ma trận thực đối xứng cỡ $n \times n$ và $q(x) = \langle x, Ax \rangle$. Trong Lean, hãy chứng minh $q(sx + ty) = s^2 q(x) + 2st \langle x, Ay \rangle + t^2 q(y)$, và suy ra $\langle x, Ay \rangle = \frac12 (q(x + y) - q(x) - q(y))$. Đây là @thm:mixv-polynomial và @eq:mixv-alternating cho một đa thức bậc $2$.
:::

::: exercise exr:mixv-parallel-surface {level=2}
Hãy chứng minh rằng $S(K + tB) = \frac{d}{dt} \operatorname{vol}(K + tB) = n \sum_{j=0}^{n-1} \binom{n-1}{j} W_{j+1}(K) \, t^j$ với $t \ge 0$.
:::

::: exercise exr:mixv-permutahedron {level=2}
Đa diện hoán vị $\Pi_4 \subseteq \mathbb{R}^4$ là zonotope $\sum_{i < j} [0, e_i - e_j]$, tịnh tiến bởi $(1, 2, 3, 4)$. Gọi $p$ là phép bỏ tọa độ cuối. Hãy chứng minh rằng $\operatorname{vol}_3(p(\Pi_4)) = 16$, số các cây trên $4$ điểm, và $|\Pi_4|_3 = 32$.
:::

::: exercise exr:mixv-tetra-shadow {level=2}
Hãy tìm diện tích trung bình của các bóng của một tứ diện đều có cạnh $a$.
:::

::: exercise exr:mixv-radius {level=2}
Cho $L$ nằm trong một hình cầu bán kính $R$. Hãy chứng minh rằng $nV(K, \dots, K, L) \le R \, S(K)$.
:::

::: exercise exr:mixv-box-measures {level=3}
Cho $Q_a$ và $Q_b$ là các hộp trong $\mathbb{R}^3$ như trong @prop:mixv-boxes. Hãy tìm $S(Q_a, Q_b, \cdot)$, và dùng nó để kiểm tra @prop:mixv-boxes.
:::

::: exercise exr:mixv-product {level=3}
Hãy chứng minh rằng $\int_{\mathbb{R}^n} e^{-\pi d(x, K)^2} \, dx = \sum_{j=0}^n V_j(K)$, trong đó $d(x, K)$ là khoảng cách từ $x$ đến $K$. Suy ra $V_k(K \times L) = \sum_{i + j = k} V_i(K) V_j(L)$.
:::

::: exercise exr:mixv-two-equations {level=3}
Hãy tìm mọi không điểm chung của $x^2 y - 4$ và $x y^2 + xy - 4$ trong $\mathbb{C}^2$. So sánh số không điểm với cận của @thm:mixv-bernstein và với $9$, tích của các bậc.
:::

::: exercise exr:mixv-curvatures {level=3}
Cho $K \subseteq \mathbb{R}^3$, với $h_K$ thuộc lớp $C^2$ trên $\mathbb{R}^3 \setminus \{0\}$, và cho $r_1(u), r_2(u)$ là các giá trị riêng của $H_K(u)$, tức là các bán kính cong chính. Hãy chứng minh rằng $\operatorname{vol}(K + tB) = \operatorname{vol}(K) + t \int r_1 r_2 \, d\sigma + \frac{t^2}{2} \int (r_1 + r_2) \, d\sigma + \frac{4\pi}{3} t^3$.
:::

::: exercise exr:mixv-binomials {level=4 source=mondal2021}
Cho $A$ là một ma trận nguyên cỡ $n \times n$ có các hàng $a_i$ và $\det A \ne 0$, và cho $c \in (\mathbb{C} \setminus \{0\})^n$. Hãy chứng minh rằng hệ $x^{a_i} = c_i$, $i = 1, \dots, n$, có đúng $|\det A|$ nghiệm trong $(\mathbb{C} \setminus \{0\})^n$, như @thm:mixv-bernstein và @exr:mixv-segments dự đoán.
:::

## Cùng trao đổi

1. Vì sao một thể tích hỗn hợp cần đủ $n$ vật thể, còn một thể tích chỉ cần một vật thể?
2. Hình cầu cho đa thức Steiner. Vật thể $L$ nào khác sẽ cho một đa thức $\operatorname{vol}(K + tL)$ có ích?
3. Cauchy và Kubota lấy trung bình các bóng. Một bóng trung bình không thấy được điều gì?
