---
title: "Nguyên lý chuyển"
source: content/T8-diophantine-approximation/01-dirichlet/06-dgeo-transference.md
source_hash: "f286eb36"
translator: agent
reviewed_by: ""
---

Với $\alpha \in \mathbb{R}^n$, ta có thể tìm một mẫu số tốt, hoặc tìm một giá trị nhỏ của $a \cdot \alpha - r$. Các dàn của hai bài toán này đối ngẫu với nhau. Vì vậy một kết quả về bài toán này cho một kết quả về bài toán kia.

## Vật đối cực và dàn đối ngẫu

::: definition def:dgeo-polar (Vật đối cực) {lean="none: Mathlib has polar sets, but not as convex bodies"}
**Vật đối cực** (polar body) của một vật lồi $K$ trong $\mathbb{R}^n$ là $K^* = \{ y \in \mathbb{R}^n : x \cdot y \leq 1 \text{ với mọi } x \in K \}$.
:::

::: proposition prop:dgeo-polar (Các quy tắc cho vật đối cực) {lean="none: Mathlib has polar sets, but not as convex bodies"}
Cho $K$ là một vật lồi trong $\mathbb{R}^n$.

1. Tập $K^*$ là một vật lồi, và $|x \cdot y| \leq |x|_K|y|_{K^*}$ với mọi $x, y \in \mathbb{R}^n$.
2. Nếu $K \subseteq K'$ thì $K'^* \subseteq K^*$. Với một ma trận khả nghịch $S$, ta có $(SK)^* = (S^{\mathsf T})^{-1}K^*$.
3. Vật đối cực của hình cầu đơn vị là hình cầu đơn vị.
4. Cho $K$ là hộp $|x_i| \leq c_i$, và cho $K'$ là hộp $|y_i| \leq \frac1{c_i}$, với $i = 1, \dots, n$. Khi đó $\frac1nK' \subseteq K^* \subseteq K'$.
:::

::: proof
1. Tập $K^*$ đóng và lồi, và nó đối xứng vì $K$ đối xứng. Nếu $K$ nằm giữa hai hình cầu bán kính $r$ và $R$, thì $K^*$ nằm giữa hai hình cầu bán kính $\frac1R$ và $\frac1r$. Bất đẳng thức đúng vì $\pm u \cdot v \leq 1$ với $u \in K$ và $v \in K^*$.
2. Khẳng định thứ nhất suy ra từ định nghĩa. Vì $Sx \cdot y = x \cdot S^{\mathsf T}y$, một điểm $y$ thuộc $(SK)^*$ khi và chỉ khi $S^{\mathsf T}y \in K^*$.
3. Đây là bất đẳng thức Cauchy và Schwarz, với $x = y$ cho chiều ngược lại.
4. Giá trị lớn nhất của $x \cdot y$ trên hộp là $\sum c_i|y_i|$. Nó không quá $1$ nếu mọi $c_i|y_i| \leq \frac1n$, và nó lớn hơn $1$ nếu có một $c_i|y_i| > 1$.
:::

*Dàn đối ngẫu* của $\Lambda$ là $\Lambda^* = \{ y \in \mathbb{R}^n : x \cdot y \in \mathbb{Z} \text{ với mọi } x \in \Lambda \}$. Nếu $\Lambda = B\mathbb{Z}^n$ thì $y \in \Lambda^*$ có nghĩa là $B^{\mathsf T}y \in \mathbb{Z}^n$. Vậy
$$ \Lambda^* = (B^{\mathsf T})^{-1}\mathbb{Z}^n , \qquad \operatorname{covol}(\Lambda)\operatorname{covol}(\Lambda^*) = 1 . $$ {#eq:dgeo-dual-lattice}
@fig:dgeo-polar cho thấy một vật lồi và một dàn, cùng với vật đối cực và dàn đối ngẫu của chúng.

::: figure fig:dgeo-polar {fig=t8-dgeo-polar width=0.98}
Bên trái: một hình elip $K$ và một dàn $\Lambda$ với các vectơ $v_1, v_2$ đạt các cực tiểu. Bên phải: hình elip đối cực $K^*$ và dàn đối ngẫu $\Lambda^*$ với $w_1, w_2$. Ở đây $v_1 \cdot w_1 = 0$, còn $v_1 \cdot w_2$ và $v_2 \cdot w_1$ bằng $\pm1$.
:::

::: theorem thm:dgeo-dual-minima (Các cực tiểu của dàn đối ngẫu) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $K$ là một vật lồi và $\Lambda$ là một dàn trong $\mathbb{R}^n$. Đặt $\lambda_i = \lambda_i(K, \Lambda)$ và $\lambda_i^* = \lambda_i(K^*, \Lambda^*)$. Với $i = 1, \dots, n$, ta có
$$ 1 \leq \lambda_i\,\lambda_{n+1-i}^* \leq c(n) , \qquad c(n) = \frac{n4^n}{V_n^2} . $$
Nếu $K$ là một ellipsoid thì có thể thay $c(n)$ bằng $4^n/V_n^2$.
:::

::: proof
*Cận dưới.* Cho $v_1, \dots, v_n$ đạt các cực tiểu của $K, \Lambda$, và cho $w_1, \dots, w_n$ đạt các cực tiểu của $K^*, \Lambda^*$. Không gian sinh bởi $v_1, \dots, v_i$ có số chiều $i$, và không gian sinh bởi $w_1, \dots, w_{n+1-i}$ có số chiều $n + 1 - i$. Tổng hai số chiều lớn hơn $n$, nên hai không gian này không trực giao với nhau. Có $j \leq i$ và $k \leq n + 1 - i$ với $v_j \cdot w_k \neq 0$. Số này là một số nguyên, nên $1 \leq |v_j \cdot w_k| \leq \lambda_j\,\lambda_k^* \leq \lambda_i\,\lambda_{n+1-i}^*$.

*Cận trên cho một ellipsoid.* Cho $K = SB$ với hình cầu đơn vị $B$. Khi đó $K^* = (S^{\mathsf T})^{-1}B$, nên $\operatorname{vol} K\operatorname{vol} K^* = V_n^2$. Ta nhân hai bất đẳng thức mà phần 2 của @thm:dgeo-second-theorem cho hai cặp này, rồi dùng @eq:dgeo-dual-lattice. Tích của mọi $\lambda_i\,\lambda_{n+1-i}^*$ không quá $4^n/V_n^2$. Cả $n$ thừa số đều ít nhất là $1$, nên mỗi thừa số cũng có cận đó.

*Cận trên cho mọi vật lồi.* Lấy ellipsoid $E \subseteq K \subseteq nE$ của @lem:dgeo-octahedron. Khi đó $\lambda_i(K, \Lambda) \leq \lambda_i(E, \Lambda)$. Ta cũng có $K^* \supseteq (nE)^* = \frac1nE^*$, nên $\lambda_j(K^*, \Lambda^*) \leq n\lambda_j(E^*, \Lambda^*)$. Tích không quá $n \cdot 4^n/V_n^2$.
:::

Ở đây $c(1) = 1$, $c(2) = 3.24\ldots$ và $c(3) = 10.9\ldots$. Vậy $\lambda_n$ lớn khi và chỉ khi $\lambda_1^*$ nhỏ.

## Các bất đẳng thức Khinchin

Đặt $N = n + 1$. Dàn cho một mẫu số và dàn đối ngẫu của nó là
$$ \Lambda = \{ (q, q\alpha - p) : q \in \mathbb{Z}, p \in \mathbb{Z}^n \} , \qquad \Lambda^* = \{ (r - a \cdot \alpha, a) : r \in \mathbb{Z}, a \in \mathbb{Z}^n \} . $$ {#eq:dgeo-two-lattices}
Thật vậy, $(q, q\alpha - p) \cdot (y_0, y) = q(y_0 + \alpha \cdot y) - p \cdot y$. Đây là một số nguyên với mọi $q$ và $p$ khi và chỉ khi $y = a \in \mathbb{Z}^n$ và $y_0 + \alpha \cdot a \in \mathbb{Z}$.

::: theorem thm:dgeo-khinchin-transference (Nguyên lý chuyển của Khinchin) {lean="none: Mathlib has neither the exponents nor the successive minima"}
Cho $\alpha \in \mathbb{R}^n$ có các số mũ $\omega = \omega(\alpha)$ và $\lambda = \lambda(\alpha)$. Khi đó
$$ \frac{\omega}{(n - 1)\omega + n} \leq \lambda \leq \frac{\omega - n + 1}{n} . $$ {#eq:dgeo-khinchin}
Với $\omega = \infty$, vế trái có nghĩa là $\frac1{n-1}$ nếu $n \geq 2$ và là $\infty$ nếu $n = 1$, còn vế phải có nghĩa là $\infty$.
:::

Đây là **nguyên lý chuyển của Khinchin** (Khinchin's transference principle) [@khinchin1926b]. Với $\omega = n$, cả hai vế bằng $\frac1n$. Nếu $1, \alpha_1, \dots, \alpha_n$ phụ thuộc tuyến tính thì $\omega = \infty$, và với $n \geq 2$ nội dung của định lý là $\lambda \geq \frac1{n-1}$.

Hai nửa có cùng một ý tưởng. Một phép xấp xỉ tốt là một vectơ ngắn trong một dàn, nên cực tiểu cuối cùng của dàn kia lớn. Theo định lý Minkowski thứ hai, cực tiểu thứ nhất của dàn kia khi đó nhỏ.

::: proof
Cho $K$ là hộp $|x_0| \leq X$, $|x_i| \leq Y$ với $i = 1, \dots, n$. Thể tích của nó là $2^NXY^n$. Ở đây $C$ là một số dương chỉ phụ thuộc vào $n$, $w$ và $l$, và nó có thể thay đổi từ dòng này sang dòng khác. Cả hai dàn có đối thể tích $1$.

*Bất đẳng thức bên trái.* Cho $0 < w < \omega$. Có vô hạn $a \neq 0$ trong $\mathbb{Z}^n$ sao cho $|r - a \cdot \alpha| \leq A^{-w}$ với một số nguyên $r$, trong đó $A = |a|_\infty$. Với một $a$ như vậy, lấy $X = YA^{w+1}$. Vì $K^*$ chứa $\frac1N$ lần hộp $|y_0| \leq \frac1X$, $|y_i| \leq \frac1Y$, vectơ $(r - a \cdot \alpha, a)$ của $\Lambda^*$ cho $\lambda_1^* \leq N\max(XA^{-w}, YA) = NYA$. Vậy $\lambda_N \geq \frac1{NYA}$ theo @thm:dgeo-dual-minima. Cùng với @cor:dgeo-second-general, ta có
$$ \lambda_1^n \leq \lambda_1 \cdots \lambda_{N-1} \leq \frac{C}{XY^n\lambda_N} \leq \frac{C\,YA}{XY^n} = C\,A^{-w}Y^{-n} . $$
Chọn $Y = C^{1/n}A^{-w/n}$ với số $C$ cuối cùng này. Khi đó $\lambda_1 \leq 1$, và có $(q, p) \neq (0, 0)$ với $|q| \leq X = C\,A^{w+1-w/n}$ và $|q\alpha - p|_\infty \leq Y = C\,A^{-w/n}$. Với $A$ lớn, ta có $Y < 1$, nên $q \neq 0$. Ta có thể lấy $q > 0$. Thương của hai số mũ là $l(w) = \frac{w/n}{w + 1 - w/n} = \frac{w}{(n-1)w + n}$, nên $\max_i\lVert q\alpha_i \rVert \leq Cq^{-l(w)}$. Khi $A$ chạy tới $\infty$, các sai số dần tới $0$. Nếu có vô hạn $q$ xuất hiện thì $\lambda \geq l(w)$. Nếu không, có một $q$ có sai số $0$, nên $\alpha \in \mathbb{Q}^n$ và $\lambda = \infty$. Cho $w \to \omega$.

*Bất đẳng thức bên phải.* Ta có thể giả sử $\omega$ hữu hạn. Cho $0 < l < \lambda$. Có vô hạn $q \geq 1$ sao cho $|q\alpha - p|_\infty \leq q^{-l}$ với một $p$ nào đó. Với một $q$ như vậy, lấy $X = Yq^{1+l}$. Vectơ $(q, q\alpha - p)$ của $\Lambda$ cho $\lambda_1 \leq \max(q/X, q^{-l}/Y) = q^{-l}/Y$. Vậy $\lambda_N^* \geq Yq^l$. Vì $\operatorname{vol} K^* \geq C/(XY^n)$, các bước như trên cho $K^*$ và $\Lambda^*$ dẫn đến $(\lambda_1^*)^n \leq C\,XY^n/(Yq^l) = C\,q\,Y^n$. Chọn $Y$ với $C\,q\,Y^n = 1$. Khi đó $\lambda_1^* \leq 1$. Vì $K^*$ nằm trong hộp $|y_0| \leq \frac1X$, $|y_i| \leq \frac1Y$, có $(r, a) \neq (0, 0)$ với $|a|_\infty \leq \frac1Y = C\,q^{1/n}$ và $|r - a \cdot \alpha| \leq \frac1X = C\,q^{1/n - 1 - l}$. Với $q$ lớn, cận thứ hai nhỏ hơn $1$, nên $a \neq 0$. Cận đó là $C(q^{1/n})^{-(nl + n - 1)}$, nên $\lVert a \cdot \alpha \rVert \leq C|a|_\infty^{-(nl+n-1)}$. Vì $\omega$ hữu hạn, không có $a \neq 0$ nào có $\lVert a \cdot \alpha \rVert = 0$. Vậy có vô hạn $a$ xuất hiện khi $q$ chạy tới $\infty$, và $\omega \geq nl + n - 1$. Cho $l \to \lambda$.
:::

Với $n = 2$, các bất đẳng thức là $\frac{\omega}{\omega + 2} \leq \lambda \leq \frac{\omega - 1}2$. Cả hai đầu mút đều xảy ra với mọi $\omega \geq 2$ [@jarnik1936]. Trong @exr:dgeo-khinchin-ends, ta chứng minh một phần của điều này.

## Các hệ chuyển vị

::: corollary cor:dgeo-bad-transpose (Ma trận chuyển vị) {lean="none: Mathlib has no badly approximable matrices"}
Một ma trận thực $A$ xấp xỉ kém khi và chỉ khi $A^{\mathsf T}$ xấp xỉ kém.
:::

::: proof
Chỉ cần chứng minh một chiều. Cho $A$ có $n$ hàng và $m$ cột, đặt $N = m + n$, và cho $\delta$ như trong @lem:dgeo-bad-box. Với $T \geq 1$, cho $K_T$ là hộp $|x|_\infty \leq T^n$, $|y|_\infty \leq T^{-m}$ trong $\mathbb{R}^m \times \mathbb{R}^n$. Thể tích của nó là $2^N$. Bổ đề nói rằng $\lambda_1(K_T, \Lambda_A) \geq \delta$ với dàn của @eq:dgeo-lattice-of-system. Theo @cor:dgeo-second-general, $\lambda_N(K_T, \Lambda_A) \leq M$ với $M = C_N2^{-N}\delta^{1-N}$. Vậy cực tiểu thứ nhất của $K_T^*$ đối với $\Lambda_A^*$ ít nhất là $\frac1M$, theo @thm:dgeo-dual-minima. Cũng như trong @eq:dgeo-two-lattices, $\Lambda_A^* = \{ (r - A^{\mathsf T}s, s) : r \in \mathbb{Z}^m, s \in \mathbb{Z}^n \}$. Theo @prop:dgeo-polar, vật lồi $K_T^*$ chứa $\frac1NK'$, trong đó $K'$ là hộp $|x|_\infty \leq T^{-n}$, $|y|_\infty \leq T^m$. Vậy với $(r, s) \neq (0, 0)$, số lớn hơn trong hai số $T^{-m}|s|_\infty$ và $T^n|A^{\mathsf T}s - r|_\infty$ ít nhất là $\frac1{MN}$. Đây là điều kiện của @lem:dgeo-bad-box cho $A^{\mathsf T}$, ma trận có $m$ hàng và $n$ cột.
:::

Theo @thm:dgeo-perron, nếu $1, \alpha_1, \dots, \alpha_n$ là một cơ sở của một trường số thực, thì $\alpha$ là một vectơ xấp xỉ kém. Vậy với mọi $n$, số mũ $\frac1n$ là tốt nhất có thể. Với $\alpha = (\sqrt[3]2, \sqrt[3]4)$, giá trị nhỏ nhất của $\sqrt q\max_i\lVert q\alpha_i \rVert$ với $q < 3 \cdot 10^5$ là $0.295\ldots$, tại $q = 46$.

::: check chk:dgeo-transference
1. Tìm vật đối cực của hình elip $\frac{x^2}4 + y^2 \leq 1$.
2. Cho $\Lambda = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 1)$. Tìm một cơ sở của $\Lambda^*$ và đối thể tích của nó.
3. Với $n = 2$, từ $\omega(\alpha) = 3$ suy ra các cận nào cho $\lambda(\alpha)$?
:::
