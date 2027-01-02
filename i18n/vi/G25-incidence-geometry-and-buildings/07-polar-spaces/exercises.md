---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/exercises.md
source_hash: "79406c39"
translator: agent
reviewed_by: ""
---

::: exercise exr:shlt-tower-point {level=1}
Điểm $(1, 1, 1)$ nằm trên mặt @eq:shlt-tower. Hãy tìm hai đường thẳng của mặt này đi qua điểm đó, và kiểm tra rằng mỗi đường thẳng đó nằm trên mặt này.
:::

::: exercise exr:shlt-grid-two {level=1}
Lấy mặt bậc hai @eq:shlt-grid trên $\mathbb{F}_2$.

1. Hãy dùng ánh xạ của @ex:shlt-grid để liệt kê chín điểm và sáu đường thẳng của mặt bậc hai này.
2. Đặt $p = (1 : 0 : 0 : 0)$. Với mỗi đường thẳng trong bốn đường thẳng không chứa $p$, hãy tìm các điểm của đường thẳng đó cộng tuyến với $p$.
:::

::: exercise exr:shlt-symmetric-char-two {level=1}
Đặt $B(x, y) = x_1 y_1 + x_2 y_2$ trên $\mathbb{F}_2^2$.

1. Hãy tìm mọi vectơ $x$ với $B(x, x) = 0$. Chứng minh rằng các vectơ này tạo thành một không gian con, và $B$ bằng $0$ trên không gian con đó.
2. Giả sử $B$ là một dạng song tuyến tính đối xứng trên một không gian vectơ trên một trường có đặc số $2$. Chứng minh rằng các vectơ $x$ với $B(x, x) = 0$ tạo thành một không gian con, và $B$ là thay phiên trên không gian con đó.
:::

::: exercise exr:shlt-anisotropic {level=1}
Đặt $Q(x, y) = x^2 + x y + y^2$ trên $\mathbb{F}_2^2$.

1. Chứng minh rằng $Q$ không có không điểm nào khác $0$, và dạng song tuyến tính của $Q$ không suy biến.
2. Chứng minh rằng đa thức $t^2 + t + 1$ bất khả quy trên $\mathbb{F}_2$.
3. Dạng $x_0^2 + x_0 y_0 + y_0^2 + x_1 y_1 + x_2 y_2$ trên $\mathbb{F}_2^6$ thuộc họ nào trong sáu họ của @sec:shlt-counts? Dạng này có bao nhiêu điểm kỳ dị và bao nhiêu đường thẳng?
:::

::: exercise exr:shlt-odd-char {level=1}
Giả sử $F$ là một trường có đặc số khác $2$, và giả sử $Q$ là một dạng toàn phương trên $F^m$ với dạng song tuyến tính $B$.

1. Chứng minh rằng một không gian con $U$ có $Q(U) = 0$ khi và chỉ khi $B(U, U) = 0$.
2. Chứng minh rằng điều kiện của trường hợp (c) trong @sec:shlt-forms nói rằng $B$ không suy biến.
:::

::: exercise exr:shlt-count-p5 {level=1}
Lấy mặt bậc hai hyperbolic $x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $\mathbb{F}_3^6$. Mặt bậc hai này có bao nhiêu điểm kỳ dị và bao nhiêu mặt phẳng kỳ dị? Có bao nhiêu đường thẳng đi qua một điểm kỳ dị, và có bao nhiêu đường thẳng? Hãy đếm các đường thẳng theo một cách thứ hai bằng phần 1 của @thm:shlt-two-families.
:::

::: exercise exr:shlt-alternating-even {level=2}
Giả sử $B$ là một dạng thay phiên không suy biến trên $F^m$ với $m \ge 1$. Chứng minh rằng $m$ chẵn, và số chiều lớn nhất của một không gian con hoàn toàn kỳ dị là $m / 2$.
:::

::: exercise exr:shlt-hermitian-line {level=2}
Đặt $q = s^2$, đặt $\sigma(t) = t^s$ trên $\mathbb{F}_q$, và đặt $B(x, y) = \sigma(x_1) y_1 + \sigma(x_2) y_2$ trên $\mathbb{F}_q^2$.

1. Hãy đếm các điểm kỳ dị của $B$ mà không dùng @thm:shlt-counts, và so sánh kết quả với định lý đó khi $n = 1$.
2. Hãy liệt kê các điểm kỳ dị khi $q = 4$.
:::

::: exercise exr:shlt-line-count {level=2}
Giả sử dạng đã cho như trong @thm:shlt-counts, với $n \ge 2$. Gọi $P_k$ là số điểm kỳ dị với hạng $k$ và cùng $e$.

1. Chứng minh rằng có đúng $P_{n - 1}$ đường thẳng đi qua mỗi điểm kỳ dị.
2. Chứng minh rằng số đường thẳng là $P_n P_{n - 1} / (q + 1)$.
3. Hãy tìm số điểm kỳ dị, số đường thẳng và số mặt phẳng kỳ dị của dạng thay phiên trên $\mathbb{F}_2^6$.
:::

::: exercise exr:shlt-dual-basis {level=2}
Đặt $Q = x_1 y_1 + \dots + x_n y_n$ trên $V = F^{2n}$, và giả sử $U, U'$ là các không gian con hoàn toàn kỳ dị có số chiều $n$ với $U \cap U' = 0$.

1. Chứng minh rằng $V = U \oplus U'$.
2. Giả sử $u_1, \dots, u_n$ là một cơ sở của $U$. Chứng minh rằng $U'$ có một cơ sở $u'_1, \dots, u'_n$ với $B(u_i, u'_j) = 1$ khi $i = j$ và $B(u_i, u'_j) = 0$ khi $i \ne j$.
3. Chứng minh rằng trong các tọa độ theo cơ sở $u_1, \dots, u_n, u'_1, \dots, u'_n$, dạng $Q$ lại là $x_1 y_1 + \dots + x_n y_n$.
:::

::: exercise exr:shlt-four-lines {level=2}
Giả sử $L_1, L_2, L_3$ là các đường thẳng của @ex:shlt-regulus, và đặt $L_4 = \langle e_1 + e_4, e_2 - e_3 \rangle$, trên một trường $F$ có đặc số khác $2$.

1. Hãy tính các tọa độ Plücker của $L_4$, và chứng minh rằng $L_4$ chéo nhau với $L_1$, $L_2$ và $L_3$.
2. Chứng minh rằng một đường thẳng cắt cả bốn đường thẳng khi và chỉ khi đường thẳng đó là một đường thẳng $M_{(s : t)}$ của @ex:shlt-regulus với $s^2 + t^2 = 0$.
3. Có bao nhiêu đường thẳng cắt cả bốn đường thẳng khi $F = \mathbb{R}$ và khi $F = \mathbb{C}$? Hãy nêu các đường thẳng đó.
:::

::: exercise exr:shlt-compute-counts {level=2 compute=true}
Hãy dùng `New`, `Make`, `Points` và `Subspaces` của examples/G25/polar, hoặc viết chương trình của riêng bạn. Với mỗi họ trong sáu họ, khi $n = 2$ và khi $n = 3$, hãy đếm các điểm kỳ dị và các không gian con hoàn toàn kỳ dị có số chiều $n$. Hãy làm việc trên $\mathbb{F}_3$ với bốn họ của các dạng thay phiên và các dạng toàn phương, và trên $\mathbb{F}_4$ với hai họ Hermite. Hãy so sánh các số này với @thm:shlt-counts. Hai họ nào cho cùng các số, và vì sao?
:::

::: exercise exr:shlt-lean-one-or-all {level=2 lean=true}
Chứng minh của P2 trong @thm:shlt-forms dùng một sự kiện: một dạng tuyến tính trên một không gian có số chiều $2$ bằng $0$, hoặc hạt nhân của dạng đó có số chiều $1$. Hãy chứng minh điều này trong Lean.

```lean
import Mathlib

theorem one_or_all {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (h : Module.finrank K V = 2) (f : V →ₗ[K] K) :
    f = 0 ∨ Module.finrank K (LinearMap.ker f) = 1 := by
  sorry
```

Nếu $f \ne 0$, thì ảnh của $f$ là một không gian con của $K$ khác $0$. Bổ đề `LinearMap.finrank_range_add_finrank_ker` cho phần còn lại.
:::

::: exercise exr:shlt-meet-of-maximal {level=3}
Giả sử $S$ là một không gian con kỳ dị của một không gian cực theo tiên đề có hạng hữu hạn $n$. Chứng minh rằng $S$ là giao của các không gian con kỳ dị tối đại chứa $S$. Hãy dùng các bước sau.

1. Giả sử $p \notin S$ là một điểm không cộng tuyến với một điểm nào đó của $S$. Chứng minh rằng không có không gian con kỳ dị tối đại nào đi qua $S$ chứa $p$.
2. Giả sử $M$ là một không gian con kỳ dị tối đại. Chứng minh rằng có một không gian con kỳ dị tối đại $M'$ với $M \cap M' = \emptyset$. Hãy đọc lại chứng minh của phần 4 của @thm:shlt-maximal, và xem không gian con nào được giữ cố định trong chứng minh đó.
3. Giả sử $M$ và $M'$ là các không gian con kỳ dị tối đại rời nhau. Với một không gian con $T$ của $M$, đặt $f(T) = T^\perp \cap M'$. Chứng minh rằng $\dim f(T) = n - 2 - \dim T$.
4. Giả sử $p \notin S$ là một điểm cộng tuyến với mọi điểm của $S$. Hãy tìm một không gian con kỳ dị tối đại chứa $S$ và không chứa $p$.
:::

::: exercise exr:shlt-planes-count {level=3}
Đặt $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $\mathbb{F}_q^6$, và giả sử $U$ là một mặt phẳng kỳ dị.

1. Chứng minh rằng hai mặt phẳng kỳ dị khác nhau của cùng một họ cắt nhau tại đúng một điểm.
2. Giả sử $p$ là một điểm của $U$. Hãy dùng @prop:shlt-residue để đếm các mặt phẳng kỳ dị đi qua $p$ thuộc họ của $U$ và khác $U$.
3. Có bao nhiêu mặt phẳng trong mỗi họ? Có bao nhiêu mặt phẳng của họ kia cắt $U$ theo một đường thẳng, và có bao nhiêu mặt phẳng rời $U$? Hãy so sánh với @ex:shlt-planes-meet.
:::

::: exercise exr:shlt-three-points {level=3}
Giả sử $\mathcal{S}$ là một không gian cực theo tiên đề có hạng $2$, có hữu hạn điểm, với đúng $3$ điểm trên mỗi đường thẳng và đúng $t + 1$ đường thẳng đi qua mỗi điểm. Chứng minh rằng $t \le 4$. Hãy dùng các bước sau.

1. Giả sử $x \not\sim y$, đặt $T = \{x, y\}^\perp$, và gọi $V$ là tập các điểm không cộng tuyến với $x$ và không cộng tuyến với $y$. Chứng minh rằng $T$ có $t + 1$ điểm và $V$ có $3t - 2$ điểm.
2. Với $z \in V$, gọi $a_z$ là số điểm của $T$ cộng tuyến với $z$. Chứng minh rằng
$$ \sum_{z \in V} a_z = 2 (t + 1)(t - 1), \qquad \sum_{z \in V} a_z (a_z - 1) = (t + 1) t (t - 1). $$
3. Hãy dùng bất đẳng thức $\big( \sum_z a_z \big)^2 \le |V| \sum_z a_z^2$ để chứng minh rằng $t \le 4$.
:::

::: exercise exr:shlt-perfect {level=3}
Giả sử $F$ là một trường có đặc số $2$ trong đó mỗi phần tử là một bình phương, nên $\alpha \mapsto \alpha^2$ là một song ánh của $F$. Một trường như vậy được gọi là hoàn hảo, và mỗi trường hữu hạn có đặc số $2$ là hoàn hảo. Giả sử $n \ge 2$, và đặt
$$ Q = x_0^2 + x_1 y_1 + \dots + x_n y_n $$
trên $V = F^{2n + 1}$. Chứng minh rằng không gian cực của $Q$ đẳng cấu với không gian cực của một dạng thay phiên không suy biến trên $F^{2n}$. Nghĩa là có một song ánh giữa các điểm biến các đường thẳng thành các đường thẳng. Hãy bắt đầu với dạng song tuyến tính $B$ của $Q$ và vectơ $e_0$ của tọa độ $x_0$.
:::
