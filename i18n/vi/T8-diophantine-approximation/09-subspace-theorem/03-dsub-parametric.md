---
title: "Dạng tham số"
source: content/T8-diophantine-approximation/09-subspace-theorem/03-dsub-parametric.md
source_hash: "3ff1a8ed"
translator: agent
reviewed_by: ""
---

Chứng minh xét một họ vật lồi với một tham số $Q$, và các cực tiểu liên tiếp của chúng đối với $\mathbb{Z}^n$ (@def:dgeo-successive-minima). Trong mục này, $L_1, \dots, L_n$ là các dạng thực độc lập với $n$ biến, $M$ là ma trận các hệ số của chúng, tức là $L(x) = Mx$, và $D = \det M$.

## Các vật lồi

::: definition def:dsub-parametric-body (Vật lồi có tham số) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $c = (c_1, \dots, c_n) \in \mathbb{R}^n$ với $c_1 + \dots + c_n = 0$, và cho $Q \geq 1$. *Vật lồi có tham số* (parametric body) là
$$ \Pi_c(Q) = \{x \in \mathbb{R}^n : \lvert L_i(x)\rvert \leq Q^{c_i} \text{ với } i = 1, \dots, n\} . $$
Các cực tiểu $\lambda_i(Q) = \lambda_i(\Pi_c(Q), \mathbb{Z}^n)$ của nó là *các cực tiểu liên tiếp tại $Q$*.
:::

Vật này là ảnh của một hộp qua $M^{-1}$, nên nó là một hình hộp. Chuẩn của nó là $\lvert x\rvert_{\Pi_c(Q)} = \max_i\lvert L_i(x)\rvert Q^{-c_i}$, và thể tích của nó là $2^n\prod_iQ^{c_i}/\lvert D\rvert = 2^n/\lvert D\rvert$ với mọi $Q$. Phần 1 của @thm:dgeo-second-theorem và @cor:dgeo-second-general cho
$$ \frac{\lvert D\rvert}{n!} \leq \lambda_1(Q)\cdots\lambda_n(Q) \leq \frac{C_n}{2^n}\,\lvert D\rvert . $$ {#eq:dsub-product}
Với $n = 3$, hai hằng số là $\frac16$ và $C_3/8 = 9.923\ldots$. Một điểm $x$ với $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$ thỏa mãn $\lvert L_1(x)\cdots L_n(x)\rvert \leq Q^{-n\delta}$.

@fig:dsub-body cho thấy các vật lồi với $n = 2$, các dạng $x_1$ và $\sqrt2\,x_1 - x_2$, và $c = (1, -1)$.

::: figure fig:dsub-body {fig=t8-dsub-body width=0.9}
Các hình bình hành $\lvert x_1\rvert \leq Q$, $\lvert\sqrt2\,x_1 - x_2\rvert \leq 1/Q$ với $Q = 3, 8, 20$, vẽ theo các tọa độ $x_1/Q$ và $Q(\sqrt2\,x_1 - x_2)$, trong đó mỗi hình là hình vuông $\lvert u\rvert \leq 1$. Các điểm $(2, 3)$, $(5, 7)$ và $(12, 17)$ đạt các cực tiểu thứ nhất $\frac23$, $\frac58$ và $\frac35$.
:::

::: example ex:dsub-minima (Các cực tiểu của một vật lồi trong không gian)
Lấy các dạng $x_0$, $\sqrt2\,x_0 - x_1$, $\sqrt3\,x_0 - x_2$ và $c = (1, -\frac12, -\frac12)$. Ở đây $\lvert D\rvert = 1$. Vật lồi là $\lvert q\rvert \leq Q$, $\lvert q\sqrt2 - p_1\rvert \leq Q^{-1/2}$, $\lvert q\sqrt3 - p_2\rvert \leq Q^{-1/2}$, như trong định lý Dirichlet cho hai số. Một chương trình tìm được các cực tiểu và các vectơ đạt chúng.

| $Q$ | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ | tích |
| --- | --- | --- | --- | --- |
| $10$ | $0.7$ tại $(7, 10, 12)$ | $0.7672\ldots$ tại $(3, 4, 5)$ | $0.9920\ldots$ tại $(8, 11, 14)$ | $0.5328\ldots$ |
| $100$ | $0.41$ tại $(41, 58, 71)$ | $0.9618\ldots$ tại $(75, 106, 130)$ | $1.1269\ldots$ tại $(22, 31, 38)$ | $0.4444\ldots$ |
| $1000$ | $0.5453\ldots$ tại $(41, 58, 71)$ | $0.8150\ldots$ tại $(280, 396, 485)$ | $1.142$ tại $(1142, 1615, 1978)$ | $0.5075\ldots$ |

Mọi tích nằm giữa $\frac16$ và $9.92$, như @eq:dsub-product đã nói.
:::

Với một vectơ $x$, hàm $t \mapsto \log\lvert x\rvert_{\Pi_c(e^t)} = \max_i(\log\lvert L_i(x)\rvert - c_it)$ là giá trị lớn nhất của các hàm bậc nhất. Vậy $\log\lambda_i(e^t)$ là một đường gấp khúc theo $t$, và theo @eq:dsub-product, tổng của $n$ đường gấp khúc này bị chặn. @fig:dsub-minima-graph cho thấy chúng với @ex:dsub-minima.

::: figure fig:dsub-minima-graph {fig=t8-dsub-minima-graph width=0.95}
Các số $\log\lambda_1(Q)$, $\log\lambda_2(Q)$ và $\log\lambda_3(Q)$ của vật lồi trong @ex:dsub-minima, theo $\log Q$ với $1 \leq Q \leq 10^4$. Mỗi đồ thị là một đường gấp khúc. Tổng của chúng, vẽ nét đứt, luôn nằm giữa $\log\frac16$ và $\log 9.92$.
:::

Ta sẽ cần đến vật đối cực trong @sec:dsub-three. Gọi $L^*_i(y) = (M^{-\mathsf T}y)_i$ là *các dạng đối ngẫu*, khi đó $y \cdot x = \sum_iL^*_i(y)L_i(x)$. Theo phần 2 của @prop:dgeo-polar, vật đối cực của $\Pi_c(Q)$ là $M^{\mathsf T}$ nhân với vật đối cực của hộp $\lvert u_i\rvert \leq Q^{c_i}$. Theo phần 4, nó nằm giữa $\frac1n\Pi^\dagger$ và $\Pi^\dagger$, trong đó $\Pi^\dagger$ là vật lồi có tham số của các dạng $L^*_i$ với các số mũ $-c$. Dàn đối ngẫu của $\mathbb{Z}^n$ là $\mathbb{Z}^n$. Gọi $\mu_i(Q)$ là các cực tiểu của $\Pi^\dagger$. Khi đó $\mu_i \leq \lambda_i^* \leq n\mu_i$, và @thm:dgeo-dual-minima cho
$$ \frac1n \leq \lambda_i(Q)\,\mu_{n+1-i}(Q) \leq c(n) , \qquad c(3) = 10.94\ldots . $$ {#eq:dsub-dual-minima}

## Định lý dạng tham số

::: theorem thm:dsub-parametric (Định lý không gian con dạng tham số) {lean="none: rests on the subspace theorem, which is not in Mathlib"}
Cho $L_1, \dots, L_n$ là các dạng độc lập với hệ số đại số thực, cho $c \in \mathbb{R}^n$ với $\sum c_i = 0$, và cho $\delta > 0$. Có hữu hạn không gian con thực sự của $\mathbb{Q}^n$ chứa mọi $x \in \mathbb{Z}^n$, $x \neq 0$, với $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$ với một $Q \geq 1$ nào đó.
:::

Đây là **định lý không gian con dạng tham số** (parametric subspace theorem). Nó suy ra từ @thm:dsub-subspace, vì $\lvert x\rvert \leq AQ^{\max c_i}$ với một hằng số $A$. Chứng minh với $n = 3$ đi theo chiều ngược lại.

::: proposition prop:dsub-reduction (Từ định lý dạng tham số đến định lý) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $L_1, \dots, L_n$ là các dạng độc lập với hệ số đại số thực. Nếu @thm:dsub-parametric đúng cho chúng, với mỗi $c$ và mỗi $\delta > 0$, thì @thm:dsub-subspace đúng cho chúng.
:::

::: proof
Cho $x \neq 0$ thỏa mãn @eq:dsub-subspace. Gọi $K$ là trường sinh bởi các hệ số, $d = [K : \mathbb{Q}]$, và cho $b \geq 1$ là một số nguyên sao cho $b$ nhân với mỗi hệ số là một số nguyên đại số.

*Các điểm có một $L_i(x) = 0$ nào đó.* Các điểm nguyên của siêu phẳng thực $L_i = 0$ sinh ra một không gian con $V_i$ của $\mathbb{Q}^n$. Nó là không gian con thực sự, vì $V_i \otimes \mathbb{R}$ nằm trong siêu phẳng. Như vậy ta được $n$ không gian con.

*Độ lớn của các dạng.* Cho $L_i(x) \neq 0$ với mọi $i$. Số $L_i(x) \in K$ có một mẫu số là ước của $b$, và các liên hợp của nó không quá $B\lvert x\rvert$, trong đó $B$ là $n$ lần liên hợp lớn nhất của một hệ số. Bất đẳng thức Liouville (@lem:dgsc-liouville) cho $\lvert L_i(x)\rvert \geq b^{-d}(B\lvert x\rvert)^{-(d-1)}$. Vậy với $\lvert x\rvert \geq Q_0$, trong đó $Q_0 \geq 2$ chỉ phụ thuộc vào các dạng,
$$ \lvert x\rvert^{-d} \leq \lvert L_i(x)\rvert \leq \lvert x\rvert^2 \qquad (i = 1, \dots, n) . $$
Chỉ có hữu hạn điểm với $\lvert x\rvert < Q_0$, và mỗi điểm nằm trên đường thẳng mà nó sinh ra.

*Các số mũ.* Cho $\lvert x\rvert \geq Q_0$, đặt $Q = \lvert x\rvert$ và $a_i = \log\lvert L_i(x)\rvert/\log Q$, nên $a_i \in [-d, 2]$. Theo @eq:dsub-subspace, $s = a_1 + \dots + a_n < -\delta$. Đặt $c_i = a_i - s/n$. Khi đó $\sum c_i = 0$, và
$$ \lvert L_i(x)\rvert = Q^{c_i + s/n} < Q^{c_i - \delta/n} . $$
Vậy $x$ thuộc $Q^{-\delta/n}\Pi_c(Q)$.

*Tính compact.* Các số mũ $c$ nằm trong tập compact $H = \{c : \sum c_i = 0, \lvert c_i\rvert \leq d + 2\}$. Phủ $H$ bằng hữu hạn hình cầu $\lvert c - c'\rvert \leq \delta/(2n)$ theo chuẩn sup, với các tâm $c' \in H$. Nếu $c$ nằm trong hình cầu quanh $c'$, thì $\lvert L_i(x)\rvert < Q^{c'_i - \delta/(2n)}$, nên $x$ thuộc $Q^{-\delta/(2n)}\Pi_{c'}(Q)$. Với mỗi tâm $c'$ trong hữu hạn tâm này, @thm:dsub-parametric với $\frac{\delta}{2n}$ cho hữu hạn không gian con.
:::

Với $R > 0$, ta có $\Pi_c(Q) = \Pi_{c/R}(Q^R)$ và $Q^{-\delta} = (Q^R)^{-\delta/R}$. Vậy @thm:dsub-parametric cho $c$ và $\delta$ chính là định lý đó cho $c/R$ và $\delta/R$, và ta có thể giả sử $\lvert c_i\rvert \leq 1$ với mọi $i$.

::: check chk:dsub-parametric
1. Tính thể tích của $\Pi_c(Q)$ trong @ex:dsub-minima từ ma trận của các dạng.
2. Trong chứng minh của @prop:dsub-reduction, vì sao các số mũ $a_i$ bị chặn dưới?
3. Hằng số nào thay cho $9.92$ trong @eq:dsub-product với $n = 2$?
:::
