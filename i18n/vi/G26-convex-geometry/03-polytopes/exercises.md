---
title: "Bài tập"
source: content/G26-convex-geometry/03-polytopes/exercises.md
source_hash: "ccff731d"
translator: agent
reviewed_by: ""
---

::: exercise exr:pltp-five-points {level=1}
Hãy tìm các đỉnh và các bất đẳng thức của các mặt tối đa của $\operatorname{conv}\{(0, 0), (2, 0), (3, 2), (1, 3), (1, 1)\}$.
:::

::: exercise exr:pltp-four-rows {level=1}
Hãy tìm các đỉnh của $\{ x \in \mathbb{R}^2 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + 2x_2 \le 4, \ 3x_1 + x_2 \le 6 \}$.
:::

::: exercise exr:pltp-hexagon-polar {level=1}
Hãy tìm tập cực của hình lục giác đều có các đỉnh $(\cos(k\pi/3), \sin(k\pi/3))$, $k = 0, \dots, 5$.
:::

::: exercise exr:pltp-cross-facets {level=1}
Hãy tìm các mặt tối đa của đa diện chữ thập $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ và các bất đẳng thức của chúng.
:::

::: exercise exr:pltp-segments {level=1}
Hãy mô tả tổng của hai đoạn thẳng trong $\mathbb{R}^2$, và tổng của ba đoạn thẳng có các phương đôi một độc lập.
:::

::: exercise exr:pltp-compute-elimination {level=2 compute=true}
Hãy khử $z$ khỏi hệ $z \ge 0$, $x + z \le 2$, $y + z \le 2$, $x + y - z \le 1$, $x \ge 0$, $y \ge 0$. Tìm các đỉnh của hình chiếu, và các hàng có thể bỏ đi. Kiểm tra bằng một chương trình.
:::

::: exercise exr:pltp-farkas-rows {level=2}
Chứng minh rằng hệ $\langle a_i, x \rangle \le b_i$, $i = 1, \dots, m$, vô nghiệm khi và chỉ khi có một $\lambda \ge 0$ sao cho $\sum_i \lambda_i a_i = 0$ và $\sum_i \lambda_i b_i < 0$.
:::

::: exercise exr:pltp-products {level=2}
Cho $P \subseteq \mathbb{R}^p$ và $Q \subseteq \mathbb{R}^q$ là các đa diện lồi nhận $0$ làm điểm trong. Đặt $P \oplus Q = \operatorname{conv}(P \times \{0\} \cup \{0\} \times Q)$. Chứng minh rằng $(P \times Q)^\circ = P^\circ \oplus Q^\circ$ và $(P \oplus Q)^\circ = P^\circ \times Q^\circ$.
:::

::: exercise exr:pltp-lean-interval {level=2 lean=true}
Hãy phát biểu và chứng minh trong Lean rằng bao lồi của một tập hữu hạn khác rỗng $s \subseteq \mathbb{R}$ là $[\min s, \max s]$.
:::

::: exercise exr:pltp-simple-and-simplicial {level=2}
Cho $P$ là một đa diện lồi có số chiều $d \ge 3$, vừa là đa diện đơn vừa là đa diện đơn hình. Chứng minh rằng $P$ là một đơn hình.
:::

::: exercise exr:pltp-birkhoff-edges {level=2}
Chứng minh rằng $[P_\sigma, P_\tau]$ là một cạnh của $B_n$ khi và chỉ khi $\sigma^{-1}\tau$ là một chu trình. Tìm $f_1(B_3)$.
:::

::: exercise exr:pltp-permutahedron-rows {level=2}
Chứng minh rằng $\Pi_n = \{ x : \sum_i x_i = n(n+1)/2, \ \sum_{i \in S} x_i \ge |S|(|S|+1)/2 \text{ với } \varnothing \ne S \subsetneq \{1, \dots, n\} \}$.
:::

::: exercise exr:pltp-line-free {level=2}
Chứng minh rằng một H-tập đa diện khác rỗng trong $\mathbb{R}^n$ không chứa đường thẳng nào thì có một điểm sao cho tập tích cực của nó chứa $n$ hàng độc lập.
:::

::: exercise exr:pltp-simplex-section {level=3}
Chứng minh rằng mỗi đa diện lồi có điểm trong là ảnh, qua một ánh xạ afin đơn ánh, của thiết diện của một đơn hình với một không gian con afin.
:::

::: exercise exr:pltp-simplex-projection {level=3}
Chứng minh rằng mỗi đa diện lồi khác rỗng là ảnh tuyến tính của một đơn hình, và mỗi đa diện lồi khác rỗng $P = -P$ là ảnh tuyến tính của một đa diện chữ thập.
:::

::: exercise exr:pltp-zonotope-three {level=3}
Cho $P \subseteq \mathbb{R}^3$ là một đa diện lồi có số chiều $3$ sao cho mọi mặt tối đa của nó đều đối xứng tâm. Chứng minh rằng $P$ là một zonotope.
:::

::: exercise exr:pltp-rational {level=3}
Chứng minh rằng một đa diện lồi có các đỉnh hữu tỉ khi và chỉ khi nó có dạng $\{ \langle a_i, x \rangle \le b_i \}$ với các $a_i$, $b_i$ hữu tỉ.
:::

::: exercise exr:pltp-mcmullen {level=4 source=henkrichtergebertziegler2017}
Chương sổ tay của Henk, Richter-Gebert và Ziegler phát biểu rằng một đa diện lồi khác rỗng là zonotope khi và chỉ khi các mặt 2 chiều của nó đều đối xứng tâm [@henkrichtergebertziegler2017, p. 393]. Hãy chứng minh điều đó. Sau đó đặt $C = \operatorname{conv}\{ \pm e_i \pm e_j : i < j \} \subseteq \mathbb{R}^4$, gọi là khối 24 ô (24-cell). Chương trình của chúng tôi tìm được rằng cả $24$ mặt tối đa của $C$ đều là khối bát diện. Hãy kiểm tra điều này cho $F(C, e_1)$ và $F(C, \mathbb{1})$, và chứng minh rằng $C$ không phải là zonotope.
:::

## Cùng trao đổi

1. Để tính một hình chiếu, một thiết diện hay một tổng, bạn sẽ lưu một đa diện lồi dưới dạng nào, các điểm hay các hàng?
2. Hãy giải thích cho một người bạn vì sao quạt pháp tuyến của $P + Q$ không phụ thuộc vào kích thước của $P$ và $Q$.
3. Chương này dùng tính bị chặn của đa diện lồi ở những chỗ nào?

Dự án: mở rộng chương trình của @sec:pltp-elimination để tính các f-vectơ của $B_4$ và của các đa diện hoán vị $\Pi_5$ và $\Pi_6$, rồi so sánh chúng với @prop:pltp-permutahedron.
