---
title: Đĩa Poincaré
source: content/G2-classical-geometry/11-disc-half-plane/03-pdh-disc.md
source_hash: "d08de66c"
translator: agent
reviewed_by: ""
---

Phép chiếu nổi đưa mặt cầu sang mặt phẳng và giữ các góc (@thm:sph-stereographic-conformal). Cùng ý tưởng đó, với hyperboloid thay cho mặt cầu, cho một hình phẳng của $\mathbf{H}^2$ với các góc được giữ đúng.

::: definition def:pdh-disc (Đĩa Poincaré)
Đặt $\mathbb{D} = \{ z \in \mathbb{C} : |z| < 1 \}$. Ánh xạ $\sigma \colon \mathbf{H}^2 \to \mathbb{D}$ là
$$\sigma(x) = \frac{x_1 + i x_2}{1 + x_3}.$$
**Đĩa Poincaré** là $\mathbb{D}$ với khoảng cách $d(\sigma x, \sigma y) = d(x, y)$ của @def:hyb-distance, và với ảnh của các đường thẳng hyperbolic là các đường thẳng của nó.
:::

::: lean def:pdh-disc
:::

Điểm $\sigma(x)$ là nơi đoạn thẳng từ $(0, 0, -1)$ tới $x$ gặp mặt phẳng $x_3 = 0$, như trong @fig:pdh-projection. Vì $x_3 \ge 1$ và $x_1^2 + x_2^2 = x_3^2 - 1$, ta có $|\sigma(x)|^2 = (x_3 - 1)/(x_3 + 1) < 1$. Ánh xạ này là một song ánh lên $\mathbb{D}$, với ánh xạ ngược
$$\sigma^{-1}(z) = \frac{1}{1 - |z|^2} \big( 2 \operatorname{Re} z, \ 2 \operatorname{Im} z, \ 1 + |z|^2 \big).$$
Để kiểm tra điều này, lưu ý rằng vectơ ở vế phải có giá trị của dạng $\langle x, x \rangle = (4|z|^2 - (1 + |z|^2)^2)/(1 - |z|^2)^2 = -1$ và $x_3 > 0$, và $1 + x_3 = 2/(1 - |z|^2)$.

::: figure fig:pdh-projection {fig=g2-pdh-projection width=0.62}
Lát cắt $x_2 = 0$ của hyperboloid. Đoạn thẳng từ $(0, 0, -1)$ tới một điểm $x$ của $\mathbf{H}^2$ gặp mặt phẳng $x_3 = 0$ tại $\sigma(x)$, bên trong đĩa đơn vị. Các điểm ở xa trên hyperboloid đi tới gần đường tròn đơn vị, và các đường tiệm cận đi tới hai điểm $\pm 1$ của nó.
:::

Gốc $e_3$ biến thành $0$, và điểm $p(t) = (\sinh t, 0, \cosh t)$ biến thành $\sinh t / (1 + \cosh t) = \tanh(t/2)$. Vậy
$$d(0, r) = 2 \operatorname{artanh} r = \ln \frac{1 + r}{1 - r} \qquad (0 \le r < 1),$$
và đường tròn đơn vị cách $0$ xa vô hạn. Khi $x$ chạy ra vô cực dọc theo tia của một vectơ kiểu ánh sáng $\ell$, điểm $\sigma(x)$ dần tới $(\ell_1 + i \ell_2)/\ell_3$. Vậy các điểm lý tưởng của @def:hyb-ideal-point trở thành các điểm của đường tròn đơn vị, như ánh xạ $\kappa$ của Chương 10 đã cho thấy.

## Khoảng cách và đường thẳng

::: proposition prop:pdh-distance-disc (Khoảng cách trong đĩa) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với $z$ và $w$ thuộc $\mathbb{D}$,
$$\cosh d(z, w) = 1 + \frac{2 |z - w|^2}{(1 - |z|^2)(1 - |w|^2)}.$$
:::

::: proof
Với $x = \sigma^{-1} z$ và $y = \sigma^{-1} w$,
$$-\langle x, y \rangle = \frac{(1 + |z|^2)(1 + |w|^2) - 4 \operatorname{Re}(z \overline{w})}{(1 - |z|^2)(1 - |w|^2)}.$$
Tử số trừ đi $(1 - |z|^2)(1 - |w|^2)$ bằng $2|z|^2 + 2|w|^2 - 4 \operatorname{Re}(z \overline{w}) = 2 |z - w|^2$.
:::

Vì $\cosh d - 1 = 2 \sinh^2(d/2)$, công thức cũng có thể viết là $\sinh(d/2) = |z - w| / \sqrt{(1 - |z|^2)(1 - |w|^2)}$.

Cho $n$ là một vectơ kiểu không gian đơn vị, sao cho $L_n = \mathbf{H}^2 \cap n^{\perp}$ là một đường thẳng (@prop:hyb-line-normal). Với $x = \sigma^{-1}(z)$,
$$(1 - |z|^2) \langle x, n \rangle = 2 n_1 \operatorname{Re} z + 2 n_2 \operatorname{Im} z - n_3 (1 + |z|^2).$$
Với $B = n_1 + i n_2$, ta có $2 n_1 \operatorname{Re} z + 2 n_2 \operatorname{Im} z = \overline{B} z + B \overline{z}$. Vậy $\sigma(L_n)$ là phần nằm trong $\mathbb{D}$ của đường tròn suy rộng có bộ ba
$$C_n = (-n_3, \ n_1 + i n_2, \ -n_3), \qquad |B|^2 - AC = n_1^2 + n_2^2 - n_3^2 = 1.$$
Ở đây $A = C$, nên $C_n$ trực giao với đường tròn đơn vị theo @lem:pdh-power-of-point. Ngược lại, một đường tròn suy rộng trực giao với đường tròn đơn vị có một bộ ba $(A, B, A)$, ta có thể co giãn bộ ba sao cho $|B|^2 - A^2 = 1$, và khi đó $n = (\operatorname{Re} B, \operatorname{Im} B, -A)$ cho lại nó. Vậy các đường thẳng của $\mathbb{D}$ là các đường kính, ứng với $n_3 = 0$, và các cung tròn gặp đường tròn đơn vị theo góc vuông, như trong @fig:pdh-disc-lines.

::: figure fig:pdh-disc-lines {fig=g2-pdh-disc-lines width=0.5}
Các đường thẳng của $\mathbb{D}$. Qua điểm $P$ có hai đường thẳng song song giới hạn với đường thẳng $\ell$ (màu nhấn), chúng có chung một đầu mút với nó, và nhiều đường thẳng hoàn toàn không gặp $\ell$.
:::

## Phép phản xạ và phép đẳng cự

::: theorem thm:pdh-disc-isometric (Phép phản xạ là phép nghịch đảo) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Phép nghịch đảo $\iota$ qua đường tròn suy rộng $C_n$ biến $\mathbb{D}$ thành chính nó và giữ khoảng cách của @prop:pdh-distance-disc. Nó ứng với phép phản xạ hyperbolic qua $L_n$: $\sigma(r_n(x)) = \iota(\sigma(x))$ với mọi $x$ thuộc $\mathbf{H}^2$.
:::

::: proof
Nếu $C_n$ là một đường thẳng qua $0$, thì $\iota$ là một phép phản xạ Euclid, nó giữ $|z|$ và $|z - w|$. Nếu không, $C_n$ là đường tròn có tâm $a$ và bán kính $\rho$, và $|a|^2 = 1 + \rho^2$ vì nó trực giao với đường tròn đơn vị. Theo @prop:pdh-inversion-complex, $\iota(z) = a + \rho^2 u / |u|^2$ với $u = z - a$. Khai triển $|z|^2 = |a|^2 + 2 \operatorname{Re}(\overline{a} u) + |u|^2$ và $|\iota z|^2$ theo cùng cách, và dùng $1 - |a|^2 = -\rho^2$. Ta được
$$1 - |\iota z|^2 = \frac{\rho^2 (1 - |z|^2)}{|z - a|^2}, \qquad |\iota z - \iota w| = \frac{\rho^2 |z - w|}{|z - a| \, |w - a|}.$$
Đẳng thức thứ hai đúng vì $\iota z - \iota w = \rho^2 (\overline{w} - \overline{z}) / ((\overline{z} - \overline{a})(\overline{w} - \overline{a}))$. Đẳng thức thứ nhất cho thấy $\iota$ biến $\mathbb{D}$ thành chính nó. Thay cả hai vào @prop:pdh-distance-disc: các thừa số $\rho^2$, $|z - a|$ và $|w - a|$ triệt tiêu, nên $\iota$ giữ khoảng cách.

Vậy $f = \sigma^{-1} \iota \sigma$ là một phép đẳng cự hyperbolic, và theo @thm:hyb-isometries nó là một ma trận $A$ thuộc $\mathrm{O}^+(2,1)$. Nó giữ cố định mỗi điểm của $L_n$, vì $\iota$ giữ cố định mỗi điểm của $C_n$. Đường thẳng $L_n$ sinh ra mặt phẳng $n^{\perp}$, nên $A$ giữ cố định từng điểm của $n^{\perp}$ và biến $n$ thành một vectơ đơn vị trực giao với $n^{\perp}$, tức là $n$ hoặc $-n$. Trong trường hợp thứ nhất $A = I$, nhưng $\iota$ không phải là ánh xạ đồng nhất trên $\mathbb{D}$. Vậy $A n = -n$, và $A = r_n$.
:::

Theo @thm:hyb-three-reflections, mỗi phép đẳng cự của $\mathbb{D}$ là một tích của nhiều nhất ba phép nghịch đảo qua các đường tròn trực giao với đường tròn đơn vị, và do đó nó là một ánh xạ Möbius hoặc một ánh xạ phản Möbius (@thm:pdh-inversive-mobius). Các ánh xạ này giữ các góc Euclid, và chúng cũng cho các góc hyperbolic của @def:hyb-angle. Tại $e_3$, đoạn thẳng có hướng $u$ là $\cosh t \, e_3 + \sinh t \, u$, và $\sigma$ biến nó thành bán kính $\tanh(t/2) (u_1 + i u_2)$. Vậy tại $0$, góc hyperbolic giữa hai đoạn thẳng là góc Euclid của chúng. Một phép đẳng cự đưa mỗi điểm về $0$ (@lem:hyb-transitive) và giữ cả hai loại góc, nên góc hyperbolic bằng góc Euclid tại mọi điểm của $\mathbb{D}$.

::: theorem thm:pdh-disc-isometries (Các phép đẳng cự của đĩa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các phép đẳng cự của $\mathbb{D}$ là các ánh xạ
$$z \mapsto e^{i\theta} \frac{z - a}{1 - \overline{a} z} \qquad \text{và} \qquad z \mapsto e^{i\theta} \frac{\overline{z} - a}{1 - \overline{a} \, \overline{z}},$$
với $\theta$ thực và $|a| < 1$. Các ánh xạ loại thứ nhất giữ hướng.
:::

::: proof
Đặt $\varphi_a(z) = (z - a)/(1 - \overline{a} z)$. Một phép tính ngắn cho
$$|1 - \overline{a} z|^2 - |z - a|^2 = (1 - |a|^2)(1 - |z|^2), \qquad \varphi_a(z) - \varphi_a(w) = \frac{(1 - |a|^2)(z - w)}{(1 - \overline{a} z)(1 - \overline{a} w)}.$$
Đẳng thức thứ nhất cho $1 - |\varphi_a(z)|^2 = (1 - |a|^2)(1 - |z|^2)/|1 - \overline{a} z|^2$, nên $\varphi_a$ biến $\mathbb{D}$ thành chính nó. Cùng với đẳng thức thứ hai, các thừa số triệt tiêu trong @prop:pdh-distance-disc như trong chứng minh của @thm:pdh-disc-isometric, nên $\varphi_a$ là một phép đẳng cự. Các phép quay $z \mapsto e^{i\theta} z$ và phép phản xạ $z \mapsto \overline{z}$ giữ $|z|$ và $|z - w|$, nên mọi ánh xạ trong danh sách là phép đẳng cự.

Ngược lại, cho $f$ là một phép đẳng cự và $b = f(0)$. Khi đó $g = \varphi_b \circ f$ giữ cố định $0$. Qua $\sigma$, nó là một ma trận giữ cố định $e_3$, nên $g = \operatorname{diag}(Q, 1)$ với $Q$ thuộc $\mathrm{O}(2)$ (@lem:hyb-transitive). Vì $\sigma$ giao hoán với $\operatorname{diag}(Q, 1)$, $g$ là $z \mapsto e^{i\theta} z$ hoặc $z \mapsto e^{i\theta} \overline{z}$. Bây giờ $\varphi_b^{-1} = \varphi_{-b}$, và với $a = -e^{-i\theta} b$,
$$\varphi_{-b}(e^{i\theta} z) = \frac{e^{i\theta} z + b}{1 + \overline{b} e^{i\theta} z} = e^{i\theta} \frac{z - a}{1 - \overline{a} z}.$$
Trường hợp $g(z) = e^{i\theta} \overline{z}$ cho dạng thứ hai. Các ánh xạ loại thứ nhất là ánh xạ Möbius, và các ánh xạ loại thứ hai là ánh xạ phản Möbius.
:::

::: example ex:pdh-disc-distance (Một khoảng cách trong đĩa)
Với $z = 1/2$ và $w = i/2$, $|z - w|^2 = 1/2$ và $1 - |z|^2 = 1 - |w|^2 = 3/4$. Vậy $\cosh d = 1 + 1/(9/16) = 25/9$, và $d \approx 1.681$. Ta có thể kiểm tra điều này bằng Chương 10. Mỗi điểm trong hai điểm cách $0$ một khoảng $\ln 3$, và góc tại $0$ bằng $\pi/2$, vì góc hyperbolic tại $0$ là góc Euclid. Vậy định lý Pythagore hyperbolic (@thm:hyb-pythagoras) cũng cho $\cosh d = \cosh^2(\ln 3) = (5/3)^2 = 25/9$.
:::

::: check chk:pdh-disc
1. Tìm khoảng cách trong $\mathbb{D}$ từ $0$ tới $0.9$ và từ $0$ tới $0.99$.
2. Tìm bộ ba của đường thẳng của $\mathbb{D}$ có pháp vectơ $n = (\sqrt{2}, 0, 1)$, cùng tâm và bán kính của nó.
3. Cho phép đẳng cự của $\mathbb{D}$ giữ hướng, biến $1/2$ thành $0$ và giữ cố định điểm $1$ của đường tròn đơn vị.
:::
