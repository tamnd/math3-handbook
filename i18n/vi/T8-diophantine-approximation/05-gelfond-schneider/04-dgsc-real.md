---
title: "Trường hợp thực bằng một định thức"
source: content/T8-diophantine-approximation/05-gelfond-schneider/04-dgsc-real.md
source_hash: "607761e5"
translator: agent
reviewed_by: ""
---

Cho $\alpha > 0$ là một số đại số thực với $\alpha \neq 1$, và cho $\beta$ là một số đại số thực và vô tỉ. Trong mục này, $\alpha^\beta$ là số dương $e^{\beta\log\alpha}$. Ta chứng minh rằng nó siêu việt.

Giả sử $\gamma = \alpha^\beta$ là số đại số. Cho $T_0, T_1, S \geq 2$ là các số nguyên với $T_0T_1 = S^2$, và đặt $L = S^2$. Ta lấy $L$ hàm
$$ f_{ij}(x) = x^i\alpha^{jx} \qquad (0 \leq i < T_0, \ 0 \leq j < T_1) $$ {#eq:dgsc-functions}
và $L$ điểm $\xi = s + t\beta$ với $0 \leq s, t < S$. Các điểm này phân biệt. Nếu $s + t\beta = s' + t'\beta$ với $t \neq t'$, thì $\beta = (s' - s)/(t - t')$ là số hữu tỉ, và điều này sai. Nếu $t = t'$, thì $s = s'$. @fig:dgsc-points cho thấy các điểm. Mọi giá trị đều là số đại số:
$$ f_{ij}(s + t\beta) = (s + t\beta)^i\alpha^{js}\gamma^{jt} . $$ {#eq:dgsc-values}

::: figure fig:dgsc-points {fig=t8-dgsc-points width=0.9}
Có $16$ điểm $s + t\sqrt2$ với $0 \leq s, t \leq 3$. Mỗi hàng ứng với một giá trị của $t$. Trên đường thẳng ở dưới cùng, mọi điểm nằm chung với nhau, và không có hai điểm nào trùng nhau.
:::

Gọi $\Delta$ là định thức của ma trận cỡ $L \times L$ có các phần tử $f_{ij}(\xi)$. Một định thức gồm các giá trị của $L$ hàm tại $L$ điểm được gọi là một **định thức nội suy** (interpolation determinant). Kế hoạch có bốn bước.

1. Định thức $\Delta$ là một phần tử của một trường số.
2. Nó khác không, vì các hàm có ít không điểm thực chung.
3. Nó nhỏ, vì nó là giá trị tại $1$ của một hàm giải tích có không điểm cấp cao tại $0$.
4. Nó không nhỏ đến thế, theo bất đẳng thức Liouville.

Đây là phương pháp của Laurent [@laurent1994]. Các chứng minh cũ hơn lập một hàm phụ trợ bằng bổ đề Siegel. Ở đây không cần hàm nào như vậy.

## Khác không

Ta đếm các không điểm thực, tính cả bội. Một hàm có không điểm bội ít nhất $m$ tại $x$ nếu hàm đó và $m - 1$ đạo hàm đầu tiên của nó đều bằng không tại $x$.

::: lemma lem:dgsc-real-zeros (Có ít không điểm thực) {lean="none: Mathlib has Rolle's theorem but no count for exponential polynomials"}
Cho $w_1, \dots, w_k$ là các số thực phân biệt, và cho $P_1, \dots, P_k$ là các đa thức khác không với hệ số thực, $k \geq 1$. Đặt $D = \sum_j(1 + \deg P_j)$. Khi đó hàm
$$ F(x) = P_1(x)e^{w_1x} + \dots + P_k(x)e^{w_kx} $$
có nhiều nhất $D - 1$ không điểm thực, tính cả bội.
:::

::: proof
Ta quy nạp theo $D$. Nếu $D = 1$, thì $F(x) = ce^{w_1x}$ với $c \neq 0$, và không có không điểm nào. Cho $D \geq 2$. Thừa số $e^{-w_1x}$ không làm thay đổi các không điểm, cũng không làm thay đổi bội của chúng. Vậy ta có thể giả sử $w_1 = 0$, và khi đó các $w_j$ khác đều khác $0$. Ta có
$$ F'(x) = P_1'(x) + \sum_{j \geq 2}\bigl(P_j' + w_jP_j\bigr)(x)\,e^{w_jx} . $$
Với $j \geq 2$, đa thức $P_j' + w_jP_j$ có cùng bậc với $P_j$. Nếu $\deg P_1 \geq 1$, thì bậc của $P_1'$ giảm đi một. Nếu $P_1$ là hằng số, thì số hạng này mất đi, và $k \geq 2$. Trong cả hai trường hợp, $F'$ là một hàm cùng kiểu với $D - 1$ thay cho $D$. Vậy $F'$ có nhiều nhất $D - 2$ không điểm.

Giả sử $F$ có $D$ không điểm, tính cả bội. Khi đó có các điểm $x_1 < \dots < x_r$ và các số nguyên $m_i \geq 1$ có tổng $D$ sao cho $F$ có không điểm bội ít nhất $m_i$ tại $x_i$. Đạo hàm có không điểm bội ít nhất $m_i - 1$ tại $x_i$. Theo định lý Rolle (@thm:rolle), nó có thêm một không điểm trong mỗi khoảng của $r - 1$ khoảng giữa hai điểm liên tiếp. Điều này cho $\sum(m_i - 1) + (r - 1) = D - 1$ không điểm của $F'$, mâu thuẫn.
:::

Trong @fig:dgsc-real-zeros, các đa thức là $1$ và $-x^2$, nên $D = 1 + 3 = 4$ và có nhiều nhất ba không điểm thực. Chúng là $2$, $4$ và $-0.76666\ldots$, nên cận này được đạt tới. Với các không điểm phức, không có cận nào như vậy: $e^x - 1$ có các không điểm $2\pi ik$. Vì thế, phương pháp của mục này chỉ dành cho $\alpha$ và $\beta$ thực.

::: figure fig:dgsc-real-zeros {fig=t8-dgsc-real-zeros width=0.9}
Bên trái: $F(x) = 2^x - x^2$ với ba không điểm của nó. Bên phải: thương $1 - x^22^{-x}$ có cùng các không điểm. Đạo hàm của nó có một không điểm trong mỗi khoảng giữa hai không điểm liên tiếp, tại $0$ và tại $2/\log2 = 2.885\ldots$.
:::

::: lemma lem:dgsc-nonzero (Định thức khác không) {lean="none: a step of the proof on paper"}
Cho $\alpha > 0$ với $\alpha \neq 1$, đặt $L = T_0T_1$, và cho $\xi_1, \dots, \xi_L$ là các số thực phân biệt. Khi đó định thức nội suy của $L$ hàm @eq:dgsc-functions tại các điểm này khác không.
:::

::: proof
Nếu nó bằng không, thì các hàng phụ thuộc tuyến tính. Vậy có các số thực $c_{ij}$ không cùng bằng không sao cho $F(x) = \sum c_{ij}x^i\alpha^{jx}$ bằng không tại mọi $\xi_\mu$. Gộp các số hạng có cùng $j$. Ta được các đa thức bậc nhỏ hơn $T_0$ nhân với $e^{jx\log\alpha}$. Các số $j\log\alpha$ phân biệt, vì $\log\alpha \neq 0$. Có nhiều nhất $T_1$ đa thức khác không. Vậy $D \leq T_0T_1 = L$, và $F$ có nhiều nhất $L - 1$ không điểm thực. Nhưng nó có $L$ không điểm.
:::

## Nhỏ

::: lemma lem:dgsc-small (Một định thức nội suy thì nhỏ) {lean="none: a step of the proof on paper; the maximum principle is in Mathlib"}
Cho $f_1, \dots, f_L$ là các hàm nguyên, cho $\xi_1, \dots, \xi_L \in \mathbb{C}$, và cho $R \geq \max_\mu\lvert\xi_\mu\rvert$. Đặt $\Delta = \det\bigl(f_\nu(\xi_\mu)\bigr)$, và cho $E \geq 1$. Khi đó
$$ \lvert\Delta\rvert \leq E^{-L(L-1)/2}\,L!\,\prod_{\nu=1}^L\max_{\lvert z\rvert \leq ER}\lvert f_\nu(z)\rvert . $$ {#eq:dgsc-small}
:::

::: proof
Xét hàm nguyên một biến $\Psi(z) = \det\bigl(f_\nu(z\xi_\mu)\bigr)$. Khi đó $\Psi(1) = \Delta$.

*Không điểm tại $0$.* Viết $f_\nu(z) = \sum_na_{\nu n}z^n$. Hàng $\nu$ của ma trận là $\sum_na_{\nu n}z^n(\xi_1^n, \dots, \xi_L^n)$. Định thức tuyến tính theo từng hàng. Vậy hệ số của $z^m$ trong $\Psi$ là tổng của các số
$$ a_{1n_1}a_{2n_2} \cdots a_{Ln_L}\det\bigl(\xi_\mu^{n_\nu}\bigr) \qquad (n_1 + \dots + n_L = m) . $$
Nếu hai trong các $n_\nu$ bằng nhau, thì hai hàng của định thức này bằng nhau, và nó bằng không. Nếu chúng phân biệt, thì $m \geq 0 + 1 + \dots + (L-1) = L(L-1)/2$. Vậy $\Psi$ có tại $0$ một không điểm cấp ít nhất $L(L-1)/2$, hoặc nó bằng không khắp nơi.

*Nguyên lý môđun cực đại.* Ta có thể giả sử $\Psi \neq 0$. Theo @prop:cif-factor, $\Psi(z) = z^{L(L-1)/2}G(z)$ với một hàm nguyên $G$. Trên đĩa $\lvert z\rvert \leq E$, giá trị lớn nhất của $\lvert G\rvert$ nằm trên đường tròn (@cor:cif-maximum-boundary). Vậy
$$ \lvert\Delta\rvert = \lvert G(1)\rvert \leq \max_{\lvert z\rvert = E}\lvert G(z)\rvert = E^{-L(L-1)/2}\max_{\lvert z\rvert = E}\lvert\Psi(z)\rvert . $$
Định thức $\Psi(z)$ là một tổng của $L!$ tích, mỗi tích có một thừa số từ mỗi hàng (@thm:det-formula). Với $\lvert z\rvert = E$, thừa số từ hàng $\nu$ là một giá trị của $f_\nu$ tại một điểm có giá trị tuyệt đối không quá $ER$.
:::

::: example ex:dgsc-four-points (Bốn hàm và bốn điểm)
Cho $\alpha = 2$, $\beta = \sqrt2$ và $T_0 = T_1 = S = 2$. Các hàm là $1$, $x$, $2^x$, $x2^x$, và các điểm là $0$, $1$, $\sqrt2$, $1 + \sqrt2$. Định thức là $\Delta = 0.21512\ldots$. Nó khác không, như @lem:dgsc-nonzero đã nói. Cấp của không điểm của $\Psi$ tại $0$ ít nhất là $4 \cdot 3/2 = 6$. Vậy khi $z$ nhỏ, chia đôi $z$ phải làm cho $\Psi(z)$ giảm khoảng $2^6 = 64$ lần. Các giá trị là
$$ \Psi(\tfrac12) = 1.40461\ldots \cdot 10^{-3}, \quad \Psi(\tfrac14) = 1.43146\ldots \cdot 10^{-5}, \quad \Psi(\tfrac18) = 1.81042\ldots \cdot 10^{-7} . $$
Thương cuối cùng là $79.06\ldots$. Chương trình tính $\Delta$ bằng số học khoảng, nên dấu của nó được chứng minh.
:::

## Lớn, và mâu thuẫn

::: lemma lem:dgsc-large (Bất đẳng thức Liouville cho định thức) {lean="none: a step of the proof on paper"}
Đặt $K = \mathbb{Q}(\alpha, \beta, \gamma)$ và $d = [K : \mathbb{Q}]$. Cho $b \geq 1$ là một số nguyên sao cho $b\alpha$, $b\beta$ và $b\gamma$ là các số nguyên đại số. Cho $H \geq 1$ là một số không nhỏ hơn $\operatorname{house}(\alpha)$, $\operatorname{house}(\gamma)$ và $1 + \operatorname{house}(\beta)$. Nếu $\Delta \neq 0$, thì
$$ \frac{\log\lvert\Delta\rvert}{L} \geq -d(T_0 + 2T_1S)\log b - (d-1)\bigl(\log L + T_0\log(SH) + 2T_1S\log H\bigr) . $$ {#eq:dgsc-large}
:::

::: proof
Phần tử @eq:dgsc-values là một đa thức của $\alpha$, $\beta$, $\gamma$ với hệ số nguyên. Bậc không quá $T_0 + 2T_1S$. Vậy $b^{T_0 + 2T_1S}$ nhân với phần tử này là một số nguyên đại số, và $b^{L(T_0 + 2T_1S)}\Delta$ cũng vậy. Một phép nhúng của $K$ biến phần tử này thành một số có giá trị tuyệt đối không quá $(SH)^{T_0}H^{2T_1S}$, vì $\lvert s + t\sigma(\beta)\rvert \leq SH$. Định thức có $L! \leq L^L$ tích, mỗi tích gồm $L$ phần tử. Vậy $\operatorname{house}(\Delta) \leq \bigl(L(SH)^{T_0}H^{2T_1S}\bigr)^L$. Bây giờ dùng @lem:dgsc-liouville.
:::

::: proposition prop:dgsc-real-case (Trường hợp thực) {lean="none: not in Mathlib"}
Cho $\alpha > 0$ và $\beta$ là các số đại số thực với $\alpha \neq 1$ và $\beta$ vô tỉ. Khi đó số dương $\alpha^\beta$ siêu việt.
:::

::: proof
Giả sử $\gamma = \alpha^\beta$ là số đại số. Lấy $E = e$ và $R = S(1 + \lvert\beta\rvert)$. Với $\lvert z\rvert \leq eR$, ta có $\lvert f_{ij}(z)\rvert \leq (eR)^{T_0}e^{T_1eR\lvert\log\alpha\rvert}$. Vì $L! \leq L^L$, @lem:dgsc-small cho
$$ \frac{\log\lvert\Delta\rvert}{L} \leq -\frac{L-1}{2} + \log L + T_0\log(eR) + eT_1R\lvert\log\alpha\rvert . $$ {#eq:dgsc-upper}
Theo @lem:dgsc-nonzero, $\Delta \neq 0$, nên @eq:dgsc-large cũng đúng. Bây giờ, với một số nguyên $n \geq 2$, chọn
$$ S = n^2, \qquad T_0 = n^3, \qquad T_1 = n, \qquad L = n^4 . $$ {#eq:dgsc-choice}
Khi đó $T_0T_1 = S^2 = L$. Các số $T_0$ và $T_1S$ đều bằng $n^3$, và $\log S = 2\log n$. Hai cận cùng nhau cho
$$ \frac{n^4 - 1}{2} \leq Cn^3\log n $$
với một hằng số $C$ phụ thuộc vào $\alpha$, $\beta$, $d$, $b$ và $H$, nhưng không phụ thuộc vào $n$. Điều này sai với $n$ lớn.
:::

Lựa chọn @eq:dgsc-choice là một sự thỏa hiệp. Cái lợi trong số mũ là $L/2$. Cái giá là $T_0\log S$ do các lũy thừa của $x$, và $T_1S$ do các hàm mũ. Cả hai phải nhỏ hơn $L = T_0T_1 = S^2$. Vậy $T_1$ phải lớn hơn $\log S$ và nhỏ hơn $S$.

::: example ex:dgsc-large-n (Lớn là lớn đến mức nào?)
Cho $\alpha = 2$ và $\beta = \sqrt2$. Giả sử $\gamma = 2^{\sqrt2}$ là một số nguyên đại số trong một trường $K$ bậc $4$, với $\operatorname{house}(\gamma) \leq 3$. Khi đó có thể lấy $b = 1$ và $H = 3$. Bảng dưới đây có hai cận cho $\frac1L\log\lvert\Delta\rvert$.

| $n$ | $L$ | cận dưới @eq:dgsc-large | cận trên @eq:dgsc-upper |
| --- | --- | --- | --- |
| $10$ | $10^4$ | $-2.3731 \cdot 10^4$ | $6.045 \cdot 10^3$ |
| $50$ | $6250000$ | $-4.1700 \cdot 10^6$ | $-1.3432 \cdot 10^6$ |
| $100$ | $10^8$ | $-3.7519 \cdot 10^7$ | $-3.4359 \cdot 10^7$ |
| $108$ | $136048896$ | $-4.7844 \cdot 10^7$ | $-4.8128 \cdot 10^7$ |
| $200$ | $1.6 \cdot 10^9$ | $-3.3342 \cdot 10^8$ | $-6.6379 \cdot 10^8$ |

Tại $n = 108$, lần đầu tiên cận trên nhỏ hơn cận dưới. Vậy không tồn tại số $\gamma$ nào như thế. Chứng minh dùng một định thức có hơn $10^8$ hàng. Ta không bao giờ tính nó.
:::

::: check chk:dgsc-real
1. Số $D$ trong @lem:dgsc-real-zeros là bao nhiêu với $x^2 + (x + 1)3^x - 5^x$, và bổ đề nói gì?
2. Chứng minh của @prop:dgsc-real-case dùng việc $\alpha$ là số thực ở đâu?
3. Vì sao lựa chọn $T_0 = T_1 = S$ không cho mâu thuẫn?
:::
