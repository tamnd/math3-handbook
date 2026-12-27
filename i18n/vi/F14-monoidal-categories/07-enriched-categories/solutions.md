---
title: Lời giải
source: content/F14-monoidal-categories/07-enriched-categories/solutions.md
source_hash: "baa0664e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:enrc-opening
1. $t(b, a) = 3 + 1 + 5 = 9$ qua $c$ và $d$, và $t(d, c) = 5 + 2 + 3 = 10$ qua $a$ và $b$.
2. Số $0$: có một mũi tên $u \to 0$ với mỗi $u \ge 0$, và không bao giờ có nhiều hơn một.
:::

::: answer chk:enrc-categories
1. Một hàm tử là một đồng cấu đại số $\varphi \colon A \to B$. Một phép biến đổi $\varphi \Rightarrow \psi$ là một phần tử $b \in B$ thỏa $b \varphi(a) = \psi(a) b$ với mọi $a \in A$.
2. Phạm trù thứ nhất ứng với đại số đối có tích $a \star b = b a$. Phạm trù thứ hai ứng với tích tensor $A \otimes B$ với $(a \otimes b)(a' \otimes b') = a a' \otimes b b'$.
:::

::: answer chk:enrc-lawvere
1. Bình phương thì không: $d(0, 1) + d(1, 2) = 2$, nhưng $d(0, 2) = 4$. Căn bậc hai thì có, vì $|x - y|$ là một mêtric và $\sqrt{u} + \sqrt{v} \ge \sqrt{u + v}$.
2. Cả ba đều là $0$. Với số thứ nhất, ta có $0 + 5 \ge 3$. Với hai số kia, ta có $0 + \infty \ge 5$ và $0 + \infty \ge \infty$.
3. Tích là cận trên đúng $1$, và đối tích là cận dưới đúng $0$.
:::

::: answer chk:enrc-base
1. Có. Hàm này đơn điệu, $\min(0, 1) = 0$, và $\min(u, 1) + \min(v, 1) \ge \min(u + v, 1)$. Nó tạo ra khoảng cách $\min(d, 1)$.
2. Đó là ánh xạ $V \otimes_{\mathbb{Z}} W \to V \otimes_K W$, $v \otimes w \mapsto v \otimes w$. Nó toàn ánh, nhưng nói chung không khả nghịch. Với $K = V = W = \mathbb{C}$, các phần tử $i \otimes 1$ và $1 \otimes i$ có cùng một ảnh, và chúng khác nhau trong $\mathbb{C} \otimes_{\mathbb{Z}} \mathbb{C}$.
:::

::: answer chk:enrc-self
1. Một ánh xạ từ một điểm là một điểm của $Y$, và theo @eq:enrc-sup, khoảng cách là khoảng cách của $Y$. Vậy $[X, Y]$ là $Y$.
2. Theo phần 2 của @ex:enrc-cotensors, đối tensor là $[u, v]$, giá trị chân lý của "$u$ kéo theo $v$". Tensor là $\min(u, v)$, giá trị chân lý của "$u$ và $v$".
:::

::: answer chk:enrc-yoneda
1. Cho $P$ là một tiền thứ tự và $g$ là một hàm đơn điệu từ $P$ đến các giá trị chân lý. Khi đó $g(a) = 1$ khi và chỉ khi $g(b) = 1$ với mọi $b$ thỏa $a \le b$.
2. Với $z = a, b, c, d$, các hiệu $t(z, b) - t(z, c)$ là $2 - 5$, $0 - 3$, $8 - 0$ và $7 - 10$. Các số hạng là $0$, $0$, $8$, $0$, và cận trên đúng là $t(c, b) = 8$.
3. Ngay @def:enrc-family đã cần phép bện: ở một vế, $X$ đứng trước $\mathcal{A}(b, c)$, và ở vế kia, nó đứng sau.
:::

::: answer chk:enrc-weighted
1. Đó là $\max(2 - 0, 5 - 2, 3 - 4) = 3$.
2. Lấy $b = L$ trong $d(b, L) = \max(d(b, x), d(b, y))$. Vế trái là $0$, nên $d(L, x) = d(L, y) = 0$ và $x = L = y$.
:::

::: answer chk:enrc-cauchy
1. Không. Ta có $f \ge 1$ và $g \ge 0$, nên cận dưới đúng của $g + f$ ít nhất bằng $1$.
2. Cận dưới đúng trên một tập hữu hạn đạt được, nên có một điểm $p$ thỏa $f(p) = g(p) = 0$. Theo @eq:enrc-modules, ta có $f(x) \le d(x, p) + f(p) = d(x, p)$, và theo @eq:enrc-pair, ta có $d(x, p) \le f(x) + g(p) = f(x)$. Theo cùng cách đó, $g(x) = d(p, x)$.
:::

## Bài tập

::: solution exr:enrc-truth
Một hàm tử làm giàu là một ánh xạ $h$ thỏa $P(a, b) \le Q(h(a), h(b))$, nên $a \le b$ cho $h(a) \le h(b)$. Đây là các ánh xạ đơn điệu. Một phép biến đổi $h \Rightarrow k$ là một họ các mũi tên $1 \to Q(h(a), k(a))$. Vậy có một phép biến đổi khi và chỉ khi $h(a) \le k(a)$ với mọi $a$, và khi đó chỉ có một. Các đẳng thức đúng vì có nhiều nhất một cấu xạ giữa hai giá trị chân lý.
:::

::: solution exr:enrc-graph-distance
Dãy điểm $x, x$ có tổng $w(x, x) = 0$, nên $t(x, x) = 0$. Dãy điểm $x, y$ cho $t(x, y) \le w(x, y)$. Một dãy điểm từ $x$ đến $y$ và một dãy điểm từ $y$ đến $z$ tạo thành một dãy điểm từ $x$ đến $z$, và tổng của nó là tổng của hai tổng. Lấy cận dưới đúng trên cả hai, ta được $t(x, z) \le t(x, y) + t(y, z)$. Bây giờ cho $s$ là một mêtric Lawvere thỏa $s \le w$. Theo bất đẳng thức tam giác, $s(x, y) \le \sum_i s(x_i, x_{i + 1}) \le \sum_i w(x_i, x_{i + 1})$ với mỗi dãy điểm, nên $s \le t$.
:::

::: solution exr:enrc-table
Không. Từ điểm thứ nhất đến điểm thứ ba, bảng có $8$, nhưng qua điểm thứ hai, tổng là $3 + 4 = 7$. Từ điểm thứ ba đến điểm thứ hai, bảng có $5$, nhưng qua điểm thứ nhất, tổng là $1 + 3 = 4$. Các số còn lại không lớn hơn các đường vòng của chúng. Với hai số mới
$$ \begin{pmatrix} 0 & 3 & 7 \\ 2 & 0 & 4 \\ 1 & 4 & 0 \end{pmatrix} $$
ta có sáu đường vòng là $7 + 4 \ge 3$, $3 + 4 \ge 7$, $4 + 1 \ge 2$, $2 + 7 \ge 4$, $4 + 2 \ge 1$ và $1 + 3 \ge 4$. Vậy đây là một mêtric Lawvere. Theo @exr:enrc-graph-distance, nó là mêtric lớn nhất, vì cả hai số mới đều là tổng dọc theo các dãy điểm.
:::

::: solution exr:enrc-underlying-metric
Một cấu xạ $x \to y$ là một mũi tên $0 \to d(x, y)$, tức là $0 \ge d(x, y)$. Vậy phạm trù nền là tiền thứ tự với $x \le y$ nếu $d(x, y) = 0$. Với một không gian mêtric, đây là quan hệ bằng nhau, và chỉ có các cấu xạ đồng nhất. Với đường thẳng một chiều, $(y - x)^+ = 0$ nói rằng $y \le x$. Vậy có một mũi tên từ $x$ đến $y$ khi và chỉ khi $x \ge y$.
:::

::: solution exr:enrc-line-functors
1. Mỗi điểm $u$ của $[0, \infty]$ cho một hàm tử, vì $d(u, u) = 0$.
2. Điều kiện là $(h(v) - h(u))^+ \le (v - u)^+$ với mọi $u$ và $v$. Khi $v \le u$, vế phải là $0$, kể cả khi $u = \infty$, nên điều kiện nói rằng $h(v) \le h(u)$. Khi $u < v < \infty$, nó nói rằng $h(v) \le h(u) + (v - u)$. Khi $u < v = \infty$, vế phải là $\infty$, và không có điều kiện nào.
:::

::: solution exr:enrc-graded
Vật đơn vị là $K_1$. Vậy phạm trù này là một không gian phân bậc $A = \bigoplus_g A_g$ với một tích $A_g \otimes A_h \to A_{g h}$ và một phần tử đơn vị trong $A_1$, thỏa các luật của một đại số. Đây là một đại số $G$-phân bậc. Các hàm tử làm giàu là các đồng cấu đại số $\varphi$ thỏa $\varphi(A_g) \subseteq B_g$. Một phép biến đổi $\varphi \Rightarrow \psi$ là một cấu xạ $K_1 \to B$, tức là một phần tử $b$ của $B_1$, thỏa $b \varphi(a) = \psi(a) b$ với mọi $a$. Các phần tử thuộc những bậc khác thì không được phép.
:::

::: solution exr:enrc-free-linear
Các đẳng cấu $K[S] \otimes K[T] \to K[S \times T]$, $s \otimes t \mapsto (s, t)$, và $K \to K[1]$ là tự nhiên, và các tiên đề đúng trên các phần tử cơ sở. Vậy $K[\mathcal{C}]$ có các vật của $\mathcal{C}$, và một cấu xạ là một tổ hợp tuyến tính hình thức của các cấu xạ $a \to b$ của $\mathcal{C}$. Phép hợp thành là mở rộng song tuyến tính của phép hợp thành của $\mathcal{C}$. Một ánh xạ tuyến tính $K[\operatorname{Hom}(a, b)] \to \mathcal{D}(H(a), H(b))$ cũng chính là một ánh xạ tập hợp $\operatorname{Hom}(a, b) \to \mathcal{D}_0(H(a), H(b))$. Hai vế của quy tắc về các hợp thành là song tuyến tính, nên chỉ cần kiểm tra nó trên các phần tử cơ sở, và ở đó nó là quy tắc cho $\mathcal{C} \to \mathcal{D}_0$. Quy tắc về các đơn vị là như nhau ở cả hai phía. Với một nhóm $G$ được xem là phạm trù một vật, $K[\mathsf{B}G]$ là phạm trù của đại số nhóm.
:::

::: solution exr:enrc-isometry
Các vật đẳng cấu của $[0, \infty]$ thì bằng nhau, nên đây là các ánh xạ thỏa $d(h(x), h(y)) = d(x, y)$ với mọi $x$ và $y$. Chúng không nhất thiết đơn ánh: một không gian có hai điểm và mọi khoảng cách là $0$ được đưa đến một điểm. Nếu $X$ là một không gian mêtric và $h(x) = h(y)$, thì $d(x, y) = 0$ và $x = y$. Vậy với các không gian mêtric, chúng là các phép nhúng đẳng cự.
:::

::: solution exr:enrc-zero-distance
Theo phần 3 của @prop:enrc-metric, có một phép biến đổi khi và chỉ khi mọi số $d(h(x), k(x))$ là $0$, và khi đó cận trên đúng của chúng là $0$. Theo ngôn ngữ của @eq:enrc-sup, đó là bất đẳng thức $0 \ge [X, Y](h, k)$. Trên đường thẳng một chiều, lấy $h(x) = x$ và $k(x) = x - 1$. Cả hai đều bảo toàn mọi khoảng cách, và $d(x, x - 1) = (-1)^+ = 0$. Trong một không gian mêtric, $d(h(x), k(x)) = 0$ cho $h(x) = k(x)$, nên $h = k$.
:::

::: solution exr:enrc-free-module
Cho $X$ là một không gian và $N$ là một $A$-môđun trái. Cho $A$ tác động lên $X \otimes N$ bởi $a (x \otimes n) = x \otimes a n$, và cho $\eta(x) \colon N \to X \otimes N$ là $n \mapsto x \otimes n$. Ánh xạ này là $A$-tuyến tính. Với một $A$-môđun $P$, ánh xạ $h \mapsto (x \mapsto h \circ \eta(x))$ từ $\operatorname{Hom}_A(X \otimes N, P)$ đến $\operatorname{Hom}(X, \operatorname{Hom}_A(N, P))$ là tuyến tính. Nghịch đảo của nó đưa $u$ đến $x \otimes n \mapsto u(x)(n)$, ánh xạ này được xác định tốt vì $u(x)(n)$ là song tuyến tính. Vậy $X \odot N = X \otimes N$, và với $N = A$, đây là $X \otimes A$, một môđun tự do có một cơ sở của $X$ làm cơ sở. Đối tensor là không gian $\operatorname{Hom}(X, N)$ với $(a \varphi)(x) = a \varphi(x)$. Một ánh xạ $A$-tuyến tính $M \to \operatorname{Hom}(X, N)$ là một ánh xạ tuyến tính $X \to \operatorname{Hom}_A(M, N)$.
:::

::: solution exr:enrc-lean
```lean
import Mathlib.CategoryTheory.Enriched.Basic
import Mathlib.Basic.ENNReal.Basic
open CategoryTheory MonoidalCategory ENNReal OrderDual

example [MonoidalCategory ℝ≥0∞ᵒᵈ]
    (hI : 𝟙_ ℝ≥0∞ᵒᵈ = toDual 0)
    (hT : ∀ u v : ℝ≥0∞ᵒᵈ, u ⊗ v = toDual (ofDual u + ofDual v))
    {X : Type*} [EnrichedCategory ℝ≥0∞ᵒᵈ X] (d : X → X → ℝ≥0∞)
    (hd : ∀ x y : X, (x ⟶[ℝ≥0∞ᵒᵈ] y) = toDual (d x y)) (x y z : X) :
    d x x = 0 ∧ d x z ≤ d x y + d y z := by
  have h := leOfHom (eId ℝ≥0∞ᵒᵈ x)
  have k := leOfHom (eComp ℝ≥0∞ᵒᵈ x y z)
  rw [hI, hd] at h
  rw [hT, hd, hd, hd] at k
  exact ⟨le_antisymm h zero_le, k⟩
```

Đơn vị `eId` và phép hợp thành `eComp` là các cấu xạ của một tiền thứ tự, và `leOfHom` đọc chúng thành các bất đẳng thức. Mathlib hợp thành theo thứ tự $\mathcal{A}(a, b) \otimes \mathcal{A}(b, c) \to \mathcal{A}(a, c)$.
:::

::: solution exr:enrc-degrees
Theo phần 1 của @prop:enrc-functor-category, các phần tử bậc $g$ là các cấu xạ từ $K_g$ đến vật này, tức là các phép biến đổi có hình dạng $K_g$. Một phép biến đổi như thế là một phần tử $z \in A_g$. Vế trái của @eq:enrc-family đưa $1 \otimes a$ đến $z a$, và vế phải đưa nó đến $a z$. Vậy phần bậc $g$ là
$$ \{ z \in A_g : z a = a z \text{ với mọi } a \in A \} . $$
Hợp lại, các phần này là tâm của $A$. Thật vậy, cho $z = \sum_g z_g$ thuộc tâm và $a \in A_h$. Khi đó $\sum_g (z_g a - a z_g) = 0$, và các số hạng có các bậc khác nhau $g h = h g$. Vậy mỗi $z_g$ giao hoán với $a$, và thuộc tâm. Các phép biến đổi $\mathcal{V}$-tự nhiên là các phần tử của tâm có bậc là đơn vị của nhóm. Với $A = K[x]$, vật này là toàn bộ $K[x]$, và các phép biến đổi $\mathcal{V}$-tự nhiên là các hằng $K$, ở bậc $0$.
:::

::: solution exr:enrc-completion
Theo @thm:enrc-cauchy, ta có $f = g = d(-, p)$ và $f' = g' = d(-, p')$. Bất đẳng thức tam giác trong $\widehat X$ cho $d(p, p') \le d(x, p) + d(x, p') = g(x) + f'(x)$ và $f'(x) - f(x) = d(x, p') - d(x, p) \le d(p, p')$ với mọi $x \in X$. Vậy cận dưới đúng ít nhất bằng $d(p, p')$, và cận trên đúng nhiều nhất bằng $d(p, p')$. Bây giờ lấy các $x_n$ trong $X$ thỏa $x_n \to p$. Khi đó $f(x_n) = g(x_n) \to 0$ và $f'(x_n) \to d(p, p')$. Vậy $g(x_n) + f'(x_n)$ và $f'(x_n) - f(x_n)$ đều dần đến $d(p, p')$, và đẳng thức đúng trong cả hai trường hợp.
:::

::: solution exr:enrc-hausdorff
1. Với mọi $a \in A$, ta có $f_A(x) \le d(x, a) \le d(x, y) + d(y, a)$. Lấy cận dưới đúng theo $a$, ta được $f_A(x) \le d(x, y) + f_A(y)$.
2. Đặt $s = \sup_{a \in A} f_B(a)$. Với $a \in A$, ta có $f_A(a) = 0$, nên số hạng tại $x = a$ là $f_B(a)$, và khoảng cách ít nhất bằng $s$. Theo phần 1 cho $B$, ta có $f_B(x) \le d(x, a) + f_B(a) \le d(x, a) + s$ với mọi $a \in A$. Lấy cận dưới đúng theo $a$, ta được $f_B(x) \le f_A(x) + s$, nên $(f_B(x) - f_A(x))^+ \le s$, kể cả khi $f_A(x) = \infty$.
3. Từ $A$ đến $B$, khoảng cách là $f_B(0) = 0$, vì $0 \in B$. Từ $B$ đến $A$, nó là $\sup_{b \in [0, 1]} |b| = 1$. Khoảng cách lớn hơn trong hai chiều thì đối xứng. Với các tập con compact khác rỗng của một không gian mêtric, đó là [[hausdorff-distance|khoảng cách Hausdorff]]. Với các tập con khác, nó có thể là $\infty$, hoặc là $0$ dù hai tập con khác nhau.
:::

::: hint exr:enrc-ultrametric
Các quy tắc là $f(x) \le \max(d(x, y), f(y))$, $g(y) \le \max(g(x), d(x, y))$, $d(x, y) \le \max(f(x), g(y))$ và $\inf_x \max(g(x), f(x)) = 0$. Trước hết, hãy chứng minh rằng bổ sung đầy đủ của một không gian siêu mêtric là siêu mêtric, bằng cách qua giới hạn trong bất đẳng thức mạnh. Sau đó, hãy theo chứng minh của @thm:enrc-cauchy với $\max$ thay cho tổng. Từ $f(x) \le \max(d(x, x_n), f(x_n))$ và $d(x, x_n) \le \max(f(x), g(x_n))$, bạn được $f(x) = d(x, p)$ khi $n \to \infty$.
:::
