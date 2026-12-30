---
title: "Tập sắp thứ tự các giao"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/03-har-intersections.md
source_hash: "a6934018"
translator: agent
reviewed_by: ""
---

@sec:har-opening đã sắp mặt phẳng, các đường thẳng và các giao điểm của chúng theo quan hệ bao hàm ngược. Mục này làm điều tương tự cho mọi sắp xếp. Thứ tự này có một phần tử nhỏ nhất, và các đoạn dưới của nó là các dàn các phẳng của những matroid vectơ. Hàm Möbius của nó định nghĩa đa thức đặc trưng.

::: definition def:har-intersection-poset (Tập sắp thứ tự các giao) {lean="none: Mathlib has `AffineSubspace` and `OrderDual` but no intersection poset of an arrangement; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$. **Tập sắp thứ tự các giao** $L(\mathcal{A})$ của nó là tập gồm mọi tập khác rỗng $\bigcap \mathcal{B}$ với $\mathcal{B} \subseteq \mathcal{A}$, sắp theo quan hệ bao hàm ngược: $x \le y$ khi $y \subseteq x$. Với $x \in L(\mathcal{A})$, đặt $\mathcal{A}_x = \{ H \in \mathcal{A} : x \subseteq H \}$.
:::

Toàn bộ không gian $\mathbb{K}^n = \bigcap \emptyset$ thuộc $L(\mathcal{A})$, và nó là phần tử nhỏ nhất $\hat{0}$. Mỗi $H \in \mathcal{A}$ thuộc $L(\mathcal{A})$. Nhiều tập $\mathcal{B}$ có thể cho cùng một phần tử $x$, và tập lớn nhất trong số đó là $\mathcal{A}_x$. Thật vậy, nếu $x = \bigcap \mathcal{B}$, thì $\mathcal{B} \subseteq \mathcal{A}_x$, nên $\bigcap \mathcal{A}_x \subseteq x \subseteq \bigcap \mathcal{A}_x$. Với sắp xếp rỗng, $L(\emptyset) = \{ \mathbb{K}^n \}$. Trong trường hợp 1 của @sec:har-opening, ba điểm là các phần tử tối đại, nên ở đó $L(\mathcal{A})$ không có phần tử lớn nhất.

::: proposition prop:har-geometric (Các đoạn là các dàn hình học) {lean="none: Mathlib has `Set.Iic` and `IsAtomistic` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$.

1. Cho $\mathcal{A}$ là sắp xếp tâm, và cho $M$ là matroid vectơ trên tập $\mathcal{A}$ được cho bởi $H \mapsto a_H$ (@prop:mtd-vectors). Khi đó $M$ là matroid đơn, và $x \mapsto \mathcal{A}_x$ là một phép đẳng cấu từ $L(\mathcal{A})$ lên $L(M)$, có ánh xạ ngược là $F \mapsto \bigcap F$. Phẳng $\mathcal{A}_x$ có hạng $n - \dim x$. Vậy $L(\mathcal{A})$ là một dàn hình học với hàm hạng $\rho(x) = n - \dim x$.
2. Với mỗi $x \in L(\mathcal{A})$, sắp xếp $\mathcal{A}_x$ là sắp xếp tâm, và đoạn $[\hat{0}, x]$ là $L(\mathcal{A}_x)$. Mỗi đoạn của $L(\mathcal{A})$ là một dàn hình học, và mỗi xích tối đại của $[\hat{0}, x]$ có độ dài $n - \dim x$.
3. Tập sắp thứ tự $L(\mathcal{A})$ là một dàn khi và chỉ khi $\mathcal{A}$ là sắp xếp tâm.
:::

::: proof
1. Cho $p \in \bigcap \mathcal{A}$, và với $\mathcal{B} \subseteq \mathcal{A}$, gọi $Z(\mathcal{B})$ là không gian null của $A_{\mathcal{B}}$. Theo @thm:solution-structure, $\bigcap \mathcal{B} = p + Z(\mathcal{B})$. Không có $a_H$ nào bằng $0$, nên $M$ không có phần tử khuyên. Cho $H \neq K$ trong $\mathcal{A}$. Nếu $a_K = c \, a_H$, thì $b_K = a_K \cdot p = c \, b_H$ và $H = K$, điều này sai. Vậy $M$ không có các phần tử song song, và $M$ là matroid đơn. Hạng của một tập $\mathcal{B}$ trong $M$ là $\operatorname{rank} \mathcal{B}$ (@sec:mtd-rank).

   Ta chỉ ra rằng $\bigcap \mathcal{B} \subseteq H$ khi và chỉ khi $\operatorname{rank}(\mathcal{B} \cup \{H\}) = \operatorname{rank} \mathcal{B}$. Nếu hai hạng bằng nhau, thì bao tuyến tính của các $a_K$ với $K \in \mathcal{B}$ chứa $a_H$ theo @prop:subspace-dimension. Khi đó $a_H \cdot v = 0$ với $v \in Z(\mathcal{B})$, và $\bigcap \mathcal{B} = p + Z(\mathcal{B}) \subseteq H$. Nếu $\bigcap \mathcal{B} \subseteq H$, thì $\bigcap (\mathcal{B} \cup \{H\}) = \bigcap \mathcal{B}$, và hai hạng bằng nhau theo @eq:har-dim.

   Vậy $\mathcal{A}_{\bigcap \mathcal{B}} = \operatorname{cl}(\mathcal{B})$ theo @def:mtd-closure, và $\mathcal{A}_x$ là một phẳng với mọi $x \in L(\mathcal{A})$ (@thm:mtd-closure). Với một phẳng $F$, ta được $\mathcal{A}_{\bigcap F} = \operatorname{cl}(F) = F$, còn $\bigcap \mathcal{A}_x = x$ đã được chỉ ra ở trên. Vậy hai ánh xạ là hai song ánh ngược của nhau. Nếu $x \le y$, thì $y \subseteq x$ và $\mathcal{A}_x \subseteq \mathcal{A}_y$. Nếu $F \subseteq G$, thì $\bigcap G \subseteq \bigcap F$, tức là $\bigcap F \le \bigcap G$. Cuối cùng, $x = \bigcap \mathcal{B}$ cho $r(\mathcal{A}_x) = r(\mathcal{B}) = n - \dim x$ theo @eq:har-dim. Theo @thm:glt-correspondence, phần 1, $L(M)$ là một dàn hình học với hàm hạng $r$.
2. Vì $x \subseteq \bigcap \mathcal{A}_x$, sắp xếp $\mathcal{A}_x$ là sắp xếp tâm. Cho $y \in L(\mathcal{A})$ với $y \le x$, tức là $x \subseteq y$. Viết $y = \bigcap \mathcal{B}$. Mỗi $H \in \mathcal{B}$ chứa $x$, nên $\mathcal{B} \subseteq \mathcal{A}_x$ và $y \in L(\mathcal{A}_x)$. Ngược lại, $\mathcal{B} \subseteq \mathcal{A}_x$ cho $x \subseteq \bigcap \mathcal{B}$, nên $\bigcap \mathcal{B}$ khác rỗng và nằm trong $[\hat{0}, x]$. Hai tập có cùng một thứ tự, nên $[\hat{0}, x] = L(\mathcal{A}_x)$, và theo phần 1 đây là một dàn hình học với hàm hạng $n - \dim y$. Theo @thm:dml-semimodular và @def:mob-graded, mỗi xích tối đại của $[\hat{0}, x]$ có độ dài $n - \dim x$. Một đoạn $[x, y]$ là một đoạn của dàn hình học $[\hat{0}, y]$, nên nó là dàn hình học theo @prop:glt-intervals.
3. Nếu $\mathcal{A}$ là sắp xếp tâm, phần 1 áp dụng được. Cho $L(\mathcal{A})$ là một dàn. Khi đó nó có một phần tử lớn nhất $z$, là hội của mọi phần tử của nó. Mỗi $H \in \mathcal{A}$ thuộc $L(\mathcal{A})$, và $H \le z$ có nghĩa là $z \subseteq H$. Vậy tập khác rỗng $z$ nằm trong $\bigcap \mathcal{A}$, và $\mathcal{A}$ là sắp xếp tâm.
:::

Vì vậy, với mọi sắp xếp, ta gọi $\rho(x) = n - \dim x$ là *hạng* của $x \in L(\mathcal{A})$. Nếu $y$ phủ $x$, thì $\dim y = \dim x - 1$. Các phần tử có hạng $1$ là các siêu phẳng của $\mathcal{A}$. Thật vậy, một phần tử $x = \bigcap \mathcal{B}$ có số chiều $n - 1$, với $H \in \mathcal{B}$, là một không gian con afin của $H$ có cùng số chiều, nên $x = H$.

## Đa thức đặc trưng

::: definition def:har-characteristic (Đa thức đặc trưng) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no characteristic polynomial of an arrangement; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{K}^n$, và cho $\mu(x) = \mu(\hat{0}, x)$ với $x \in L(\mathcal{A})$. **Đa thức đặc trưng của sắp xếp** $\mathcal{A}$ là
$$ \chi(\mathcal{A}, t) = \sum_{x \in L(\mathcal{A})} \mu(x) \, t^{\dim x} . $$ {#eq:har-characteristic}
:::

Hạng tử của $\hat{0}$ là $t^n$, và các phần tử có số chiều $n - 1$ là các siêu phẳng, mỗi siêu phẳng có $\mu = -1$. Vậy $\chi(\mathcal{A}, t)$ là một đa thức monic bậc $n$, và hệ số của $t^{n-1}$ là $-\lvert \mathcal{A} \rvert$. Sắp xếp rỗng có $\chi(\emptyset, t) = t^n$. Giá trị $\mu(x)$ chỉ phụ thuộc vào $[\hat{0}, x] = L(\mathcal{A}_x)$.

Với một sắp xếp tâm, @prop:har-geometric cho mối liên hệ với matroid. Cho $\mathcal{A}$ là sắp xếp tâm có hạng $r$, và cho $M$ là matroid vectơ của các vectơ pháp tuyến của nó. Phép đẳng cấu $x \mapsto \mathcal{A}_x$ giữ nguyên $\mu$, và $\dim x = n - r(\mathcal{A}_x)$. Cùng với @def:glt-characteristic và $r(M) = r$, điều này cho
$$ \chi(\mathcal{A}, t) = \sum_{F \in L(M)} \mu(F) \, t^{n - r(F)} = t^{n-r} \, \chi(M, t) . $$ {#eq:har-matroid}

Với mọi sắp xếp có hạng $r$, @prop:har-essential, phần 3, cho một phép đẳng cấu từ $L(\mathcal{A})$ lên $L(\mathcal{A}^{e})$, và phép đẳng cấu này làm mỗi số chiều giảm đi $n - r$. Nó giữ nguyên $\mu$, nên
$$ \chi(\mathcal{A}, t) = t^{n-r} \, \chi(\mathcal{A}^{e}, t) . $$ {#eq:har-essential}
Vậy với một sắp xếp không cốt yếu, $t^{n-r}$ là một nhân tử của $\chi$, và $n - r$ là số chiều của hướng chung $W$.

::: example ex:har-coordinate (Các mặt phẳng tọa độ)
Cho $\mathcal{A}$ là sắp xếp gồm các mặt phẳng $x_1 = 0$, $x_2 = 0$ và $x_3 = 0$ trong $\mathbb{K}^3$. Với $S \subseteq \{1, 2, 3\}$, gọi $x_S$ là tập các điểm có $x_i = 0$ với mọi $i \in S$. Tám tập này khác rỗng và đôi một khác nhau, $\dim x_S = 3 - \lvert S \rvert$, và $x_S \le x_T$ khi và chỉ khi $S \subseteq T$. Vậy $L(\mathcal{A})$ đẳng cấu với $B_3$, và $\mu(x_S) = (-1)^{\lvert S \rvert}$ theo @thm:mob-boolean. Do đó
$$ \chi(\mathcal{A}, t) = t^3 - 3t^2 + 3t - 1 = (t - 1)^3 . $$
Matroid của các vectơ pháp tuyến là matroid tự do trên ba phần tử, đúng như @eq:har-matroid dự đoán với $r = n = 3$.
:::

Trong trường hợp 4 của @sec:har-opening, dạng cốt yếu là sắp xếp gồm ba điểm $0, 1, 2$ của $\mathbb{R}$, với $\chi = t - 3$. Theo @eq:har-essential, ba đường thẳng có $\chi = t(t - 3)$, như bảng của @sec:har-opening cho thấy.

::: check chk:har-intersections

1. Trong trường hợp 1 của @sec:har-opening, những cặp phần tử nào của $L(\mathcal{A})$ không có cận trên?
2. Cho $\mathcal{A}$ là một tập gồm $m$ điểm của $\mathbb{K}$. Tìm $L(\mathcal{A})$ và $\chi(\mathcal{A}, t)$.
3. Cho $\mathcal{A}$ là sắp xếp tâm có hạng $r$. Chỉ ra rằng $t^{n-r}$ chia hết $\chi(\mathcal{A}, t)$, và $\chi(\mathcal{A}, 1) = 0$ nếu $\mathcal{A}$ khác rỗng.
:::
