---
title: "Định lý Deligne và Illusie"
source: content/G14-cohomology-of-schemes/11-characteristic-p/03-dgen-deligne-illusie.md
source_hash: "d2ccde14"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $k$ là một trường hoàn chỉnh có đặc số $p$: ánh xạ $a \mapsto a^p$ của $k$ là song ánh (@def:sepn-perfect). Ta cần một vành có quan hệ với $k$ giống như $\mathbb{Z}/p^2$ với $\mathbb{F}_p$.

## Các số modulo bình phương của p

Một số modulo $p^2$ có một thặng dư $a$ modulo $p$ và một chữ số thứ hai. Với các số nguyên $a$ và $c$, số $a^p + c^p$ khác $(a + c)^p$ một lượng $p\,P(a, c)$, với đa thức $P$ của @eq:dgen-sum-polynomial. Sự hiệu chỉnh này biến các cặp thành một vành.

::: definition def:dgen-witt (Vectơ Witt cắt cụt độ dài hai) {lean="none: Mathlib có các vectơ Witt cắt cụt có độ dài bất kỳ dưới tên TruncatedWittVector"}
Vành $W_2(k)$ các **vectơ Witt cắt cụt độ dài hai** là tập tất cả các cặp $(a, b)$ với $a, b \in k$ và
$$ (a, b) + (c, d) = \bigl(a + c,\ b + d - P(a, c)\bigr) , \qquad (a, b)(c, d) = (ac,\ a^pd + c^pb) . $$ {#eq:dgen-witt}
:::

::: lemma lem:dgen-witt (Vành các cặp) {lean="none: Mathlib có cấu trúc vành cho mọi độ dài, và ta không tìm các công thức này cho độ dài hai"}

1. $W_2(k)$ là một vành giao hoán với $0 = (0, 0)$ và $1 = (1, 0)$.
2. Ta có $p \cdot (a, b) = (0, a^p)$. Iđêan $p\,W_2(k)$ là hạt nhân của đồng cấu $W_2(k) \to k$, $(a, b) \mapsto a$. Nó cũng là tập tất cả các $x$ với $px = 0$, và $p^2 = 0$ trong $W_2(k)$.
3. Ánh xạ $\sigma(a, b) = (a^p, b^p)$ là một tự đẳng cấu của vành $W_2(k)$, và $\sigma(x) - x^p \in p\,W_2(k)$.
4. $W_2(\mathbb{F}_p) \cong \mathbb{Z}/p^2$.
:::

::: proof
*Phần 1.* Với một vành giao hoán $S$, xét các cặp với tổng trong @eq:dgen-witt và tích $(ac,\ a^pd + c^pb + p\,bd)$. Ánh xạ
$$ w : (a, b) \mapsto (a,\ a^p + pb) \in S \times S $$ {#eq:dgen-ghost}
bảo toàn cả hai phép toán. Với tổng, $(a + c)^p + p(b + d) - pP(a, c) = (a^p + pb) + (c^p + pd)$. Với tích, $(a^p + pb)(c^p + pd) = (ac)^p + p(a^pd + c^pb + p\,bd)$. Cho $S$ là một vành đa thức trên $\mathbb{Z}$. Khi đó $w$ là đơn ánh, nên các cặp thỏa mãn các luật của vành giao hoán, vốn đúng trong $S \times S$. Với các biến của $S$, các luật này là các đồng nhất thức giữa các đa thức có hệ số nguyên. Vậy chúng đúng cho các cặp trên mọi vành giao hoán. Trong $k$, hạng tử $p\,bd$ bằng $0$. Phần tử đối của $(a, b)$ là $(-a, -b)$ với $p$ lẻ, và là $(-a, -b - a^2)$ với $p = 2$.

*Phần 2.* Trên $\mathbb{Z}[a, b]$, thành phần thứ nhất của $p \cdot (a, b)$ là $pa$. Theo $w$, thành phần thứ hai $e$ thỏa mãn $(pa)^p + pe = p(a^p + pb)$. Vậy $e = a^p + pb - p^{p-1}a^p$, và trong $k$ nó là $a^p$. Vì $k$ hoàn chỉnh, các cặp $(0, a^p)$ là tất cả các cặp $(0, b)$. Từ đó suy ra phần còn lại.

*Phần 3.* Các đa thức trong @eq:dgen-witt có hệ số thuộc $\mathbb{F}_p$, nên $\sigma$ là một đồng cấu. Nó là song ánh vì $k$ hoàn chỉnh. Cả $\sigma(x)$ và $x^p$ đều có thành phần thứ nhất là $a^p$.

*Phần 4.* Vành này có $p^2$ phần tử, và $p \cdot 1 = (0, 1) \neq 0$. Vậy $1$ sinh ra nhóm cộng.
:::

::: example ex:dgen-witt (Các số modulo 4 và 9)
Với $p = 2$, ta có $P(a, c) = ac$. Vậy $1 + 1 = (1, 0) + (1, 0) = (0, -1) = (0, 1)$, và các số $0, 1, 2, 3$ modulo $4$ là các cặp $(0, 0), (1, 0), (0, 1), (1, 1)$.

Với $p = 3$, ta có $P(a, c) = a^2c + ac^2$. Vậy $2 = (1, 0) + (1, 0) = (2, -2) = (2, 1)$ và $3 = (2, 1) + (1, 0) = (0, 1 - 6) = (0, 1)$. Chương trình của chương này cho ta $(0, 0)$, $(1, 0)$, $(2, 1)$, $(0, 1)$, $(1, 1)$, $(2, 2)$, $(0, 2)$, $(1, 2)$, $(2, 0)$ ứng với các số $0, 1, \dots, 8$ modulo $9$. Cặp $(2, 0)$ là $8 = 2^3$. Nói chung, $(a, 0)$ là lũy thừa bậc $p$ của một phép nâng bất kỳ của $a$ lên $\mathbb{Z}/p^2$.
:::

## Phép nâng của lược đồ và của cấu xạ Frobenius

::: definition def:dgen-lift (Phép nâng modulo bình phương của p) {lean="none: Mathlib có các cấu xạ trơn, nhưng ta không tìm thấy phép nâng của lược đồ lên một phép làm dày"}
Cho $X$ trơn trên $k$. Một phép nâng của $X$ lên $W_2(k)$ là một lược đồ trơn $\tilde{X}$ trên $W_2(k)$ cùng với một đẳng cấu $\tilde{X} \times_{W_2(k)} \operatorname{Spec} k \cong X$ trên $k$. Nếu có một phép nâng, $X$ là một **lược đồ nâng được lên $W_2$**.
:::

Một lược đồ phẳng $\tilde{X}$ có kiểu hữu hạn với tính chất này là trơn, vì thớ của nó trơn (@thm:flm-smooth). Nếu $X = Y \times \mathbb{F}_p$ với một lược đồ trơn $Y$ trên $\mathbb{Z}$ thì $Y \times \mathbb{Z}/p^2$ là một phép nâng. Vậy $\mathbb{A}^n$, $\mathbb{P}^n$ và các tích của chúng có phép nâng trên mọi $k$. Các lược đồ afin trơn và các đường cong trơn cũng có phép nâng (@exr:dgen-lift-affine).

Cố định một phép nâng $\tilde{X}$. Iđêan $p\,\mathcal{O}_{\tilde{X}}$ có bình phương bằng $0$. Vậy $\tilde{X}$ và $X$ có cùng các tập mở, và cùng các tập mở afin (@cor:cech-reduced). Ta viết $\tilde{\mathcal{O}}$ cho $\mathcal{O}_{\tilde{X}}$, một bó trên không gian $X$ với $\tilde{\mathcal{O}}/p\tilde{\mathcal{O}} = \mathcal{O}_X$. Theo phần 2 của @lem:dgen-witt, dãy $W_2(k) \to W_2(k) \to W_2(k)$ gồm hai phép nhân với $p$ là khớp. Vì $\tilde{\mathcal{O}}$ phẳng, dãy này vẫn khớp sau khi lấy tích tensor. Vậy $p\tilde{v} = 0$ khi và chỉ khi $\tilde{v} \in p\tilde{\mathcal{O}}$, và ta được một đẳng cấu
$$ \mathcal{O}_X \to p\,\tilde{\mathcal{O}} , \qquad v \mapsto p\,\tilde{v} , \quad \tilde{v} \text{ là một phép nâng bất kỳ của } v . $$ {#eq:dgen-divide}
Ta viết $pv$ cho $p\tilde{v}$. Đẳng cấu này là dạng chính xác của “phép chia cho $p$”.

Một *phép nâng Frobenius* trên một tập mở $U \subset X$ là một đồng cấu $G : \tilde{\mathcal{O}}|_U \to \tilde{\mathcal{O}}|_U$ các bó vành với $G = \sigma$ trên $W_2(k)$ và $G(\tilde{y}) \equiv \tilde{y}^p$ modulo $p$. Theo @eq:dgen-divide, có một hàm $u(\tilde{y}) \in \mathcal{O}_X$ với
$$ G(\tilde{y}) = \tilde{y}^p + p\,u(\tilde{y}) . $$ {#eq:dgen-lift-frobenius}
Vậy $dG(\tilde{y}) = p\,(\tilde{y}^{p-1}\,d\tilde{y} + du(\tilde{y}))$. Vi phân của $G$ chia hết cho $p$. Thương là một ánh xạ của các dạng trên $X$, làm mịn ánh xạ $C^{-1}$.

::: lemma lem:dgen-frobenius-lift (Các phép nâng Frobenius) {lean="none: phát biểu dùng phép nâng của lược đồ lên một phép làm dày và bó các dạng vi phân, và Mathlib không có đủ cả hai"}
Cho $\tilde{X}$ là một phép nâng của $X$ lên $W_2(k)$.

1. Mỗi điểm của $X$ có một lân cận mở afin với một phép nâng Frobenius.
2. Cho $G$ là một phép nâng Frobenius trên $U$. Có đúng một ánh xạ $\mathcal{O}_{U'}$-tuyến tính $f : \Omega^1_{U'} \to F_\ast\Omega^1_U$ với
   $$ f(dy') = y^{p-1}\,dy + du(\tilde{y}) \qquad \text{với mỗi phép nâng } \tilde{y} \text{ của } y . $$ {#eq:dgen-divided}
   Các dạng $f(\omega)$ là đóng, và lớp của $f(\omega)$ là $C^{-1}(\omega)$.
3. Cho $G_1$, $G_2$, $G_3$ là các phép nâng Frobenius trên $U$, với $u_1$, $u_2$, $u_3$ và $f_1$, $f_2$, $f_3$. Có đúng một ánh xạ $\mathcal{O}_{U'}$-tuyến tính $h_{12} : \Omega^1_{U'} \to F_\ast\mathcal{O}_U$ với $h_{12}(dy') = u_2(\tilde{y}) - u_1(\tilde{y})$. Ta có
   $$ f_2 - f_1 = d \circ h_{12} , \qquad h_{12} + h_{23} = h_{13} . $$ {#eq:dgen-difference}
:::

::: proof
*Phần 1.* Theo @thm:smo-etale-local, một điểm có một lân cận mở afin $\operatorname{Spec}\tilde{B}$ trong $\tilde{X}$ với một đồng cấu étale $g : W_2(k)[z_1, \dots, z_n] \to \tilde{B}$. Gọi $G_0$ là tự đồng cấu của vành đa thức với $G_0 = \sigma$ trên $W_2(k)$ và $G_0(z_\nu) = z_\nu^p$. Đồng cấu $\tilde{B} \to B = \tilde{B}/p\tilde{B}$, $\tilde{y} \mapsto y^p$, mở rộng $g \circ G_0$ modulo $p$. Theo phần 3 của @thm:smo-lifting, có đúng một phép nâng $G : \tilde{B} \to \tilde{B}$ của nó mở rộng $g \circ G_0$. Cho $s \in \tilde{B}$. Khi đó $G(s) \equiv s^p$ modulo $p$ là khả nghịch trong $\tilde{B}_s$, vì $p$ lũy linh. Vậy $G$ mở rộng lên mọi địa phương hóa, và nó là một ánh xạ của các bó.

*Phần 2.* Từ @eq:dgen-lift-frobenius và $p^2 = 0$, ta được các quy tắc
$$ \begin{aligned} u(\tilde{y} + p\tilde{v}) &= u(\tilde{y}) + v^p , \\ u(\tilde{x} + \tilde{y}) &= u(\tilde{x}) + u(\tilde{y}) - P(x, y) , \\ u(\tilde{x}\tilde{y}) &= x^pu(\tilde{y}) + y^pu(\tilde{x}) , \end{aligned} $$ {#eq:dgen-u-rules}
và $u(c) \in k$ với $c \in W_2(k)$ theo phần 3 của @lem:dgen-witt. Trong quy tắc thứ nhất, $G(p\tilde{v}) = p\,G(\tilde{v}) = pv^p$ và $(\tilde{y} + p\tilde{v})^p = \tilde{y}^p$. Quy tắc thứ hai dùng $\tilde{x}^p + \tilde{y}^p = (\tilde{x} + \tilde{y})^p - pP(x, y)$. Với quy tắc thứ ba, hãy nhân hai công thức với nhau.

Đặt $\delta(y) = y^{p-1}\,dy + du(\tilde{y})$. Theo quy tắc thứ nhất, nó không phụ thuộc vào phép nâng, vì $d(v^p) = 0$. Ta kiểm tra @eq:dgen-derivation. Với một tổng, $y^{p-1}\,dy$ đóng góp hạng tử thêm $dP(x, y)$ theo @eq:dgen-sum-exact, và $du(\tilde{y})$ đóng góp hạng tử thêm $-dP(x, y)$. Quy tắc tích đúng cho cả hai phần, và $\delta(c) = 0$ với $c \in k$. Vậy $\delta$ cho ta một ánh xạ tuyến tính $f$. Các dạng $f(dy')$ là đóng, với lớp $C^{-1}(dy')$. Vì $f$, $d$ và $C^{-1}$ là tuyến tính trên $\mathcal{O}_{U'}$, điều này cũng đúng với mọi $\omega$.

*Phần 3.* Đặt $\delta(y) = u_2(\tilde{y}) - u_1(\tilde{y})$. Trong hiệu của các quy tắc @eq:dgen-u-rules, các hạng tử $v^p$ và $P(x, y)$ triệt tiêu nhau. Trên $W_2(k)$, cả hai phép nâng đều là $\sigma$. Vậy $\delta$ thỏa mãn @eq:dgen-derivation và cho ta $h_{12}$. Các công thức @eq:dgen-difference đúng trên các dạng $dy'$, và cả hai vế đều tuyến tính.
:::

::: example ex:dgen-lifts (Các phép nâng trên đường thẳng và trên các phần của nó)

1. Trên $\mathbb{A}^1$ hoặc $\mathbb{G}_m$, lấy $G_1(z) = z^p$. Khi đó $u_1(z) = 0$ và $f_1(dz') = z^{p-1}\,dz$. Trên $\mathbb{G}_m$, điều này nói rằng $f_1\bigl(\frac{dz'}{z'}\bigr) = \frac{dz}{z}$.
2. Lấy $G_2(z) = z^p + p\,g(z)$ với một hàm $g$ bất kỳ. Khi đó $f_2(dz') = z^{p-1}\,dz + dg$ và $h_{12}(dz') = g$. Dạng đóng thay đổi, còn lớp của nó thì không.
3. Cho $p = 3$ và $X = \mathbb{P}^1$ với các tọa độ $z$ trên $U_0$ và $w = z^{-1}$ trên $U_1$. Lấy $G_0(z) = z^3$ trên $U_0$ và $G_1(w) = w^3 + 3w$ trên $U_1$. Theo tọa độ $z$, ta có $G_1(z) = (w^3 + 3w)^{-1} = z^3(1 + 3z^2)^{-1} = z^3 - 3z^5$, vì $9 = 0$. Vậy $h_{01}(dz') = -z^5$, và
   $$ f_1(dz') - f_0(dz') = d(-z^5) = -5z^4\,dz = z^4\,dz . $$ {#eq:dgen-line-difference}
   Để kiểm tra, ta dùng @eq:dgen-divided cho $w$: $f_1(dw') = (w^2 + 1)\,dw$. Từ $dw' = -z'^{-2}\,dz'$ và $dw = -z^{-2}\,dz$, ta được $f_1(dz') = z^6(z^{-2} + 1)z^{-2}\,dz = (z^2 + z^4)\,dz$.
:::

## Phức là một tổng

::: theorem thm:dgen-deligne-illusie (Deligne và Illusie) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường hoàn chỉnh có đặc số $p$, và $X$ là một lược đồ trơn trên $k$ có số chiều nhỏ hơn $p$ và có một phép nâng lên $W_2(k)$. Khi đó, trong phạm trù dẫn xuất của các $\mathcal{O}_{X'}$-môđun, có một đẳng cấu
$$ \bigoplus_{i \geq 0} \Omega^i_{X'}[-i] \cong F_\ast\Omega^\bullet_X $$ {#eq:dgen-decomposition}
cảm sinh các ánh xạ $C^{-1}$ trên các bó đối đồng điều.
:::

Ở vế trái là phức có các hạng tử $\Omega^i_{X'}$ ở các bậc $i$ và có vi phân bằng $0$. Nếu $X$ có một phép nâng Frobenius $G$ trên toàn bộ $X$ thì các lũy thừa ngoài $\omega_1 \wedge \dots \wedge \omega_i \mapsto f(\omega_1) \wedge \dots \wedge f(\omega_i)$ của ánh xạ $f$ ứng với nó cho ta một ánh xạ phức từ vế trái đến vế phải.

Kế hoạch cho $X$ tổng quát: (1) Các ánh xạ $f_\lambda$ trên các mảnh của một phủ sai khác nhau các hạng tử khớp $d \circ h_{\lambda\mu}$ (@fig:dgen-lifts). Cùng nhau, chúng là một đối chu trình trong một phức Čech. (2) Với các dạng bậc $i$, ta nhân $i$ đối chu trình như vậy và làm cho kết quả trở thành thay phiên. Để làm điều này, ta chia cho $i!$, nên ta cần $i < p$. (3) Trên mỗi mảnh, kết quả và các lũy thừa của $f_\lambda$ sai khác nhau một đối bờ, nên kết quả này cảm sinh $C^{-1}$. (4) Theo định lý Cartier, đó là một tựa đẳng cấu. Khi đọc lần đầu, bạn có thể lấy một tập $U_\lambda = X$ và bỏ qua bước 3.

::: figure fig:dgen-lifts {fig=g14-dgen-lifts width=0.95}
Ba mảnh afin của $X$, mỗi mảnh có phép nâng Frobenius và ánh xạ $f_\lambda$ của nó. Trên giao của hai mảnh, các ánh xạ sai khác nhau một lượng $d \circ h_{\lambda\mu}$. Trên giao của cả ba mảnh, quy tắc tổng $h_{12} + h_{23} = h_{13}$ đúng.
:::

::: proof {of=thm:dgen-deligne-illusie}
Cho $\mathfrak{U} = (U_\lambda)$ là một phủ hữu hạn của $X$ bằng các tập mở afin, với một thứ tự trên các chỉ số, và cho $G_\lambda$ là một phép nâng Frobenius trên $U_\lambda$. Các tích của các ảnh trực tiếp từ các giao của $j + 1$ tập là các bó $\mathcal{C}^{i,j} = \check{\mathcal{C}}^j(\mathfrak{U}, \Omega^i_X)$ của @lem:cech-resolution. Trên phức toàn phần $\mathcal{C}^\bullet$, ta có $\partial = d + (-1)^i\check{d}$, như trong @eq:adrc-total. Các công thức @eq:adrc-product và @eq:adrc-leibniz đúng cho các lát cắt trên mọi tập mở. Tích này có tính kết hợp: cả hai cách nhân $c \in \mathcal{C}^{i,j}$, $c' \in \mathcal{C}^{i',j'}$ và $c'' \in \mathcal{C}^{i'',j''}$ đều có dấu $(-1)^{ji' + ji'' + j'i''}$. Ta xem mọi bó là các môđun trên $\mathcal{O}_{X'}$ qua $F$. Khi đó $\partial$ là tuyến tính và tích là song tuyến tính. Với một dạng $\alpha$ trên một tập mở, gọi $\varepsilon(\alpha) \in \mathcal{C}^{i,0}$ là họ các thu hẹp của nó. Theo @lem:cech-resolution và phần 1 của @prop:dbcx-resolution-each, ánh xạ $\varepsilon : F_\ast\Omega^\bullet_X \to \mathcal{C}^\bullet$ là một tựa đẳng cấu.

*Bước 1: bậc một.* Gọi $f_\lambda$ và $h_{\lambda\mu}$ là các ánh xạ của @lem:dgen-frobenius-lift, với mọi cặp chỉ số. Với một lát cắt $\omega$ của $\Omega^1_{X'}$, đặt
$$ \varphi(\omega) = \bigl((f_\lambda(\omega))_\lambda,\ (h_{\lambda\mu}(\omega))_{\lambda < \mu}\bigr) \in \mathcal{C}^{1,0} \oplus \mathcal{C}^{0,1} . $$ {#eq:dgen-phi}
Khi đó $\partial\varphi(\omega) = 0$. Ba thành phần của nó là $df_\lambda(\omega) = 0$, rồi
$$ -\bigl(f_\mu(\omega) - f_\lambda(\omega)\bigr) + d\,h_{\lambda\mu}(\omega) = 0 , \qquad h_{\mu\nu}(\omega) - h_{\lambda\nu}(\omega) + h_{\lambda\mu}(\omega) = 0 . $$

*Bước 2: các bậc cao hơn.* Gọi $\Phi^0 : \mathcal{O}_{X'} \to \mathcal{C}^{0,0}$ là $\varepsilon \circ F^\ast$. Với $1 \leq i < p$, đặt
$$ \Phi^i(\omega_1 \wedge \dots \wedge \omega_i) = \frac{1}{i!}\sum_{s \in S_i} \operatorname{sgn}(s)\,\varphi(\omega_{s(1)}) \cdot \ldots \cdot \varphi(\omega_{s(i)}) \in \mathcal{C}^i . $$ {#eq:dgen-higher}
Vế phải tuyến tính theo từng $\omega_\nu$. Nếu $\omega_\nu = \omega_\mu$ với $\nu \neq \mu$ nào đó, gọi $\tau$ là phép chuyển vị đổi chỗ $\nu$ và $\mu$. Khi đó $s$ và $\tau s$ cho cùng một tích với các dấu ngược nhau, nên tổng bằng $0$. Do đó $\Phi^i$ là một ánh xạ $\mathcal{O}_{X'}$-tuyến tính được xác định tốt trên $\Omega^i_{X'} = \Lambda^i\Omega^1_{X'}$. Theo @eq:adrc-leibniz, tích của các đối chu trình là một đối chu trình. Vậy $\Phi^i$ là một ánh xạ phức $\Omega^i_{X'}[-i] \to \mathcal{C}^\bullet$.

*Bước 3: các lớp.* Ta làm việc trên một tập $U_\lambda$. Ở đó, gọi $H(\omega) \in \mathcal{C}^{0,0}$ là họ $(h_{\lambda\mu}(\omega))_\mu$. Khi đó $d\,h_{\lambda\mu}(\omega) = f_\mu(\omega) - f_\lambda(\omega)$, và thành phần của $\check{d}H(\omega)$ ứng với $\mu < \nu$ là $h_{\lambda\nu}(\omega) - h_{\lambda\mu}(\omega) = h_{\mu\nu}(\omega)$. Vậy
$$ \varphi(\omega) = \varepsilon(f_\lambda(\omega)) + \partial H(\omega) \qquad \text{trên } U_\lambda . $$ {#eq:dgen-local-form}
Theo @eq:adrc-leibniz, nếu một nhân tử trong một tích của các đối chu trình là một đối bờ thì tích đó cũng là một đối bờ. Vậy sai khác các đối bờ, ta có thể thay mỗi $\varphi(\omega)$ trong @eq:dgen-higher bằng $\varepsilon(f_\lambda(\omega))$. Với các đối xích có bậc Čech $0$, tích là tích của các dạng. Các dạng $f_\lambda(\omega_\nu)$ phản giao hoán, nên tất cả $i!$ hạng tử đều bằng nhau, và $\Phi^i(\omega_1 \wedge \dots \wedge \omega_i)$ có cùng lớp với $\varepsilon\bigl(f_\lambda(\omega_1) \wedge \dots \wedge f_\lambda(\omega_i)\bigr)$. Theo phần 2 của @lem:dgen-frobenius-lift, đây là lớp của $C^{-1}(\omega_1 \wedge \dots \wedge \omega_i)$. Với $i = 0$, lớp của $y^p$ là $C^{-1}(y')$.

*Bước 4: kết luận.* Vì $\dim X < p$, mọi $i$ với $\Omega^i_{X'} \neq 0$ đều nhỏ hơn $p$. Tổng
$$ \Phi : \bigoplus_{i \geq 0} \Omega^i_{X'}[-i] \to \mathcal{C}^\bullet $$ {#eq:dgen-sum-map}
của các $\Phi^i$ cảm sinh $C^{-1}$ trên mỗi bó đối đồng điều. Theo @thm:dgen-cartier, nó là một tựa đẳng cấu. Cùng với $\varepsilon$, ta có các tựa đẳng cấu $\bigoplus\Omega^i_{X'}[-i] \to \mathcal{C}^\bullet \leftarrow F_\ast\Omega^\bullet_X$, và chúng là một đẳng cấu trong phạm trù dẫn xuất (@prop:dcat-roofs).
:::

Cách dựng này là cách dựng của bài báo [@deligneillusie1987, Định lý 2.1]. Ở đó, người ta dùng một phép nâng của $X'$ thay cho một phép nâng của $X$. Trên một trường hoàn chỉnh, hai điều này là như nhau, vì $\sigma$ là một tự đẳng cấu của $W_2(k)$.

::: corollary cor:dgen-degeneration-p (Sự suy biến trong đặc số p) {lean="none: phát biểu dùng phức các bó dạng vi phân trên một lược đồ, mà Mathlib không có"}
Cho $X$ như trong @thm:dgen-deligne-illusie, và riêng trên $k$. Khi đó
$$ \dim_k H^m_{\mathrm{dR}}(X/k) = \sum_{i+j=m} h^{i,j}(X) \qquad \text{với mọi } m , $$ {#eq:dgen-equality}
và dãy phổ từ Hodge đến de Rham của $X$ suy biến tại $E_1$.
:::

::: proof
Cấu xạ $F$ là một phép đồng phôi. Vậy siêu đối đồng điều của $F_\ast\Omega^\bullet_X$ trên $X'$ là siêu đối đồng điều của $\Omega^\bullet_X$ trên $X$, tức là $H^m_{\mathrm{dR}}(X/k)$. Ánh xạ $F^\ast$ tuyến tính trên $k$, nên hai cấu trúc không gian vectơ trùng nhau. Theo @eq:dgen-decomposition, nhóm này là $\bigoplus_i H^{m-i}(X', \Omega^i_{X'})$. Theo phần 3 của @lem:dgen-twist, số chiều của nó là tổng của các số $h^{i,m-i}(X)$. Tất cả đều hữu hạn, vì $X$ là riêng. Phần còn lại là phần 2 của @thm:adrc-spectral.
:::

::: remark rem:dgen-any-dimension (Các số chiều lớn hơn)
Cho $X$ trơn và riêng, có một phép nâng, và có số chiều bất kỳ. Các ánh xạ $\Phi^i$ với $i < p$ vẫn tồn tại. Nón của tổng của chúng không có bó đối đồng điều nào ở các bậc nhỏ hơn $p$, nên @eq:dgen-equality đúng với mọi $m < p$. Deligne và Illusie cũng chứng minh sự suy biến khi $\dim X = p$ [@deligneillusie1987, Hệ quả 2.4]. Trong số chiều $p + 1$, dãy phổ có thể không suy biến, ngay cả khi có một phép nâng: Petrov đã tìm được các ví dụ xạ ảnh trơn [@petrov2023, tóm tắt]. Ta không chứng minh hai kết quả này.
:::

::: example ex:dgen-surfaces (Các đường cong và các mặt)

1. Một đường cong riêng trơn có số chiều $1 < p$ và có một phép nâng (@exr:dgen-lift-affine). Vậy dãy phổ của nó suy biến trong mọi đặc số. Với các đường cong xạ ảnh, liên thông hình học, ta đã biết điều này từ @prop:adrc-curves, nhờ đối ngẫu và thặng dư.
2. Cho $X \subset \mathbb{P}^3$ là một mặt trơn với một phương trình $g$ bậc $s$. Nâng các hệ số của $g$ lên $W_2(k)$. Kết quả xác định một phép nâng của $X$, vì một đạo hàm riêng khả nghịch modulo $p$ thì cũng khả nghịch modulo $p^2$ (@def:smo-smooth). Với $p \geq 3$, hệ quả trên cho ta $\dim_k H^2_{\mathrm{dR}}(X/k) = h^{0,2} + h^{1,1} + h^{2,0}$, chẳng hạn $1 + 20 + 1 = 22$ với $s = 4$. Đây là số trong @ex:adrc-surfaces, nơi ta tìm ra nó từ các số $0$ trong hình thoi.
:::

::: check chk:dgen-deligne-illusie

1. Tính $(1, 1) + (2, 2)$ và $(1, 1) \cdot (2, 2)$ trong $W_2(\mathbb{F}_3)$, và kiểm tra các kết quả trong $\mathbb{Z}/9$.
2. Vì sao $\frac{1}{p}(G(\tilde{y}) - \tilde{y}^p)$ được xác định tốt trong $\mathcal{O}_X$, nhưng không được xác định tốt trong $\tilde{\mathcal{O}}$?
3. Cho $G_2(z) = z^p + pz$ trên $\mathbb{A}^1$. Tìm $f_2(dz')$, và tìm $u_2(\tilde{y})$ với $\tilde{y} = z^2$.
4. Giả thiết $\dim X < p$ được dùng ở những bước nào của chứng minh?
:::
