---
title: "Dàn"
source: content/G12-lie-groups/12-lattices/02-mahl-lattices.md
source_hash: "a7a18e1b"
translator: agent
reviewed_by: ""
---

Cho $\Gamma$ là một nhóm con rời rạc của một nhóm Lie $G$. Nó đóng. Thật vậy, nếu các phần tử của $\Gamma$ hội tụ trong $G$ thì thương của hai phần tử liền nhau dần tới $e$, nên từ một lúc nào đó chúng bằng $e$. Độ đo đếm là một độ đo Haar trái và phải trên $\Gamma$, nên $\Delta_\Gamma = 1$. Theo @thm:lhaa-quotient-measure, không gian $G/\Gamma$ có một độ đo Radon bất biến khác $0$ khi và chỉ khi $\Delta_G = 1$ trên $\Gamma$.

::: definition def:mahl-lattice (Dàn trong một nhóm Lie)
Một nhóm con rời rạc $\Gamma$ của một nhóm Lie $G$ là một **dàn trong nhóm Lie** $G$ nếu $G/\Gamma$ có một độ đo Radon $G$-bất biến $\lambda$ với $0 < \lambda(G/\Gamma) < \infty$. Dàn này là *đối compact* nếu $G/\Gamma$ compact.
:::

::: lean def:mahl-lattice
:::

Nói bằng lời, một [[lattice-in-lie-group|dàn trong một nhóm Lie]] là một nhóm con rời rạc có thương với thể tích hữu hạn.

::: proposition prop:mahl-unimodular (Một nhóm có dàn là đơn modula) {lean="none: Mathlib có hàm modula, nhưng không có kết quả này cho các nhóm có dàn"}
Nếu $G$ có một dàn thì $\Delta_G = 1$.
:::

::: proof
Cho $\Gamma$ là một dàn với độ đo $\lambda$. Khi đó $\Delta_G = 1$ trên $\Gamma$, nên $D(g\Gamma) = \Delta_G(g)$ là một hàm liên tục trên $G/\Gamma$. Giả sử $c = \Delta_G(h) > 1$ với một $h \in G$ nào đó. Với $k \in \mathbb{Z}$, cho $E_k = \{ x \in G/\Gamma : c^k \le D(x) < c^{k + 1} \}$. Các tập này rời nhau và phủ $G/\Gamma$. Vì $D(hx) = c\,D(x)$, ta có $hE_k = E_{k + 1}$, và mọi $E_k$ có cùng độ đo. Vì $\lambda(G/\Gamma)$ hữu hạn, độ đo này là $0$. Khi đó $\lambda(G/\Gamma) = 0$, và đây là một mâu thuẫn.
:::

Vậy cho $G$ là một nhóm đơn modula với một độ đo Haar $\mu_G$. Với một nhóm con rời rạc $\Gamma$, ta chuẩn hóa $\lambda$ bằng công thức Weil @eq:lhaa-weil với độ đo đếm trên $\Gamma$. Với mọi hàm Borel $f \ge 0$ trên $G$,
$$ \int_G f \, d\mu_G = \int_{G/\Gamma} \Big( \sum_{\gamma \in \Gamma} f(g\gamma) \Big) d\lambda(g\Gamma) . $$ {#eq:mahl-unfold}
Số $\operatorname{covol}(\Gamma) = \lambda(G/\Gamma) \in (0, \infty]$ là **đối thể tích của nhóm con rời rạc** $\Gamma$. Nó phụ thuộc vào cách chọn $\mu_G$. Nhóm con $\Gamma$ là một dàn khi và chỉ khi đối thể tích của nó hữu hạn.

::: lemma lem:mahl-count (Thể tích của một tập các đại diện) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\Gamma$ là một nhóm con rời rạc của một nhóm Lie đơn modula $G$, và cho $F \subseteq G$ là một tập Borel.

1. $\mu_G(F) = \int_{G/\Gamma} n_F \, d\lambda$, trong đó $n_F(g\Gamma)$ là số phần tử của $g\Gamma \cap F$.
2. Nếu $F$ gặp mọi lớp kề $g\Gamma$ thì $\operatorname{covol}(\Gamma) \le \mu_G(F)$.
3. Nếu $F$ gặp hầu mọi lớp kề tại đúng $m$ điểm thì $\operatorname{covol}(\Gamma) = \mu_G(F)/m$.
:::

::: proof
Phần 1 là @eq:mahl-unfold với $f = \mathbf{1}_F$. Trong phần 2, ta có $n_F \ge 1$ ở khắp nơi, và trong phần 3, $n_F = m$ hầu khắp nơi.
:::

::: example ex:mahl-rn (Các dàn trong nhóm $\mathbb{R}^n$)
Theo @lem:gexp-discrete, một nhóm con rời rạc của $\mathbb{R}^n$ là $\Gamma = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$ với các vectơ độc lập. Với $k = n$, ô gặp mỗi lớp kề một lần, nên $\Gamma$ là một dàn với đối thể tích $|\det(v_1, \dots, v_n)|$ theo độ đo Lebesgue. Đây là số ở Mục 12.1. Với $k < n$, mở rộng các vectơ thành một cơ sở. Tập các $\sum x_iv_i$ với $0 \le x_i < 1$ khi $i \le k$ gặp mỗi lớp kề một lần và có thể tích vô hạn, nên $\Gamma$ không là dàn trong nhóm $\mathbb{R}^n$. Với $G = \mathbb{R}^n$, hai nghĩa của từ này trùng nhau.
:::

::: example ex:mahl-heisenberg (Các điểm nguyên của nhóm Heisenberg)
Trong $\mathrm{Heis}$ với tích @eq:gliea-heisenberg, cho $\Gamma$ là nhóm con gồm các điểm có tọa độ nguyên. Ta có
$$ (x, y, z)(a, b, c) = (x + a, \, y + b, \, z + c + xb) . $$ {#eq:mahl-heis-coset}
Chọn các số nguyên $a$ và $b$ với $0 \le x + a < 1$ và $0 \le y + b < 1$, rồi chọn $c$ với $0 \le z + c + xb < 1$. Cả ba cách chọn đều duy nhất. Vậy hộp $[0, 1)^3$ gặp mỗi lớp kề một lần. Theo @ex:lhaa-three-groups, độ đo $dx \, dy \, dz$ là một độ đo Haar, nên $\operatorname{covol}(\Gamma) = 1$. Hộp đóng là compact và có ảnh là cả $\mathrm{Heis}/\Gamma$, nên $\Gamma$ đối compact.

Hộp này trông giống ô của $\mathbb{Z}^3$, nhưng các mặt của nó được dán theo một cách khác (@fig:mahl-heisenberg). Theo @eq:mahl-heis-coset, điểm $(x, 0, z)$ nằm trong cùng lớp kề với $(x, 1, z + x)$.
:::

::: figure fig:mahl-heisenberg {fig=g12-mahl-heisenberg width=0.62}
Một hộp gặp mỗi lớp kề của các điểm nguyên của $\mathrm{Heis}$ một lần. Mặt trước $y = 0$ được dán vào mặt sau $y = 1$ bằng $(x, 0, z) \mapsto (x, 1, z + x)$: các đường nằm ngang ở phía trước trở thành các đường nghiêng ở phía sau.
:::

::: example ex:mahl-axb-none (Một nhóm không có dàn)
Nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$ không đơn modula (@ex:lhaa-axb). Vậy nó không có dàn, theo @prop:mahl-unimodular. Điều này có thể gây ngạc nhiên, vì hộp $Q$ của @ex:lhaa-axb có các tập tịnh tiến phủ cả nhóm. Các phần tử $(2^k, 2^km)$ dùng để dời $Q$ không lập thành một nhóm con. Ví dụ, $(2, 0)^{-1}(1, 1)(2, 0) = (1, \frac12)$ không phải là một trong số chúng.
:::

::: pitfall pit:mahl-finite-not-compact
Một nhóm con rời rạc đối compact là một dàn (@exr:mahl-cocompact), nhưng một dàn không nhất thiết đối compact. Trong mục sau, $SL(2, \mathbb{Z})$ là một dàn trong $SL(2, \mathbb{R})$, và thương không compact.
:::

::: check chk:mahl-lattices
1. Những nhóm con nào của $\mathbb{Z}$ là dàn trong $\mathbb{Z}$, và những nhóm con nào là dàn trong $\mathbb{R}$?
2. Chứng minh rằng mọi nhóm con rời rạc của một nhóm Lie compact là một dàn. Đối thể tích của nó là bao nhiêu nếu $\mu_G(G) = 1$?
3. Cho $\mu_G$ được thay bằng $5\mu_G$. $\operatorname{covol}(\Gamma)$ thay đổi thế nào?
:::
