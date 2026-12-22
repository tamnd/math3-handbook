---
title: "Bài tập"
source: content/G6-riemann-surfaces/06-riemann-roch/exercises.md
source_hash: "fb7c5683"
translator: agent
reviewed_by: ""
---

Như trong phần lý thuyết, $X$ là một mặt Riemann compact giống $g$ và $K$ là một ước chính tắc trên $X$.

::: exercise exr:rroc-sphere-spaces {level=1}
Dùng @thm:rroc-riemann-roch để chứng minh rằng $l(D) = \max(0, \deg D + 1)$ với mọi ước $D$ trên $\mathbb{P}^1$.
:::

::: exercise exr:rroc-torus-terms {level=1}
Cho $X = \mathbb{C}/\Lambda$. Tìm $l(K)$, $h^1(0)$, $h^1([0])$ và $h^1(-[0])$.
:::

::: exercise exr:rroc-sphere-gaps {level=1}
Cho $a \in \mathbb{C}$. Tìm một cơ sở của $L(n [a])$ trên $\mathbb{P}^1$ với $n \geq 0$. Từ @def:rroc-gap, suy ra rằng không có khoảng trống nào tại $[a]$.
:::

::: exercise exr:rroc-h1-sphere {level=1}
1. Tìm $h^1(n \infty)$ trên $\mathbb{P}^1$ với mọi số nguyên $n$.
2. Cho $D = -3 [0]$ trên $\mathbb{P}^1$. Tìm một cơ sở của $\Omega(D)$ và các họ trong $\mathcal{R}$ biểu diễn cơ sở đối ngẫu của $H^1(D)$.
:::

::: exercise exr:rroc-base-points {level=2}
1. Khi $\deg D > 2g - 2$, hãy suy ra $l(D) = \deg D + 1 - g$ từ @thm:rroc-riemann-roch.
2. Cho $\deg D = 2g - 1$ và $p \in X$. Chứng minh rằng $p$ là một điểm cơ sở của $|D|$ khi và chỉ khi $D \sim K + p$. Giả thiết $g \geq 1$.
3. Suy ra rằng khi $g \geq 1$, cận $2g$ trong phần 2 của @prop:rroc-large-degree là không thể hạ thấp.
:::

::: exercise exr:rroc-genus-one-degree-two {level=2}
Cho $g = 1$ và $p, q \in X$.

1. Chứng minh rằng $X$ có một hàm phân hình bậc $2$ với các cực điểm là $p$ và $q$, hoặc với một cực điểm kép tại $p$ nếu $p = q$.
2. Một hàm như vậy có bao nhiêu điểm phân nhánh?
:::

::: exercise exr:rroc-degree-one {level=2}
Cho $f$ là một hàm phân hình trên $X$ có đúng một cực điểm $p$, cấp $1$. Chứng minh rằng $g = 0$ bằng cách so sánh $l(np)$ với $\deg (np) + 1 - g$ khi $n$ lớn. Không dùng @cor:brc-simple-pole.
:::

::: exercise exr:rroc-gaps-seven {level=2}
Cho $X$ là mặt $y^2 = x^7 - 1$.

1. Tìm các khoảng trống và trọng số tại $\infty$ từ các cấp cực điểm của $x$ và $y$.
2. Với mỗi khoảng trống $n$ tại $\infty$, tìm một vi phân chỉnh hình có cấp $n - 1$ tại $\infty$.
3. Tìm các khoảng trống tại $(1, 0)$ và các khoảng trống tại $(0, i)$.
:::

::: exercise exr:rroc-genus-two-pairs {level=2}
Cho $g = 2$ và $p, q \in X$.

1. Chứng minh rằng $l(p + q) = 2$ nếu $p + q$ là một ước chính tắc, và $l(p + q) = 1$ trong trường hợp ngược lại.
2. Với $y^2 = x^5 - 1$, mô tả mọi cặp $p, q$ thuộc loại thứ nhất.
:::

::: exercise exr:rroc-torus-principal-parts {level=2}
Cho $a_1, \dots, a_k$ là các điểm khác nhau của $\mathbb{C}/\Lambda$ và $c_1, \dots, c_k \in \mathbb{C}$.

1. Chứng minh rằng có một hàm eliptic với các phần chính $c_i/(z - a_i)$ và không có cực điểm nào khác khi và chỉ khi $c_1 + \dots + c_k = 0$.
2. Cho $a \in \mathbb{C}$ với $2a \notin \Lambda$. Tìm các cực điểm và các phần chính của
$$ \frac{\wp'(z) + \wp'(a)}{\wp(z) - \wp(a)} . $$
:::

::: exercise exr:rroc-exact-sequence {level=3}
Cho $D \leq E$ là các ước trên $X$.

1. Chứng minh rằng các ánh xạ tự nhiên trong dãy
$$ 0 \to L(D) \to L(E) \to \mathcal{R}(E)/\mathcal{R}(D) \to H^1(D) \to H^1(E) \to 0 $$
được xác định tốt, và dãy này khớp: ảnh của mỗi ánh xạ là hạt nhân của ánh xạ tiếp theo.
2. Suy ra @thm:rroc-first-form từ dãy này và từ $h^1(0) = g$.
:::

::: exercise exr:rroc-period-proof {level=3}
Đây là một chứng minh thứ hai của @thm:rroc-riemann-roch cho một ước hữu hiệu $D$. Chứng minh này không dùng $H^1(D)$. Cho $\tilde\sigma$ và $W(D)$ như trong Mục 6.2.

1. Cho $\beta = \theta_1 + \bar\theta_2$ với $\theta_1, \theta_2 \in \Omega(X)$, và giả sử $\int_X \tilde\sigma \wedge \beta = 0$ với mọi $\sigma \in W(D)$. Chứng minh rằng $\theta_2 = 0$.
2. Với $\theta \in \Omega(X)$ và $\sigma \in W(D)$ có các nguyên hàm $G_i$ gần các điểm $p_i$, chứng minh rằng $\int_X \tilde\sigma \wedge \theta = 2 \pi i \sum_i \operatorname{Res}_{p_i} (G_i \theta)$.
3. Suy ra rằng ảnh của $W(D)$ trong $H^1(X; \mathbb{C})$ có đối chiều $\dim \Omega(D)$, và chứng minh định lý.
:::

::: exercise exr:rroc-genus-two-equation {level=3}
Cho $g = 2$, và cho $p$ là một điểm Weierstrass của $X$.

1. Chứng minh rằng có $x \in L(2p)$ và $y \in L(5p)$ với cực điểm cấp $2$ và $5$, và với $y^2 = h(x)$ cho một đa thức $h$ bậc $5$. Hãy đếm các hàm trong $L(10p)$.
2. Chứng minh rằng $h$ có các nghiệm phân biệt.
3. Chứng minh rằng $X$ song chỉnh hình với mặt compact $y^2 = h(x)$.
:::

::: exercise exr:rroc-clifford-cases {level=3}
Cho $g \geq 2$.

1. Chứng minh rằng $l(D) \leq \frac{1}{2} \deg D + 1$ với mỗi $D$ thỏa mãn $0 \leq \deg D \leq 2g - 2$, kể cả khi $l(K - D) = 0$.
2. Cho $p$ là một điểm phân nhánh của một ánh xạ chỉnh hình $X \to \mathbb{P}^1$ bậc $2$. Chứng minh rằng $l(2kp) = k + 1$ với $0 \leq k \leq g - 1$.
3. Chứng minh rằng $X$ là siêu eliptic khi và chỉ khi có một ước $D$ trên $X$ với $\deg D = 2$ và $l(D) = 2$.
4. Chứng minh rằng một đường bậc bốn phẳng trơn không siêu eliptic. Hãy so sánh các trọng số.
:::

::: exercise exr:rroc-weil {level=4 source=weil1938}
Weil đã chứng minh định lý mà không dùng tích phân và thặng dư. Trong bài tập này, hãy dùng @thm:rroc-first-form, nhưng không dùng Mục 6.4, trừ @lem:rroc-functionals. Cho $\mathcal{W}$ là tập các ánh xạ tuyến tính $\varphi \colon \mathcal{R} \to \mathbb{C}$ bằng $0$ trên $\mathcal{M}(X)$ và trên $\mathcal{R}(D)$ với một ước $D$ nào đó, có thể phụ thuộc vào $\varphi$.

1. Chứng minh rằng $\mathcal{W}$ là một không gian vectơ số chiều $1$ trên trường $\mathcal{M}(X)$, với $(f \varphi)(r) = \varphi(f r)$.
2. Cho $\varphi \in \mathcal{W}$ khác không, và giả sử $\varphi = 0$ trên $\mathcal{R}(D)$. Chứng minh rằng $l(D) \leq g$, rồi suy ra $\deg D \leq 2g - 1$.
3. Chứng minh rằng trong các $D$ này có một ước lớn nhất. Gọi nó là $\operatorname{div} \varphi$, và chứng minh rằng $\operatorname{div}(f \varphi) = \operatorname{div} f + \operatorname{div} \varphi$ với $f \neq 0$.
4. Đặt $W = \operatorname{div} \varphi$. Chứng minh rằng $h^1(D) = l(W - D)$ với mỗi ước $D$, và rằng $l(W) = g$ và $\deg W = 2g - 2$.
:::

::: exercise exr:rroc-brill-noether {level=4 source=brillnoether1874}
Brill và Noether nghiên cứu các nhóm điểm trên một đường cong phẳng do các đường cong khác cắt ra. Cho $D = p_1 + \dots + p_d$ với các điểm khác nhau, cho $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$ với $g \geq 1$, viết $\omega_j = h_{ij} \, dz_i$ gần $p_i$, và cho $B$ là ma trận của các số $h_{ij}(p_i)$.

1. Chứng minh rằng $l(D) = d + 1 - \operatorname{rank} B$, nên cận của @exr:divl-brill-noether là một đẳng thức.
2. Cho $D + D' \sim K$. Chứng minh luật thuận nghịch $l(D) - l(D') = \frac{1}{2} (\deg D - \deg D')$.
3. Cho $C$ là một đường bậc bốn phẳng trơn. Tìm $l(D)$ trong ba trường hợp sau. Đó là khi ba điểm khác nhau của $C$ nằm trên một đường thẳng, ba điểm không nằm trên một đường thẳng, và bốn điểm của một đường thẳng không tiếp xúc với $C$.
:::

::: exercise exr:rroc-compute {level=2 compute=true}
Dùng gói Go `riemannroch`, hoặc một chương trình của riêng bạn theo @alg:rroc-table.

1. Lập bảng $l(n \infty)$ trên $y^2 = x^{2g + 1} - 1$ với $1 \leq g \leq 4$ và $0 \leq n \leq 4g$, và kiểm tra định lý ở mỗi hàng.
2. Đọc ra các khoảng trống, và so sánh chúng với $1, 3, \dots, 2g - 1$.
3. Với $g = 4$, tìm giá trị lớn nhất của $l(n \infty) - (n + 1 - g)$ và giá trị $n$ đầu tiên tại đó hiệu này bằng $0$.
:::

::: exercise exr:rroc-lean-count {level=2 lean=true}
Trên $y^2 = x^5 - 1$, các đơn thức $x^i y^j$ với $j \leq 1$ và $2i + 5j \leq 10$ lập thành một cơ sở của $L(10 \infty)$. Chứng minh trong Lean rằng có $9 = 10 + 1 - 2$ đơn thức như vậy.

```lean
import Mathlib.Data.Finset.Prod

example : ((Finset.range 6 ×ˢ Finset.range 2).filter
    (fun p => 2 * p.1 + 5 * p.2 ≤ 10)).card = 9 := by
  sorry
```
:::
