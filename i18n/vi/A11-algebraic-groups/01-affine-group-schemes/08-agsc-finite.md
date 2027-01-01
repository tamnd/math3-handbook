---
title: "Lược đồ nhóm hữu hạn"
source: content/A11-algebraic-groups/01-affine-group-schemes/08-agsc-finite.md
source_hash: "25084398"
translator: agent
reviewed_by: ""
---

Như trong F14, một lược đồ nhóm afin $G$ là hữu hạn khi $A = \mathcal{O}(G)$ có số chiều hữu hạn trên $k$, và $\dim_k A$ là cấp của $G$.

## Đại số Lie của một hạt nhân Frobenius

::: proposition prop:agsc-frobenius-lie (Đại số Lie của một hạt nhân Frobenius) {lean="none: Mathlib has no Frobenius kernels"}
Cho $G = G_0 \otimes k$ như trong Mục 1.3, và cho $r \geq 1$. Khi đó $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. Nói riêng, $\operatorname{Lie}(\mathrm{GL}_{n,(r)}) = \mathfrak{gl}_n$.
:::

::: proof
Đặt $q = p^r$. Theo @eq:agsc-frobenius-kernel, iđêan của $G_{(r)}$ trong $A = \mathcal{O}(G)$ là $J = (y_1^q, \dots, y_m^q)$, ở đó $y_i = x_i - x_i(e)$, nên $y_i(e) = 0$. Theo phần 4 của @thm:agsc-lie-algebra, $\operatorname{Lie}(G_{(r)})$ là tập các $D \in \operatorname{Der}_k(A, k_e)$ với $D(J) = 0$. Với một $D$ như vậy và $a \in A$, quy tắc Leibniz vào $k_e$ cho
$$ D(a y_i^q) = a(e) \, D(y_i^q) + y_i(e)^q \, D(a) = a(e) \, q \, y_i(e)^{q - 1} D(y_i) = 0 , $$
vì $y_i(e) = 0$ và $q \geq 2$. Vậy mọi phép suy dẫn đều triệt tiêu $J$, và $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$. Với $G = \mathrm{GL}_n$, hãy dùng phần 3 của @thm:agsc-lie-algebra.
:::

Vậy $\mathrm{GL}_{n,(r)}$ có một điểm duy nhất, có chiều Krull $0$ và có đại số Lie với số chiều $n^2$, và theo @prop:agsc-smooth nhóm này không trơn. Gói `examples/A11/hopf` xác nhận số chiều, đại số Lie và chiều Krull trong mười trường hợp với $n \leq 2$, và xác nhận điểm duy nhất trên $\mathbb{F}_p$ trong tám trường hợp với $p \leq 3$.

## Ba nhóm cấp $p$

Trong một đại số Hopf $A$, một phần tử $g$ là [[grouplike-element|phần tử kiểu nhóm]] nếu $\Delta(g) = g \otimes g$ và $g(e) = 1$, và $f$ là [[primitive-element-of-a-coalgebra|phần tử nguyên thủy]] nếu $\Delta(f) = f \otimes 1 + 1 \otimes f$. Theo @ex:agsc-artin-schreier, đại số của nhóm hằng $\mathbb{Z}/p$ cũng là $k[x]/(x^p - x)$ với $x$ nguyên thủy.

::: proposition prop:agsc-order-p (Ba nhóm cấp p) {lean="none: Mathlib has no group schemes of order p"}
Cho $\operatorname{char} k = p > 0$. Các nhóm $\mu_p$, $\alpha_p$ và $\mathbb{Z}/p$ có cấp $p$, và các đại số của chúng có các bất biến sau.

| $G$ | $\mathcal{O}(G)$ rút gọn | số phần tử kiểu nhóm | số chiều của không gian các phần tử nguyên thủy | $\lvert G(k) \rvert$ | $\dim \operatorname{Lie}(G)$ |
| --- | --- | --- | --- | --- | --- |
| $\mu_p$ | không | $p$ | $0$ | $1$ | $1$ |
| $\alpha_p$ | không | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{Z}/p$ | có | $1$ | $1$ | $p$ | $0$ |

Vậy không có hai nhóm nào trong ba nhóm này đẳng cấu với nhau.
:::

*Kế hoạch chứng minh.* Ta so sánh các hệ số trong cơ sở $x^i \otimes x^j$, và với $\mathbb{Z}/p$ ta dùng các hàm trên $\mathbb{Z}/p$.

::: proof
*Nhóm $\mu_p$.* Ở đây $A = k[x]/(x^p - 1)$, $\Delta(x^i) = x^i \otimes x^i$, và $x - 1 \neq 0$ với $(x - 1)^p = 0$. Các phần tử $x^i$ với $0 \leq i < p$, gồm $p$ phần tử, đều là phần tử kiểu nhóm. Theo @prop:hpfm-grouplike, các phần tử kiểu nhóm độc lập tuyến tính, nên không có phần tử kiểu nhóm nào khác. Nếu $f = \sum c_i x^i$ là nguyên thủy, thì các hệ số của $x^i \otimes x^i$ với $i \geq 1$ và của $1 \otimes 1$ cho $c_i = 0$ và $c_0 = 2c_0$, nên $f = 0$. Một điểm là một $r \in k$ với $(r - 1)^p = 0$, nên $r = 1$. Một phép suy dẫn vào $k_e$ được xác định bởi $c = D(x)$, và mỗi $c$ đều đạt được, vì $D(x^p - 1) = pc = 0$.

*Nhóm $\alpha_p$.* Ở đây $A = k[x]/(x^p)$, $x$ là một phần tử lũy linh khác không, và $\Delta(x^i) = \sum_j \binom{i}{j} x^j \otimes x^{i - j}$. Cho $g = \sum c_i x^i$ là phần tử kiểu nhóm. Khi đó $c_0 = g(e) = 1$. Với $1 \leq i \leq p - 1$, hệ số của $x \otimes x^{i - 1}$ cho $i c_i = c_1 c_{i - 1}$, nên $c_i = c_1^i / i!$. Với $x \otimes x^{p - 1}$, hệ số đó cho $0 = c_1 c_{p - 1} = c_1^p / (p - 1)!$, vì $x^p = 0$. Vậy $c_1 = 0$ và $g = 1$. Nếu $f = \sum c_i x^i$ là nguyên thủy, thì hệ số của $1 \otimes 1$ cho $c_0 = 0$, và hệ số của $x \otimes x^{i - 1}$ cho $i c_i = 0$ với $2 \leq i \leq p - 1$. Vậy các phần tử nguyên thủy tạo thành đường thẳng $kx$. Điểm duy nhất là $0$, và mỗi $D(x) = c$ đều đạt được, vì $D(x^p) = 0$.

*Nhóm $\mathbb{Z}/p$.* Ở đây $A = k^{\Gamma}$ với $\Gamma = \mathbb{Z}/p$, một tích của các trường, nên $A$ rút gọn. Vì $\Delta(f)(a, b) = f(a + b)$ và $f(e) = f(0)$, các phần tử kiểu nhóm là các đồng cấu $g \colon \Gamma \to k^\times$. Khi đó $u = g(1)$ có $(u - 1)^p = u^p - 1 = 0$, nên $g = 1$. Các phần tử nguyên thủy là các đồng cấu $\Gamma \to k$; vì $p = 0$ trong $k$, mỗi giá trị $f(1)$ đều đạt được, và các phần tử này tạo thành một đường thẳng. Các điểm là $p$ phép lấy giá trị. Trong dạng $k[x]/(x^p - x)$, một phép suy dẫn vào $k_e$ có $0 = D(x^p - x) = -D(x)$, nên $\operatorname{Lie}(\mathbb{Z}/p) = 0$.

Một đẳng cấu lược đồ nhóm là một đẳng cấu đại số Hopf theo phần 3 của @thm:tnag-hopf, nên đẳng cấu đó giữ nguyên giá trị ở mỗi cột. Các hàng khác nhau.
:::

Đối ngẫu $A^*$ của @thm:hpfm-dual có đơn vị $e$ và đối đơn vị $\lambda \mapsto \lambda(1)$.

::: lemma lem:agsc-dual-points (Điểm và đại số Lie trong đối ngẫu) {lean="none: Mathlib has no duals of finite group schemes"}
Cho $G$ là một lược đồ nhóm hữu hạn với $A = \mathcal{O}(G)$. Khi đó $G(k)$ là tập các phần tử kiểu nhóm của $A^*$, và $\operatorname{Der}_k(A, k_e)$ là không gian các phần tử nguyên thủy của $A^*$.
:::

::: proof
Vì $A$ hữu hạn chiều, $(A \otimes A)^* = A^* \otimes A^*$. Cho $\lambda \in A^*$. Theo @eq:hpfm-dual, $\Delta(\lambda)(a \otimes b) = \lambda(ab)$. Vậy $\Delta(\lambda) = \lambda \otimes \lambda$ nói rằng $\lambda$ có tính nhân, và điều kiện đối đơn vị nói rằng $\lambda(1) = 1$: các phần tử kiểu nhóm là các đồng cấu $A \to k$. Theo cùng cách, $(\lambda \otimes e + e \otimes \lambda)(a \otimes b) = \lambda(a)b(e) + a(e)\lambda(b)$, nên $\lambda$ nguyên thủy khi và chỉ khi ánh xạ này là một phép suy dẫn vào $k_e$.
:::

Milne chứng minh, với $A$ đối giao hoán, rằng một phép suy dẫn là nguyên thủy trong đối ngẫu [@milne2015a, Lemma 13.35]; chiều ngược lại là phép tính ở trên.

## Đối ngẫu Cartier

Một lược đồ nhóm $G$ là giao hoán nếu mỗi $G(R)$ giao hoán, tức là nếu $\tau \circ \Delta = \Delta$ với $\tau(a \otimes b) = b \otimes a$. Để thấy điều này, hãy để ý rằng $gh = [g, h] \circ \Delta$ và $hg = [g, h] \circ \tau \circ \Delta$ theo @eq:tnag-group-law, và khi $g, h$ là hai phép nhúng của $A$ vào $A \otimes A$ thì $[g, h]$ là ánh xạ đồng nhất.

::: definition def:agsc-cartier-dual (Đối ngẫu Cartier) {lean="none: Mathlib has no Cartier dual"}
Cho $G$ là một lược đồ nhóm giao hoán hữu hạn với $A = \mathcal{O}(G)$. Theo @thm:hpfm-dual, $A^*$ là một đại số Hopf. Đại số này giao hoán, vì $\Delta$ đối giao hoán, và phép đối nhân của nó đối giao hoán, vì $A$ giao hoán. **Đối ngẫu Cartier** $G^D$ là lược đồ nhóm giao hoán hữu hạn với $\mathcal{O}(G^D) = A^*$.
:::

Với một nhóm giao hoán hữu hạn $G$, các phần tử kiểu nhóm và các phần tử nguyên thủy của $\mathcal{O}(G)$ là các điểm và đại số Lie của $G^D$, vì $\mathcal{O}(G)^{**} = \mathcal{O}(G)$.

::: proposition prop:agsc-cartier-duality (Đối ngẫu Cartier) {lean="none: Mathlib has no Cartier dual"}
Cho $G$ là một lược đồ nhóm giao hoán hữu hạn.

1. $G^D$ có cùng cấp với $G$, và $(G^D)^D \cong G$. Các nhóm đẳng cấu có các đối ngẫu đẳng cấu.
2. Với mọi $n \geq 1$, $(\mathbb{Z}/n)^D \cong \mu_n$ và $\mu_n^D \cong \mathbb{Z}/n$.
3. Nếu $\operatorname{char} k = p > 0$, thì $\alpha_p^D \cong \alpha_p$.
:::

::: proof
1. $\dim A^* = \dim A$. Theo @thm:hpfm-dual, phép lấy giá trị $A \to A^{**}$ là một đẳng cấu đại số Hopf, nên $(G^D)^D \cong G$ theo phần 3 của @thm:tnag-hopf. Chuyển vị của một đẳng cấu đại số Hopf cũng là một đẳng cấu đại số Hopf, vì các ánh xạ của các đối ngẫu là các chuyển vị.

2. Cho $A = k^{\Gamma}$ với $\Gamma = \mathbb{Z}/n$, và cho $\hat{e}_a \in A^*$ là phép lấy giá trị tại $a$, tức là cơ sở đối ngẫu với $(e_a)$. Theo @eq:hpfm-dual và $\Delta(f)(a, b) = f(a + b)$,
$$ (\hat{e}_a \hat{e}_b)(f) = f(a + b) , \qquad \Delta(\hat{e}_a)(f \otimes f') = f(a) f'(a) , \qquad S(\hat{e}_a)(f) = f(-a) . $$
Vậy $\hat{e}_a \hat{e}_b = \hat{e}_{a + b}$, $\Delta(\hat{e}_a) = \hat{e}_a \otimes \hat{e}_a$, $\hat{e}_a(1) = 1$ và $S(\hat{e}_a) = \hat{e}_{-a}$, và đơn vị là đối đơn vị $\hat{e}_0$. Đặt $u = \hat{e}_1$. Khi đó $u^n = \hat{e}_0 = 1$, nên $x \mapsto u$ cho một ánh xạ đại số $k[x]/(x^n - 1) \to A^*$. Ánh xạ này gửi cơ sở $x^a$ đến cơ sở $\hat{e}_a$, và tương thích với $\Delta$, đối đơn vị và $S$ trên $x$ theo mục 4 của @prop:agsc-examples. Cả hai vế của mỗi điều kiện đều là các ánh xạ đại số, nên ánh xạ này là một đẳng cấu đại số Hopf. Vậy $(\mathbb{Z}/n)^D \cong \mu_n$, và theo phần 1, $\mu_n^D \cong \mathbb{Z}/n$.

3. Cho $A = k[x]/(x^p)$ và cho $(\xi_i)$ là cơ sở của $A^*$ đối ngẫu với $(x^i)$. Khi đó $(\xi_i \xi_j)(x^m) = (\xi_i \otimes \xi_j)\big(\sum_l \binom{m}{l} x^l \otimes x^{m - l}\big)$ bằng $\binom{i + j}{i}$ với $m = i + j$ và bằng $0$ trong trường hợp còn lại. Vậy $\xi_i \xi_j = \binom{i + j}{i} \xi_{i + j}$ nếu $i + j < p$, và $\xi_i \xi_j = 0$ nếu $i + j \geq p$. Đặt $y = \xi_1$. Bằng quy nạp $y^i = i! \, \xi_i$ với $i < p$, và $y^p = (p - 1)! \, \xi_1 \xi_{p - 1} = 0$. Tiếp theo, $\Delta(y)(x^a \otimes x^b) = y(x^{a + b})$ bằng $1$ với $a + b = 1$ và bằng $0$ trong trường hợp còn lại, nên $\Delta(y) = y \otimes 1 + 1 \otimes y$, với đơn vị $\xi_0$. Ngoài ra $y(1) = 0$, và $S(y)(x^m) = y((-x)^m)$ cho $S(y) = -y$. Vậy $x \mapsto y$ cho một ánh xạ đại số $k[x]/(x^p) \to A^*$ gửi $x^i$ đến $i! \, \xi_i$, nên ánh xạ này là song ánh. Ánh xạ này tương thích với $\Delta$, đối đơn vị và $S$ trên $x$ theo mục 8 của @prop:agsc-examples, và như trong phần 2, ánh xạ này là một đẳng cấu đại số Hopf.
:::

Phần 3 là [@milne2015a, Example 13.32]. Trên một trường đóng đại số có đặc số $p$, mỗi nhóm cấp $p$ là $\mathbb{Z}/p$, $\mu_p$ hoặc $\alpha_p$; trong các đặc số khác, nhóm đó là $\mathbb{Z}/p$ [@milne2015a, Proposition 13.36]. Xem @fig:agsc-order-p.

::: figure fig:agsc-order-p {fig=a11-agsc-order-p width=0.95}
Ba nhóm cấp $p$ trên một trường đóng đại số có đặc số $p$, cùng với các đại số của chúng. Đối ngẫu Cartier hoán đổi $\mu_p$ và $\mathbb{Z}/p$ và gửi $\alpha_p$ đến chính nó.
:::

## Tính các đối ngẫu

Gói `examples/A11/hopf` lưu một đại số Hopf hữu hạn bằng các hằng số cấu trúc, với chuyển vị làm đối ngẫu. Với $p = 2, 3, 5$, các phép kiểm thử của gói tìm được bảng của @prop:agsc-order-p và kiểm tra các đẳng cấu của @prop:agsc-cartier-duality.

::: check chk:agsc-finite
1. Dùng @prop:agsc-frobenius-lie để chứng minh rằng $\operatorname{Lie}(\mu_{p^r}) = \operatorname{Lie}(\mathbb{G}_m)$, và tìm số chiều của đại số Lie này.
2. Bạn có thể tính bất biến nào trong @prop:agsc-order-p từ đại số $\mathcal{O}(G)$ mà không cần phép đối nhân của nó?
3. Tìm các phần tử kiểu nhóm của $\mathcal{O}(\alpha_p)^*$ và của $\mathcal{O}(\mu_p)^*$, và so sánh với $\alpha_p(k)$ và $\mu_p(k)$.
:::
