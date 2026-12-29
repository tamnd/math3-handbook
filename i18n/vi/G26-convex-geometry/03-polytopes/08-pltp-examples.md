---
title: "Zonotope, hoán vị và ma trận"
source: content/G26-convex-geometry/03-polytopes/08-pltp-examples.md
source_hash: "33504b7d"
translator: agent
reviewed_by: ""
---

## Tổng của các đoạn thẳng

Sáu hoán vị của $(1, 2, 3)$ là các đỉnh của một hình lục giác đều. Đặt $a_{ij} = (e_i - e_j)/2$. Khi đó hình lục giác này cũng là tổng $(2, 2, 2) + \sum_{i < j} [-a_{ij}, a_{ij}]$. Chẳng hạn, với $u = (1, 2, 3)$, mọi số $\langle a_{ij}, u \rangle$ đều âm, và $(2, 2, 2) - a_{12} - a_{13} - a_{23} = (1, 2, 3)$.

::: definition def:pltp-zonotope (Zonotope) {lean="none: Mathlib không có zonotope"}
Cho $c, a_1, \dots, a_k \in \mathbb{R}^n$. Tập $Z = c + [-a_1, a_1] + \dots + [-a_k, a_k]$ là một **zonotope**. Theo @cor:pltp-operations, nó là một đa diện lồi.
:::

::: proposition prop:pltp-zonotope (Các mặt của một zonotope) {lean="none: Mathlib không có zonotope"}
Với mọi $u \in \mathbb{R}^n$,
$$ h_Z(u) = \langle c, u \rangle + \sum_{i=1}^k |\langle a_i, u \rangle| , \qquad F(Z, u) = c + \sum_{\langle a_i, u \rangle > 0} a_i - \sum_{\langle a_i, u \rangle < 0} a_i + \sum_{\langle a_i, u \rangle = 0} [-a_i, a_i] . $$
Vậy $Z = 2c - Z$, và mỗi mặt khác rỗng của $Z$ là một zonotope.
:::

::: proof
Mặt của $[-a, a]$ theo hướng $u$ là $\{a\}$, $\{-a\}$ hoặc $[-a, a]$, tùy theo $\langle a, u \rangle$ dương, âm hay bằng không, và $h_{[-a, a]}(u) = |\langle a, u \rangle|$. Bây giờ dùng @prop:cbod-support-rules, và dùng @cor:cbod-face-sum khi $u \ne 0$. Khi $u = 0$, cả hai vế đều là $Z$. Vì $[-a, a] = -[-a, a]$, ta được $Z - c = c - Z$.
:::

## Đa diện hoán vị

Cho $x \in \mathbb{R}^n$ có các tọa độ đôi một khác nhau. Thứ hạng của $x_i$ là $1$ cộng với số các chỉ số $j$ sao cho $x_j < x_i$. **Đa diện hoán vị** $\Pi_n$ là bao lồi của $n!$ điểm $(\sigma(1), \dots, \sigma(n))$, $\sigma \in S_n$. Một phân hoạch có thứ tự $(B_1, \dots, B_r)$ của $\{1, \dots, n\}$ là một danh sách các tập khác rỗng, rời nhau, có hợp bằng tập này.

::: proposition prop:pltp-permutahedron (Đa diện hoán vị) {lean="none: Mathlib không có đa diện hoán vị"}
Đặt $\mathbb{1} = (1, \dots, 1)$ và $a_{ij} = (e_i - e_j)/2$.

1. Ta có $\Pi_n = \frac{n + 1}{2} \mathbb{1} + \sum_{i < j} [-a_{ij}, a_{ij}]$. Nếu các tọa độ của $u$ đôi một khác nhau, thì $F(\Pi_n, u)$ là điểm có tọa độ thứ $i$ bằng thứ hạng của $u_i$.
2. Các mặt khác rỗng của $\Pi_n$ tương ứng với các phân hoạch có thứ tự, và mặt của $(B_1, \dots, B_r)$ có số chiều $n - r$. Vậy $\dim \Pi_n = n - 1$, $f_0 = n!$, $f_1 = n!(n - 1)/2$, và $\Pi_n$ có $2^n - 2$ mặt tối đa.
:::

::: proof
Gọi $Z$ là zonotope của phần 1, và cho $u$ có các tọa độ đôi một khác nhau. Khi đó $\langle a_{ij}, u \rangle = (u_i - u_j)/2 \ne 0$. Nếu $u_k$ có thứ hạng $\rho$, thì theo @prop:pltp-zonotope, tọa độ thứ $k$ của $F(Z, u)$ là $\frac{n+1}{2} + \frac{1}{2}((\rho - 1) - (n - \rho)) = \rho$.

1. Mỗi vectơ hoán vị $p$ bằng $F(Z, p)$, nên nó là một đỉnh của $Z$. Ngược lại, cho $v$ là một đỉnh của $Z$. Theo @prop:pltp-fan, phần 3, nón $N(Z, v)$ có số chiều $n$, nên nó có một điểm trong $u$ không nằm trên siêu phẳng $u_i = u_j$ nào. Khi đó $v \in F(Z, u)$ là một vectơ hoán vị. Vậy $Z = \Pi_n$ theo @prop:pltp-faces, phần 4.
2. Mỗi mặt khác rỗng có dạng $F(Z, u)$ với một $u$ nào đó. Gọi $B_1, \dots, B_r$ là các tập mức của $u$, xếp theo thứ tự giá trị tăng dần, và đặt $s_k = |B_1| + \dots + |B_k|$. Theo @prop:pltp-zonotope, $F(Z, u)$ là một điểm $q$ cộng với tổng của các đoạn $[-a_{ij}, a_{ij}]$ sao cho $i, j$ nằm trong cùng một khối, và $q_l = (s_{k-1} + s_k + 1)/2$ khi $l \in B_k$. Các khối dùng các tọa độ rời nhau. Vậy mặt này là tích của các đa diện hoán vị đã tịnh tiến, mỗi khối một đa diện, và các đỉnh của nó là các tích của các đỉnh. Do đó, áp dụng phần 1 cho mỗi khối, các đỉnh của mặt này là các điểm $x$ biến mỗi $B_k$ lên $\{ s_{k-1} + 1, \dots, s_k \}$. Từ các đỉnh này ta tìm lại được $B_1$, là tập các $i$ sao cho $x_i = 1$ tại một đỉnh nào đó, rồi tìm $B_2, B_3, \dots$ theo cùng cách. Mỗi phân hoạch có thứ tự đều xuất hiện, chẳng hạn khi $u = k$ trên $B_k$. Một tổng các đoạn thẳng chứa một ảnh tịnh tiến của tổng của những đoạn mà các vectơ của chúng lập thành một cơ sở của không gian sinh bởi tất cả các đoạn. Vậy số chiều của mặt bằng số chiều của không gian sinh bởi các $e_i - e_j$ với $i, j$ trong cùng một khối, tức là $\sum_k (|B_k| - 1) = n - r$. Bây giờ $r = n$ cho $n!$ đỉnh, $r = n - 1$ cho $\binom{n}{2}(n-1)!$ cạnh, và $r = 2$ cho $2^n - 2$ mặt tối đa.
:::

Khi $n = 4$, điều này cho $f = (24, 36, 14)$, và chương trình của chúng tôi tìm được cùng kết quả từ tổng của sáu đoạn thẳng. Các mặt tối đa có các khối cỡ $1$ và $3$ là hình lục giác, còn sáu mặt tối đa có hai khối cỡ $2$ là hình vuông (@fig:pltp-permutahedron).

::: figure fig:pltp-permutahedron {fig=g26-pltp-permutahedron}
Đa diện hoán vị $\Pi_4$, chiếu từ không gian $x_1 + x_2 + x_3 + x_4 = 10$ lên trang giấy. Các mặt tối đa của nó là 8 hình lục giác và 6 hình vuông. Các mặt tối đa phía trước được tô bóng, một hình lục giác và một hình vuông có màu thứ hai, và các cạnh phía sau vẽ nét đứt.
:::

## Đa diện Birkhoff

Một ma trận thực cỡ $n \times n$ là ma trận ngẫu nhiên kép nếu các phần tử của nó không âm và tổng mỗi hàng, tổng mỗi cột đều bằng $1$. **Đa diện Birkhoff** $B_n \subseteq \mathbb{R}^{n \times n}$ là tập các ma trận này, với tích vô hướng $\langle X, Y \rangle = \sum_{i,j} x_{ij} y_{ij}$. Các phần tử của các ma trận này nằm trong $[0, 1]$, nên $B_n$ là một H-tập đa diện bị chặn, tức là một H-đa diện. Ma trận hoán vị $P_\sigma$ có phần tử $1$ tại mỗi vị trí $(i, \sigma(i))$ và $0$ ở mọi vị trí khác. Ta viết $\sigma$ trên một dòng dưới dạng $(\sigma(1), \dots, \sigma(n))$. Như vậy $P_{(1, 2)}$ là ma trận đơn vị cỡ $2$.

Khi $n = 3$, ta có
$$ X = \frac{1}{6} \begin{pmatrix} 3 & 3 & 0 \\ 1 & 3 & 2 \\ 2 & 0 & 4 \end{pmatrix} = \frac{1}{2} P_{(1,2,3)} + \frac{1}{3} P_{(2,3,1)} + \frac{1}{6} P_{(2,1,3)} . $$
Để tìm các trọng số như vậy, hãy chọn một hoán vị sao cho các phần tử tương ứng của nó trong $X$ đều dương, lấy phần tử nhỏ nhất trong số đó làm trọng số của nó, trừ đi, rồi lặp lại. Một hoán vị như vậy tồn tại theo @thm:pltp-birkhoff, phần 1, áp dụng cho phần còn lại chia cho tổng hàng của nó, và mỗi bước làm thêm một phần tử bằng $0$. Chương trình của chúng tôi tìm được cùng các trọng số.

::: theorem thm:pltp-birkhoff (Đa diện Birkhoff) {lean="none: Mathlib có phần 1 dưới tên doublyStochastic_eq_convexHull_permMatrix và không có gì về số chiều và các mặt tối đa"}

1. Các đỉnh của $B_n$ là $n!$ ma trận hoán vị, và $B_n = \operatorname{conv}\{ P_\sigma : \sigma \in S_n \}$.
2. Ta có $\dim B_n = (n - 1)^2$.
3. Khi $n \ge 3$, các mặt tối đa của $B_n$ là $n^2$ tập $F_{ij} = \{ X \in B_n : x_{ij} = 0 \}$. Khi $n = 2$, $B_2$ là một đoạn thẳng.
:::

::: proof

1. Cho $X \in B_n$ không phải là ma trận hoán vị. Một ma trận trong $B_n$ chỉ có các phần tử $0$ và $1$ thì có đúng một số $1$ trong mỗi hàng và mỗi cột, nên nó là một $P_\sigma$ nào đó. Vậy có một phần tử của $X$ nằm trong $(0, 1)$. Gọi $G$ là đồ thị mà các nút là các hàng và các cột, và mỗi $x_{ij} \in (0, 1)$ cho một cạnh $\{i, j\}$. Tổng của một hàng bằng $1$, nên nếu hàng đó có một phần tử trong $(0, 1)$ thì nó còn có một phần tử thứ hai như vậy, và điều tương tự đúng cho các cột. Vậy $G$ có một chu trình, và chu trình này đi qua hàng và cột xen kẽ nhau. Gọi $E$ là ma trận có các phần tử $+1$ và $-1$ xen kẽ trên các cạnh của chu trình và $0$ ở mọi vị trí khác. Mọi tổng hàng và tổng cột của $E$ đều bằng $0$, nên $X \pm \varepsilon E \in B_n$ khi $\varepsilon > 0$ đủ nhỏ. Vậy $X$ không phải là điểm cực biên, nên không phải là đỉnh (@prop:pltp-faces, phần 4). Ngược lại, trên $B_n$ ta có $\langle P_\sigma, X \rangle = \sum_i x_{i \sigma(i)} \le n$, và dấu bằng chỉ xảy ra khi $X = P_\sigma$, nên $F(B_n, P_\sigma) = \{ P_\sigma \}$. Bây giờ @prop:pltp-faces, phần 4, cho $B_n = \operatorname{conv} \operatorname{vert} B_n$.
2. Gọi $T(X) \in \mathbb{R}^{2n}$ là danh sách các tổng hàng và các tổng cột của $X$. Các ảnh $T(E_{1j}) = (e_1, e_j)$, $j = 1, \dots, n$, và $T(E_{i1}) = (e_i, e_1)$, $i = 2, \dots, n$, độc lập tuyến tính. Thật vậy, trong một tổ hợp bằng không $\sum_j \alpha_j (e_1, e_j) + \sum_{i \ge 2} \beta_i (e_i, e_1)$, nửa đầu cho $\beta_i = 0$, rồi nửa sau cho $\alpha_j = 0$. Mỗi ảnh $(r, s)$ thỏa mãn $\sum r_i = \sum s_j$, nên $\operatorname{rank} T = 2n - 1$, và $\dim \ker T = (n - 1)^2$ theo @thm:rank-nullity. Gọi $J/n$ là ma trận có mọi phần tử bằng $1/n$. Khi đó $B_n \subseteq A = J/n + \ker T$, và $J/n + Y \in B_n$ khi $Y \in \ker T$ và mọi $|y_{ij}| < 1/n$. Vậy $\dim B_n = \dim A = (n - 1)^2$.
3. Vì $B_n = A \cap \{ x_{ij} \ge 0 \text{ với mọi } i, j \}$, theo @thm:pltp-facets, phần 2, mỗi mặt tối đa là một tập $F_{ij}$ nào đó. Mỗi $F_{ij} = F(B_n, -E_{ij})$ là một mặt, vì $-x_{ij} \le 0$ trên $B_n$ và dấu bằng xảy ra tại một $P_\sigma$ nào đó. Cố định $(i, j)$, và gọi $M$ là trung bình của các $P_\sigma$ sao cho $\sigma(i) \ne j$. Khi đó $m_{ij} = 0$. Khi $(k, l) \ne (i, j)$, có một $\sigma$ như vậy thỏa mãn $\sigma(k) = l$. Thật vậy, nếu $k = i$ hoặc $l = j$, thì mọi $\sigma$ sao cho $\sigma(k) = l$ đều thỏa mãn. Trong trường hợp còn lại, $\sigma(i)$ có thể nhận $n - 1 \ge 2$ giá trị khác $l$, và một trong các giá trị đó khác $j$. Vậy $m_{kl} > 0$. Vì $x_{ij}$ bằng $0$ tại $M$ và bằng $1$ tại một $P_\sigma$ nào đó, không gian afin $A \cap \{ x_{ij} = 0 \}$ có số chiều $(n-1)^2 - 1$, và một hình cầu nhỏ tâm $M$ trong không gian đó nằm trong $B_n$. Vậy $F_{ij}$ là một mặt tối đa. Ngoài ra $M \notin F_{kl}$ khi $(k, l) \ne (i, j)$, nên $n^2$ mặt tối đa này đôi một khác nhau. Khi $n = 2$, phần 1 cho đoạn thẳng $[P_{(1,2)}, P_{(2,1)}]$.
:::

Khi $n = 3$, định lý cho $6$ đỉnh, số chiều $4$ và $9$ mặt tối đa. Chương trình của chúng tôi tính $B_3$ từ các hàng của nó, và tìm được số chiều $4$ và $f = (6, 15, 18, 9)$.

::: check chk:pltp-examples

1. Hãy tìm $h_Z$ và các đỉnh của $Z = [-e_1, e_1] + [-e_2, e_2] + [-(e_1 + e_2), e_1 + e_2]$.
2. Phân hoạch có thứ tự nào cho mặt của $\Pi_4$ chứa $(2, 1, 3, 4)$ và $(1, 2, 3, 4)$?
3. Trong bốn tập $F_{ij}$ của $B_2$, những tập nào bằng nhau?
:::
