---
title: "Độ cao của các mặt phẳng"
source: content/T8-diophantine-approximation/09-subspace-theorem/05-dsub-heights.md
source_hash: "294d7e53"
translator: agent
reviewed_by: ""
---

Bổ đề Roth cho các siêu phẳng cần các siêu phẳng $S(Q)$ của @lem:dsub-vanishing có độ cao lớn. Mục này chứng tỏ rằng chúng có độ cao lớn, hoặc $S(Q)$ không di chuyển.

## Độ cao của một không gian con hữu tỉ

Với một không gian con $S$ của $\mathbb{Q}^n$, các điểm của $S \cap \mathbb{Z}^n$ tạo thành một dàn trong $S \otimes \mathbb{R}$. Đối thể tích của dàn này là *độ cao* $H(S)$. Một siêu phẳng $S$ có một *pháp vectơ nguyên thủy* $N \in \mathbb{Z}^n$: các tọa độ của $N$ không có thừa số nguyên tố chung, và $S = \{x : N \cdot x = 0\}$. Các định thức con của hàng $N$ là các tọa độ của nó, và ước chung lớn nhất của chúng là $1$. Vậy @prop:dsie-kernel-lattice cho
$$ H(S) = \lvert N\rvert_2 . $$ {#eq:dsub-height}
Với $v_1, \dots, v_{n-1} \in \mathbb{R}^n$ độc lập, *tích có hướng* $v_1 \times \dots \times v_{n-1}$ là vectơ với $y \cdot (v_1 \times \dots \times v_{n-1}) = \det(y, v_1, \dots, v_{n-1})$ với mọi $y$. Các tọa độ của nó là các định thức con cấp $n - 1$ của ma trận có các cột $v_j$, sai khác dấu. Độ dài của nó là thể tích $(n - 1)$ chiều của hình hộp dựng trên các $v_j$. Nếu các $v_j$ là các vectơ nguyên trong $S$, thì tích có hướng là $k$ lần $\pm N$, trong đó $k$ là chỉ số của dàn sinh bởi chúng trong $S \cap \mathbb{Z}^n$.

::: example ex:dsub-height (Một mặt phẳng trong không gian)
Gọi $S$ là mặt phẳng $3x - 5y + 2z = 0$, nên $H(S) = \sqrt{38} = 6.164\ldots$. Các điểm $(5, 3, 0)$ và $(2, 0, -3)$ nằm trong nó, và $(5, 3, 0) \times (2, 0, -3) = (-9, 15, -6) = -3\,(3, -5, 2)$. Vậy chúng sinh ra một dàn con có chỉ số $3$. Các điểm $(1, 1, 1)$ và $(5, 3, 0)$ cho $(-3, 5, -2)$, nên chúng là một cơ sở của $S \cap \mathbb{Z}^3$.
:::

@fig:dsub-height cho thấy mặt phẳng này cùng một ô của dàn của nó.

::: figure fig:dsub-height {fig=t8-dsub-height width=0.8}
Mặt phẳng $3x - 5y + 2z = 0$ cùng các điểm nguyên của nó ở gần $0$. Hình bình hành tô bóng của $(1, 1, 1)$ và $(5, 3, 0)$ là một ô có diện tích $\sqrt{38}$, và hình bình hành của $(5, 3, 0)$ và $(2, 0, -3)$ có diện tích gấp ba lần. Pháp vectơ $(3, -5, 2)$ được vẽ thành một mũi tên.
:::

## Hai khả năng

Cho các dạng như trong @sec:dsub-index, với $\lvert c_i\rvert \leq 1$. Với $Q$ có $\lambda_{n-1}(Q) \leq Q^{-\delta}$, cho $v_1, \dots, v_{n-1}$ đạt $n - 1$ cực tiểu đầu tiên của $\Pi_c(Q)$, gọi $S(Q)$ là không gian sinh bởi chúng, và $N(Q)$ là pháp vectơ nguyên thủy của nó.

Tích có hướng nối $N(Q)$ với các dạng đối ngẫu $L^*_i$ của @sec:dsub-parametric. Với mỗi ma trận khả nghịch $M$, ta có $Mv_1 \times \dots \times Mv_{n-1} = (\det M)\,M^{-\mathsf T}(v_1 \times \dots \times v_{n-1})$, vì cả hai vế có tích vô hướng với $y$ bằng $\det M\det(M^{-1}y, v_1, \dots)$. Tọa độ $i$ của vế trái là một định thức con của ma trận $(L_l(v_j))$ bỏ hàng $l = i$. Vì $\lvert L_l(v_j)\rvert \leq \lambda_jQ^{c_l}$ và $\sum_{l\neq i}c_l = -c_i$,
$$ \lvert L^*_i(N(Q))\rvert \leq \frac{(n-1)!}{\lvert D\rvert}\,\lambda_1\cdots\lambda_{n-1}\,Q^{-c_i} \leq C_1Q^{-c_i-\eta} , \qquad \eta = (n - 1)\delta . $$ {#eq:dsub-normal}
Đặt $I = \{i : c_i \geq -\eta/2\}$. Tập này khác rỗng, vì có một $c_i \geq 0$. Với $i \in I$, cận là $C_1Q^{-\eta/2}$. Gọi $V(I)$ là không gian con của $\mathbb{Q}^n$ sinh bởi các điểm nguyên $y$ với $L^*_i(y) = 0$ với mọi $i \in I$. Nó phụ thuộc vào các dạng, $c$ và $\delta$, nhưng không phụ thuộc vào $Q$.

::: proposition prop:dsub-dichotomy (Mặt phẳng cố định hoặc độ cao lớn) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $\mathcal{Q}$ là một tập không bị chặn gồm các số $Q \geq 1$ với $\lambda_{n-1}(Q) \leq Q^{-\delta}$, và $\gamma = \eta/(2d)$.

1. Nếu $V(I) \neq 0$, thì $V(I)$ là một đường thẳng, và $S(Q) = V(I)^\perp$ với mọi $Q \in \mathcal{Q}$ đủ lớn.
2. Nếu $V(I) = 0$, thì $H(S(Q)) \geq Q^\gamma$ với mọi $Q \in \mathcal{Q}$ đủ lớn.

Trong cả hai trường hợp, $H(S(Q)) \leq Q^n$ với mọi $Q \in \mathcal{Q}$ đủ lớn.
:::

::: proof
*Phần 1.* Cho $y_1, \dots, y_k$ là các điểm nguyên sinh ra $V(I)$. Khi đó $y_l \cdot v_j = \sum_{i\notin I}L^*_i(y_l)L_i(v_j)$, và với $i \notin I$ ta có $\lvert L_i(v_j)\rvert \leq Q^{c_i-\delta} < Q^{-\eta/2}$. Vậy $\lvert y_l \cdot v_j\rvert < 1$ khi $Q$ lớn, và số nguyên này bằng $0$. Do đó $V(I)$ trực giao với $S(Q)$, nên nó nằm trong đường thẳng $\mathbb{Q}N(Q)$. Vậy $V(I) = \mathbb{Q}N(Q)$ và $S(Q) = V(I)^\perp$.

*Phần 2.* Vì $V(I) = 0$, có một $i \in I$ với $L^*_i(N(Q)) \neq 0$. Các phần tử của $M^{-\mathsf T}$ thuộc $K$. Như trong chứng minh của @prop:dsub-reduction, bất đẳng thức Liouville cho $\lvert L^*_i(N)\rvert \geq c_2\lvert N\rvert^{-(d-1)}$. Cùng với @eq:dsub-normal, $\lvert N(Q)\rvert^{d-1} \geq (c_2/C_1)Q^{\eta/2}$. Với $d = 1$, vế trái là $1$, nên trường hợp 2 không thể xảy ra. Với $d \geq 2$, ta được $\lvert N(Q)\rvert_2 \geq Q^{\eta/(2d)}$ khi $Q$ lớn.

*Cận trên.* Ta có $\lvert v_j\rvert \leq AQ$, vì $\lambda_j \leq 1$ và $\lvert c_i\rvert \leq 1$. Độ dài của $N(Q)$ không quá độ dài của $v_1 \times \dots \times v_{n-1}$, và độ dài này không quá $\prod\lvert v_j\rvert_2 \leq (\sqrt n\,AQ)^{n-1}$.
:::

Với $n = 2$, các siêu phẳng là các đường thẳng đi qua các xấp xỉ tốt (@exr:dsub-dichotomy-lines).

::: check chk:dsub-heights
1. Tìm pháp vectơ nguyên thủy và độ cao của mặt phẳng sinh bởi $(1, 2, 0)$ và $(0, 1, 2)$.
2. Vì sao $I$ khác rỗng?
3. Trong phần 1 của chứng minh, $\lambda_{n-1}(Q) \leq Q^{-\delta}$ được dùng ở đâu?
:::
