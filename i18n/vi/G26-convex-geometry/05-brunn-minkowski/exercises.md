---
title: "Bài tập"
source: content/G26-convex-geometry/05-brunn-minkowski/exercises.md
source_hash: "cc0dd648"
translator: agent
reviewed_by: ""
---

::: exercise exr:brmk-discs {level=1}
Hãy chứng minh rằng $B(x, r) + B(y, s) = B(x + y, r + s)$ trong $\mathbb{R}^n$, và suy ra rằng hai hình cầu cho dấu bằng trong @eq:brmk-bm. Sau đó cho $Q$ là một hình vuông cạnh $a$ trong mặt phẳng. Hãy tìm diện tích của $Q + rB$, rồi so sánh căn bậc hai của nó với $a + \sqrt{\pi} \, r$.
:::

::: exercise exr:brmk-multiplicative {level=1}
Giả sử dạng 3 của @cor:brmk-measurable đúng với mọi tập compact khác rỗng $A, B \subseteq \mathbb{R}^n$ và mọi $0 \le t \le 1$. Hãy suy ra @thm:brmk-compact. Xét riêng trường hợp $\operatorname{vol}(A) = 0$.
:::

::: exercise exr:brmk-square-segment {level=1}
Cho $Q = [0, 1]^2$ và cho $S = [0, \ell u]$ là một đoạn thẳng có độ dài $\ell$ theo hướng $u = (\cos \theta, \sin \theta)$. Hãy chứng minh rằng $\operatorname{vol}(Q + S) = 1 + \ell (|\cos \theta| + |\sin \theta|)$. Với $\theta$ nào thì giá trị này nhỏ nhất, và nó so với @eq:brmk-bm thế nào?
:::

::: exercise exr:brmk-difference-examples {level=1}
Hãy tìm $Q - Q$ cho hình vuông $Q = [0, 1]^2$ và $H - H$ cho nửa hình tròn $H = \{ x \in B : x_2 \ge 0 \}$. So sánh $\operatorname{vol}(H - H)$ với các cận $4 \operatorname{vol}(H)$ và $6 \operatorname{vol}(H)$.
:::

::: exercise exr:brmk-ellipsoids {level=1}
Với $a \in (0, \infty)^n$, đặt $E_a = \{ x : \sum_i x_i^2 / a_i^2 \le 1 \}$. Hãy chứng minh rằng $E_a + E_b \supseteq E_{a + b}$, rồi suy ra bất đẳng thức cho $E_a$ và $E_b$ từ @lem:brmk-boxes. Hãy chứng minh rằng với $n = 2$, tập $E_a + E_b$ không phải là một hình elip khi $a = (2, 1)$ và $b = (1, 2)$.
:::

::: exercise exr:brmk-cube-diagonal {level=2 compute=true}
Cắt hình lập phương $[0, 1]^3$ bằng các mặt phẳng $x_1 + x_2 + x_3 = \sigma$, $0 \le \sigma \le 3$. Hãy tìm diện tích $A(\sigma)$ của mỗi thiết diện. Sau đó dùng `SectionArea` của gói Go để tính nó tại $\sigma = 0, 0.1, \dots, 3$; mặt phẳng là $\langle x, u \rangle = \sigma / \sqrt{3}$ với vectơ đơn vị $u = (1, 1, 1) / \sqrt{3}$. Hãy kiểm tra công thức của bạn, kiểm tra rằng $\int_0^3 A(\sigma) \, d\sigma = \sqrt{3}$, và kiểm tra rằng $\sqrt{A}$ là hàm lõm.
:::

::: exercise exr:brmk-sum-twice {level=2}
Cho $K$ và $L$ là các vật thể lồi với $K + L = 2K$. Hãy chứng minh rằng $L = K$. Hãy tìm một tập compact $B \ne [0, 1]$ với $[0, 1] + B = 2 [0, 1]$.
:::

::: exercise exr:brmk-determinant {level=2}
Cho $P$ và $R$ là các ma trận đối xứng xác định dương cỡ $n \times n$. Hãy chứng minh rằng $\det(P + R)^{1/n} \ge \det(P)^{1/n} + \det(R)^{1/n}$, và dấu bằng xảy ra chỉ khi $R = \lambda P$. Tại sao bất đẳng thức cho các ellipsoid $\{ x : \langle P^{-1} x, x \rangle \le 1 \}$ không phải là một chứng minh?
:::

::: exercise exr:brmk-lean-boxes {level=2 lean=true}
Trong Lean, hãy chứng minh hai trường hợp của bất đẳng thức. Thứ nhất, với $a \le b$ và $c \le d$, hãy chứng minh $\operatorname{vol}([a, b]) + \operatorname{vol}([c, d]) \le \operatorname{vol}([a, b] + [c, d])$ bằng `MeasureTheory.volume` và `Real.volume_Icc`. Thứ hai, với các hàm dương $a, b : \texttt{Fin } n \to \mathbb{R}$ và $n > 0$, hãy chứng minh bất đẳng thức của @lem:brmk-boxes. Dùng `Real.geom_mean_le_arith_mean_weighted`.
:::

::: exercise exr:brmk-square-overlap {level=2}
Cho $Q = [0, 1]^2$. Hãy chứng minh rằng $\operatorname{vol}(Q \cap (Q + x)) = (1 - |x_1|)(1 - |x_2|)$ với $x \in [-1, 1]^2$. Kiểm tra rằng tích phân của hàm này bằng $1$ và căn bậc hai của nó là hàm lõm, rồi so sánh nó với cận dưới ở bước 2 trong chứng minh của @thm:brmk-rogers-shephard.
:::

::: exercise exr:brmk-symmetric-section {level=2}
Cho $K = -K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$, có điểm trong. Cho $u$ là một vectơ đơn vị, và giả sử $v(s_0) = v(0)$ với một $s_0 > 0$ nào đó. Hãy chứng minh rằng $v$ là hằng số trên $[-s_0, s_0]$, và các thiết diện tại các độ cao trong $[-s_0, s_0]$ là ảnh tịnh tiến của nhau. Hãy nêu một vật thể trong $\mathbb{R}^3$ có tính chất này mà không phải là một khối trụ.
:::

::: exercise exr:brmk-difference-lower {level=2}
Cho $K$ là một vật thể lồi có điểm trong. Hãy chứng minh rằng $\operatorname{vol}(K - K) = 2^n \operatorname{vol}(K)$ khi và chỉ khi $K = 2c - K$ với một điểm $c$ nào đó.
:::

::: exercise exr:brmk-difference-set {level=2}
Cho $A \subseteq \mathbb{R}$ có độ đo $m < \infty$. Hãy chứng minh rằng $\operatorname{vol}(A - A) \ge 2m$ nếu $A$ compact, và cả khi $A$ mở; hãy giải thích tại sao $A - A$ đo được trong cả hai trường hợp. Hãy tìm một tập compact $A$ với $m = 1$ và $\operatorname{vol}(A - A) = 3$.
:::

::: exercise exr:brmk-grunbaum-cones {level=3}
Cho $K \subseteq \mathbb{R}^n$, $n \ge 2$, là một vật thể lồi có điểm trong và có trọng tâm $c$, và cho $H$ là một nửa không gian đóng với $c \in H$. Hãy chứng minh rằng dấu bằng xảy ra trong @thm:brmk-grunbaum khi và chỉ khi $H = \{ \langle x, u \rangle \ge \langle c, u \rangle \}$ với một vectơ đơn vị $u$ và $K = \operatorname{conv}(F \cup \{p\})$, trong đó $F$ là một tập lồi compact trong siêu phẳng $\langle x, u \rangle = -h_K(-u)$ và $\langle p, u \rangle = h_K(u)$.
:::

::: exercise exr:brmk-triangle-centroid {level=3}
Một đường thẳng qua trọng tâm của một tam giác cắt tam giác thành hai phần. Hãy chứng minh rằng phần nhỏ hơn chiếm từ $\frac49$ đến $\frac12$ diện tích. Những đường thẳng nào cho $\frac49$, và những đường thẳng nào cho $\frac12$?
:::

::: exercise exr:brmk-concavity-exponent {level=3}
Với các vật thể lồi $K, L$ và $0 < p \le 1/n$, hãy chứng minh rằng $t \mapsto \operatorname{vol}((1 - t) K + t L)^p$ là hàm lõm trên $[0, 1]$. Với mỗi $p > 1/n$, hãy tìm các vật thể có điểm trong mà với chúng hàm này không lõm.
:::

::: exercise exr:brmk-mean-sections {level=3}
Cho $K \subseteq \mathbb{R}^n$, $n \ge 2$, là một vật thể lồi có điểm trong, và cho $u$ là một vectơ đơn vị. Gọi $w = w_K(u)$ là bề rộng (@def:cbod-width), và gọi $M$ là thể tích lớn nhất của một thiết diện của $K$ vuông góc với $u$. Hãy chứng minh rằng $\frac1n M w \le \operatorname{vol}(K) \le M w \le w \operatorname{vol}_{n-1}(K | u^\perp)$, trong đó $K | u^\perp$ là hình chiếu trực giao của $K$ lên $u^\perp$. Hãy chứng minh rằng cận dưới và cận $\operatorname{vol}(K) \le M w$ đều đạt được.
:::

::: exercise exr:brmk-simplex-difference {level=4 source=kuperberg2008}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong và $D = K - K$.

1. Cho $T = \operatorname{conv}\{0, e_1, \dots, e_n\}$ và $p(x) = \max(\sum_i x_i^+, \sum_i x_i^-)$. Hãy chứng minh rằng $T \cap (T + x) = x^+ + (1 - p(x)) T$ khi $p(x) \le 1$, rồi suy ra rằng mọi đơn hình đều cho dấu bằng trong @thm:brmk-rogers-shephard.
2. Giả sử dấu bằng xảy ra với $K$. Hãy chứng minh rằng $K \cap (K + x)$ là ảnh tịnh tiến của một ảnh vị tự của $K$ với mọi điểm trong $x$ của $D$.

Nguồn phát biểu rằng dấu bằng xảy ra chỉ với các đơn hình [@kuperberg2008, proof of Corollary 1.8]. Bước cuối cùng này không được chứng minh ở đây.
:::

## Cùng trao đổi

1. Bất đẳng thức so sánh một tổng với các phần của nó qua căn bậc $n$ của thể tích. Tại sao chính thể tích lại là đại lượng không thích hợp để so sánh?
2. Những chứng minh nào của chương này cần điểm trong, và điều gì không còn đúng với một đoạn thẳng trong mặt phẳng?
3. Phép đối xứng hóa Steiner và phép vận chuyển khối lượng cho các chứng minh khác của bất đẳng thức. Mỗi cách cần gì từ chương này?

Dự án: mở rộng gói Go để tính $\operatorname{vol}(K - K)/\operatorname{vol}(K)$ cho các đa giác ngẫu nhiên, rồi vẽ các giá trị này cùng các cận $4$ và $6$. Những đa giác nào cho giá trị gần $6$?
