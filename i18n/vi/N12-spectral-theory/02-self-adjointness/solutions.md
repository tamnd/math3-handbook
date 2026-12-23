---
title: "Lời giải"
source: content/N12-spectral-theory/02-self-adjointness/solutions.md
source_hash: "78cc2416"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sadj-opening
1. Các trị riêng là $\pi + 2\pi k = (2k + 1)\pi$, $k \in \mathbb{Z}$. Hai trị riêng có giá trị tuyệt đối nhỏ nhất là $\pi$ và $-\pi$.
2. Các nghiệm của $-i u' = \frac{1}{2} u$ là $c \, e^{ix/2}$, và $u(0) = 0$ buộc $c = 0$, nên $\frac{1}{2}$ không là một trị riêng. Nó nằm trong phổ, vì ảnh của $\bar A_c - \frac{1}{2}$ trực giao với $e^{ix/2}$.
:::

::: answer chk:sadj-adjoint
1. $A$ mở rộng theo tính liên tục thành một toán tử bị chặn $\bar A$ trên $\mathcal{H}$, và đồ thị của toán tử này là bao đóng của đồ thị của $A$. Vì $\langle y, A x \rangle = \langle \bar A^* y, x \rangle$ với $x \in D$ và $D$ trù mật, $A^*$ là toán tử liên hợp bị chặn $\bar A^*$, xác định trên toàn bộ $\mathcal{H}$.
2. Theo phần 3 của @prop:sadj-sum-product, $(\bar A_c - z)^* = \bar A_c^* - \bar z$, và $\bar A_c^* = A_c^* = A_{\max}$ theo @ex:sadj-momentum-adjoint. Vậy $\ker(\bar A_c - z)^* = \mathbb{C} e^{i \bar z x}$, và @prop:sadj-kernel-range nói rằng ảnh của $\bar A_c - z$ trực giao với $e^{i \bar z x}$. Nó không trù mật, nên $z \in \sigma(\bar A_c)$ với mọi $z$.
:::

::: answer chk:sadj-symmetric
1. $\lVert (A \pm i) x \rVert^2 = \lVert A x \rVert^2 + \lVert x \rVert^2 \pm 2 \operatorname{Re}\big( i \langle A x, x \rangle \big)$, và $\langle A x, x \rangle = \langle x, A x \rangle$ là thực, nên số hạng cuối là $0$. Cả hai chuẩn bằng $\big( \lVert A x \rVert^2 + \lVert x \rVert^2 \big)^{1/2}$.
2. Các trị riêng của $A_\theta$ với $\theta = 0$ là $2\pi k$, nên $\lVert R(z) \rVert = \sup_k \frac{1}{|\pi + i - 2\pi k|}$. Các trị riêng gần nhất là $0$ và $2\pi$, ở khoảng cách $\sqrt{\pi^2 + 1}$, nên $\lVert R(z) \rVert = \frac{1}{\sqrt{\pi^2 + 1}} \approx 0.303$. Cận của @prop:sadj-resolvent-bound là $1$.
:::

::: answer chk:sadj-examples
1. $g = n$ trên $(\frac{1}{n + 1}, \frac{1}{n}]$. Mọi $n \ge 1$ là một trị riêng, với không gian riêng vô hạn chiều gồm các hàm có giá trong khoảng đó. Phổ là bao đóng của miền giá trị cốt yếu, $\{ 1, 2, 3, \dots \}$, vốn đã đóng.
2. $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, và $M_{2\pi\xi}$ là tự liên hợp theo @ex:sadj-multiplication-adjoint, nên $P^* = \mathcal{F}^{-1} M_{2\pi\xi}^* \mathcal{F} = P$. Phổ của nó là miền giá trị cốt yếu $\mathbb{R}$ của $2\pi\xi$, và nó không có trị riêng, vì mỗi tập $\{ 2\pi\xi = \lambda \}$ có độ đo $0$.
:::

::: answer chk:sadj-deficiency
1. Một toán tử tự liên hợp có các chỉ số $(0, 0)$ theo @thm:sadj-basic-criterion. Toán tử $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$ là tự liên hợp cốt yếu (@prop:sadj-laplacian), nên các chỉ số của nó, cũng là các chỉ số của bao đóng của nó, cũng là $(0, 0)$.
2. Lấy $u_+ = \frac{e}{e + 1} e^{-x} \in K_+$, $u_- = \frac{1}{e + 1} e^{x} \in K_-$ và $x = 1 - u_+ - u_-$. Khi đó $x(0) = 1 - \frac{e}{e + 1} - \frac{1}{e + 1} = 0$ và $x(1) = 1 - \frac{1}{e + 1} - \frac{e}{e + 1} = 0$, nên $x \in H^1_0(0, 1)$.
:::

::: answer chk:sadj-extensions
1. $\beta = 1$ có nghĩa là $\alpha + e^{-1} = 1 + e^{-1} \alpha$, tức là $\alpha = 1$.
2. Với $u$ và $v$ có $u(0) = v(0) = 0$ và $u'(1) = v'(1) = 0$, mọi số hạng của dạng biên @eq:sadj-boundary-form-interval triệt tiêu, nên thu hẹp $B$ của $A^*$ là đối xứng. Hai điều kiện độc lập, nên $\dim D(B) / D(\bar A) = 4 - 2 = 2$, và $B$ là tự liên hợp theo phần 3 của @thm:sadj-extensions. Các hàm riêng là $\sin k x$ với $k \cos k = 0$, nên các trị riêng là $\big( (n + \frac{1}{2}) \pi \big)^2$, $n = 0, 1, 2, \dots$; với $\lambda \le 0$ thì không có nghiệm.
:::

::: answer chk:sadj-conjugation
1. $C$ là tuyến tính liên hợp, $C^2 u(x) = \overline{\overline{u(1 - (1 - x))}} = u(x)$, và $\langle C u, C v \rangle = \int_0^1 u(1 - x) \overline{v(1 - x)} \, dx = \int_0^1 \overline{v} u \, dx = \langle v, u \rangle$.
2. Không: $C(i u) = -i \, C u$. Một phép liên hợp phức phản giao hoán với phép nhân với $i$.
:::

::: answer chk:sadj-weyl
1. Ở đây $\psi_m = \cosh \omega x - \omega \frac{\sinh \omega x}{\omega} = e^{-\omega x}$, và $\psi_m(b)$, $\psi_m'(b)$ dần tới $0$. Vế trái dần tới $\int_0^\infty e^{-\sqrt 2 x} \, dx = \frac{1}{\sqrt 2}$, và vế phải dần tới $\operatorname{Im} m = \frac{1}{\sqrt 2}$.
2. $\frac{1}{4} - \frac{3}{16} = \frac{1}{16}$, nên $a_\pm = \frac{1}{2} \pm \frac{1}{4}$, tức là $\frac{3}{4}$ và $\frac{1}{4}$. Cả $x^{3/4}$ và $x^{1/4}$ bình phương khả tích gần $0$, nên $0$ ở trường hợp đường tròn giới hạn, như @prop:sadj-inverse-square nói với $c < \frac{3}{4}$.
:::

::: answer chk:sadj-link-n4
1. $\alpha = 0$, vì khi đó điều kiện tại $0$ là $u(0) = 0$, và $\beta = \frac{\pi}{2}$, vì khi đó điều kiện tại $1$ là $-u'(1) = 0$.
2. Tại một đầu mút chính quy, mọi nghiệm của $\tau u = z u$ liên tục trên khoảng đóng, nên nó bị chặn và bình phương khả tích gần $b$. Vậy mọi nghiệm bình phương khả tích gần $b$, và đó là trường hợp đường tròn giới hạn.
:::

## Lời giải

::: solution exr:sadj-multiplication-adjoint
Miền xác định $D(M_g) = \{ f : g f \in L^2 \}$ chứa $\chi_{X_n} f$ với mọi $f \in L^2$, và $\chi_{X_n} f \to f$ vì $\bigcup_n X_n$ có phần bù có độ đo $0$. Vậy $D(M_g)$ trù mật. Nếu $y \in D(M_{\bar g})$, thì $\langle y, g x \rangle = \int \bar y g x = \langle \bar g y, x \rangle$ với $x \in D(M_g)$, nên $M_{\bar g} \subset M_g^*$.

Đảo lại, cho $y \in D(M_g^*)$ và $w = M_g^* y$. Với $h \in L^2$, hàm $\chi_{X_n} h$ nằm trong $D(M_g)$, và $\chi_{X_n} \bar g y \in L^2$ vì $|g| \le n$ trên $X_n$. Vậy
$$ \langle w, \chi_{X_n} h \rangle = \langle y, g \chi_{X_n} h \rangle = \langle \chi_{X_n} \bar g y, h \rangle \quad \text{với mọi } h , $$
và $\chi_{X_n} w = \chi_{X_n} \bar g y$ hầu khắp nơi. Cho $n \to \infty$ được $w = \bar g y$ hầu khắp nơi. Do đó $\bar g y = w \in L^2$, nên $y \in D(M_{\bar g})$ và $M_g^* y = M_{\bar g} y$.
:::

::: solution exr:sadj-derivative-adjoint
Cho $v \in D(D^*)$ và $w = D^* v$, nên $\int_0^1 \bar v u' = \int_0^1 \bar w u$ với mọi $u \in H^1(0, 1)$. Lấy $u \in C_c^\infty(0, 1)$, @lem:sadj-weak-derivative cho $v \in H^1(0, 1)$ với $v' = -w$. Với $u \in H^1(0, 1)$ tổng quát, tích phân từng phần cho
$$ \int_0^1 \bar v u' = \overline{v(1)} u(1) - \overline{v(0)} u(0) - \int_0^1 \bar v' u = \overline{v(1)} u(1) - \overline{v(0)} u(0) + \int_0^1 \bar w u , $$
nên $\overline{v(1)} u(1) = \overline{v(0)} u(0)$ với mọi $u \in H^1$. Lấy $u = x$ và $u = 1 - x$ cho $v(1) = v(0) = 0$. Đảo lại, mọi $v \in H^1_0$ thỏa đồng nhất thức với $w = -v'$. Vậy $D^* = -\frac{d}{dx}$ trên $H^1_0(0, 1)$.

Với $A_c = -i \frac{d}{dx}$ trên $C_c^\infty(0, 1)$, ta có $A_c^* = A_{\max} = -i D$ (@ex:sadj-momentum-adjoint), và theo @thm:sadj-closable, $\bar A_c = A_c^{**} = (-i D)^*$. Theo phần 3 của @prop:sadj-sum-product, $(-i D)^* = i D^*$, tức là $-i \frac{d}{dx}$ trên $H^1_0(0, 1)$.
:::

::: solution exr:sadj-real-spectrum
$\lVert x f \rVert \le \lVert f \rVert$, nên $A$ bị chặn, và nó là tự liên hợp theo @ex:sadj-multiplication-adjoint, vì $x$ là thực. Với $\lambda \notin [0, 1]$, hàm $\frac{1}{x - \lambda}$ bị chặn trên $(0, 1)$, và phép nhân với nó là nghịch đảo của $A - \lambda$. Với $\lambda \in [0, 1]$, cho $f_n$ là hàm chỉ thị của $(0, 1) \cap (\lambda - \frac{1}{n}, \lambda + \frac{1}{n})$. Khi đó $\lVert (A - \lambda) f_n \rVert \le \frac{1}{n} \lVert f_n \rVert$, nên $A - \lambda$ không có nghịch đảo bị chặn và $\lambda \in \sigma(A)$. Do đó $\sigma(A) = [0, 1]$. Nếu $(x - \lambda) f = 0$ hầu khắp nơi, thì $f = 0$ bên ngoài tập có độ đo 0 $\{ \lambda \}$, nên không có trị riêng nào. Hàm $f = 1$ không nằm trong ảnh của $A - \frac{1}{2}$, vì $(x - \frac{1}{2}) g = 1$ buộc $g = \frac{1}{x - 1/2}$, hàm này không bình phương khả tích gần $\frac{1}{2}$.
:::

::: solution exr:sadj-half-line-indices
1. Trên $(0, \infty)$, các chỉ số là $(1, 0)$ theo @ex:sadj-momentum-indices. Trên $(-\infty, 0)$, nghiệm $e^{x}$ của $-i u' = -i u$ bình phương khả tích và $e^{-x}$ thì không, nên các chỉ số là $(0, 1)$. Trong cả hai trường hợp $n_+ \ne n_-$, nên không có mở rộng tự liên hợp theo phần 3 của @thm:sadj-extensions.
2. Toán tử liên hợp là $-\frac{d^2}{dx^2}$ trên $H^2(0, \infty)$. Phương trình $-u'' = i u$ là $u'' = \omega^2 u$ với $\omega = \frac{1 - i}{\sqrt 2}$, có các nghiệm $e^{\pm \omega x}$. Vì $\operatorname{Re} \omega = \frac{1}{\sqrt 2} > 0$, chỉ $e^{-\omega x}$ bình phương khả tích, và nó nằm trong $H^2(0, \infty)$. Vậy $n_+ = 1$. Theo cùng cách, $-u'' = -i u$ là $u'' = \bar\omega^2 u$, và chỉ $e^{-\bar\omega x}$ bình phương khả tích, nên $n_- = 1$.
:::

::: solution exr:sadj-adjoint-graph
$\lVert J(x, y) \rVert^2 = \lVert y \rVert^2 + \lVert x \rVert^2$, và $J$ là toàn ánh, nên $J$ là unita, và $J^2 (x, y) = J(-y, x) = (-x, -y)$. Vì $J$ giữ các tích trong, $n \perp M$ khi và chỉ khi $J n \perp J M$, nên $(J M)^\perp = J (M^\perp)$.

Bây giờ $(y, w) \perp J \Gamma(A)$ có nghĩa là $\langle (y, w), (-A x, x) \rangle = 0$, tức là $\langle w, x \rangle = \langle y, A x \rangle$ với mọi $x \in D(A)$. Điều này nói đúng rằng $y \in D(A^*)$ và $A^* y = w$, vì $D(A)$ trù mật nên $w$ là duy nhất. Do đó $\Gamma(A^*) = (J \Gamma(A))^\perp$. Một phần bù trực giao là đóng, nên $A^*$ là đóng.
:::

::: solution exr:sadj-maximal
$B$ đối xứng, nên $B \subset B^*$. Theo quy tắc đầu tiên của @sec:sadj-adjoint, $B^* \subset A^* = A$. Vậy $B \subset B^* \subset A \subset B$, và tất cả bằng nhau.

Nếu $A \subset B$ là tự liên hợp, thì $B$ đối xứng và $A = B$. Toán tử đối xứng $\bar A_c$ trên $H^1_0(0, 1)$ (@exr:sadj-derivative-adjoint) nằm trong $A_\theta$ và khác với nó, vì $e^{i\theta x} \in D(A_\theta) \setminus H^1_0$, nên nó không tự liên hợp.
:::

::: solution exr:sadj-neumann-domain
Ở đây $A^* = -\frac{d^2}{dx^2}$ trên $H^2(0, 1)$, và $-u'' = i u$ là $u'' = \omega^2 u$, còn $-u'' = -i u$ là $u'' = \bar\omega^2 u$.

1. Vậy $K_\pm$ được sinh bởi $c_\pm$ và $s_\pm$. Đối với $x = \frac{1}{2}$, các hàm $c_\pm$ là chẵn và $s_\pm$ là lẻ, nên $\langle c_\pm, s_\pm \rangle = 0$. Vì $c_- = \overline{c_+}$ và $s_- = \overline{s_+}$, các chuẩn bằng nhau.
2. Đặt $\kappa_1 = \frac{\omega \sinh(\omega / 2)}{\bar\omega \sinh(\bar\omega / 2)}$ và $\kappa_2 = \frac{\omega \cosh(\omega / 2)}{\bar\omega \cosh(\bar\omega / 2)}$, là các thương của những số liên hợp phức với nhau, nên $|\kappa_1| = |\kappa_2| = 1$. Vì $c_+'(1) = \omega \sinh \frac{\omega}{2}$ và $s_+'(1) = \omega \cosh \frac{\omega}{2}$, các hàm $c_+ - \kappa_1 c_-$ và $s_+ - \kappa_2 s_-$ có đạo hàm $0$ tại $1$, và theo tính đối xứng, tại $0$. Cho $U c_+ = -\kappa_1 c_-$ và $U s_+ = -\kappa_2 s_-$, một ánh xạ unita. Khi đó $A_U$ nằm trong mở rộng Neumann, và cả hai là tự liên hợp, nên chúng bằng nhau theo @prop:sadj-maximal.
:::

::: solution exr:sadj-bounded-perturbation
$A + B$ đối xứng trên $D(A)$. Theo phần 3 của @prop:sadj-sum-product, $(A + B)^* = A^* + B^* = A + B$, nên $A + B$ là tự liên hợp, và $\sigma(A + B) \subset \mathbb{R}$ theo @prop:sadj-resolvent-bound. Với câu hỏi thứ hai: $-\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$ là tự liên hợp (@prop:sadj-laplacian), và phép nhân với một $q$ thực, liên tục, bị chặn là bị chặn và tự liên hợp (@ex:sadj-multiplication-adjoint). Vậy câu trả lời là có.
:::

::: solution exr:sadj-bounded-below
Phương trình là $u'' = (q - \lambda) u$ với $q - \lambda \ge -C - \lambda > 0$. Đặt $t^* = \sup \{ t : u > 0 \text{ trên } [0, t] \} > 0$. Trên $[0, t^*)$ ta có $u'' > 0$, nên $u'$ tăng và $u' \ge u'(0) = 1$, rồi $u \ge u(0) = 1$. Vậy $u$ không thể tới $0$, $t^* = \infty$, và $u \ge 1$ trên $[0, \infty)$. Do đó $u \notin L^2(0, \infty)$, và không phải mọi nghiệm của $\tau u = \lambda u$ đều bình phương khả tích. Khi đó theo phần 1 của @thm:sadj-weyl-alternative, không có $z \in \mathbb{C}$ nào mà mọi nghiệm đều bình phương khả tích, và đó là trường hợp điểm giới hạn.
:::

::: solution exr:sadj-inverse-square
Theo phần 1 của @thm:sadj-weyl-alternative, áp dụng tại đầu mút $0$, chỉ cần xét $z = 0$, tức là $-u'' + \frac{c}{x^2} u = 0$ trên $(0, 1)$. Hàm $x^a$ là nghiệm của nó khi $a (a - 1) = c$, điều này cho @eq:sadj-inverse-square-exponents. Một lũy thừa $x^a$ với $a$ thực nằm trong $L^2(0, 1)$ khi và chỉ khi $2a > -1$.

1. $c > -\frac{1}{4}$: các số mũ là thực và phân biệt, $x^{a_+}$ và $x^{a_-}$ sinh ra các nghiệm, và đoạn văn sau @prop:sadj-inverse-square cho thấy cả hai nằm trong $L^2(0, 1)$ đúng khi $c < \frac{3}{4}$.
2. $c = -\frac{1}{4}$: các nghiệm là $x^{1/2}$ và $x^{1/2} \log x$, và $\int_0^1 x \log^2 x \, dx = \frac{1}{4}$ là hữu hạn. Đường tròn giới hạn.
3. $c < -\frac{1}{4}$: $a_\pm = \frac{1}{2} \pm i \gamma$ với $\gamma = \sqrt{-\frac{1}{4} - c}$, và $|x^{a_\pm}| = x^{1/2}$. Các nghiệm thực $x^{1/2} \cos(\gamma \log x)$ và $x^{1/2} \sin(\gamma \log x)$ bình phương khả tích. Đường tròn giới hạn.

Vậy đầu mút $0$ ở trường hợp điểm giới hạn đúng khi $c \ge \frac{3}{4}$.
:::

::: solution exr:sadj-point-interaction
1. $A$ là tổng trực tiếp của các toán tử trên $C_c^\infty(-\infty, 0)$ và trên $C_c^\infty(0, \infty)$, và toán tử liên hợp và các không gian con khuyết của một tổng trực tiếp là các tổng trực tiếp. Theo @exr:sadj-half-line-indices, các chỉ số là $(1, 1) + (1, 1) = (2, 2)$.
2. Với $u, v \in D(A^*)$, hai lần tích phân từng phần trên mỗi nửa đường thẳng cho
$$ \langle v, A^* u \rangle - \langle A^* v, u \rangle = \overline{v(0+)} u'(0+) - \overline{v'(0+)} u(0+) - \overline{v(0-)} u'(0-) + \overline{v'(0-)} u(0-) . $$
Nếu $u$ và $v$ nằm trong $D(B_\alpha)$, biểu thức này là $\overline{v(0)} \alpha u(0) - \alpha \overline{v(0)} u(0) = 0$, vì $\alpha$ là thực. Vậy $B_\alpha$ đối xứng. Như với @eq:sadj-boundary-form-interval, ánh xạ $u \mapsto (u(0-), u'(0-), u(0+), u'(0+))$ đồng nhất $D(A^*) / D(\bar A)$ với $\mathbb{C}^4$. Hai điều kiện của $B_\alpha$ độc lập, nên $\dim D(B_\alpha) / D(\bar A) = 2$, và $B_\alpha$ là tự liên hợp theo phần 3 của @thm:sadj-extensions.
3. Các trị riêng là thực. Với $\lambda \ge 0$, không có nghiệm khác không nào trên nửa đường thẳng bình phương khả tích. Với $\lambda = -\kappa^2 < 0$, các nghiệm bình phương khả tích là $a e^{\kappa x}$ ở bên trái và $b e^{-\kappa x}$ ở bên phải. Tính liên tục cho $a = b$, và điều kiện bước nhảy cho $-2\kappa a = \alpha a$. Vậy $\kappa = -\frac{\alpha}{2} > 0$, trị riêng duy nhất là $-\frac{\alpha^2}{4}$, và hàm riêng là $e^{-\kappa |x|} = e^{\alpha |x| / 2}$.
:::

::: solution exr:sadj-two-intervals
1. Như trong @ex:sadj-momentum-adjoint, $A^* = -i \frac{d}{dx}$ trên các $u$ thuộc $H^1$ của mỗi khoảng. $K_+$ được sinh bởi $e^{-x}$ trên $(0, 1)$ và $e^{-x}$ trên $(2, 3)$, mỗi hàm được mở rộng bằng $0$, và $K_-$ theo cùng cách bởi $e^{x}$. Vậy các chỉ số là $(2, 2)$.
2. Với $u, v \in D(A^*)$, tích phân từng phần cho
$$ \langle v, A^* u \rangle - \langle A^* v, u \rangle = -i \big( \langle b_{\mathrm{out}}(v), b_{\mathrm{out}}(u) \rangle - \langle b_{\mathrm{in}}(v), b_{\mathrm{in}}(u) \rangle \big) , $$
với tích trong của $\mathbb{C}^2$, và $u \mapsto (b_{\mathrm{in}}(u), b_{\mathrm{out}}(u))$ đồng nhất $D(A^*) / D(\bar A)$ với $\mathbb{C}^4$. Với $U$ unita, dạng này triệt tiêu trên không gian con $b_{\mathrm{out}} = U b_{\mathrm{in}}$ có số chiều $2$, nên thu hẹp là tự liên hợp theo phần 3 của @thm:sadj-extensions. Đảo lại, một mở rộng tự liên hợp cho một không gian con $L \subset \mathbb{C}^4$ có số chiều $2$ mà trên đó $|b_{\mathrm{out}}| = |b_{\mathrm{in}}|$. Vậy $b_{\mathrm{in}}$ là đơn ánh trên $L$, nên đưa $L$ lên $\mathbb{C}^2$, và $U = b_{\mathrm{out}} \circ b_{\mathrm{in}}^{-1}$ là unita.
3. Các ma trận đường chéo $U = \operatorname{diag}(e^{i\theta_1}, e^{i\theta_2})$ cho các tổng $A_{\theta_1} \oplus A_{\theta_2}$. Các $U$ có đường chéo bằng $0$, với các phần tử $a$, $b$ có môđun $1$, cho $u(1) = a u(2)$ và $u(3) = b u(0)$, dán hai khoảng thành một vòng tròn có độ dài $2$.
:::

::: solution exr:sadj-astara
1. Theo @prop:sadj-adjoint-graph và $(J M)^\perp = J (M^\perp)$ (@exr:sadj-adjoint-graph), $\Gamma(A)^\perp = J^{-1} \Gamma(A^*) = \{ (-A^* y, y) : y \in D(A^*) \}$. Vì $A$ đóng, $\mathcal{H} \oplus \mathcal{H} = \Gamma(A) \oplus \Gamma(A)^\perp$, nên $(h, 0) = (x, A x) + (-A^* y, y)$ với một $x \in D(A)$ và một $y \in D(A^*)$ nào đó. Tọa độ thứ hai cho $y = -A x$, nên $A x \in D(A^*)$, tức là $x \in D(A^* A)$, và tọa độ thứ nhất cho $h = x + A^* A x$.
2. Nếu $h \perp D(A^* A)$, viết $h = x + A^* A x$ như trong phần 1. Khi đó $0 = \langle h, x \rangle = \lVert x \rVert^2 + \langle A x, A x \rangle$, nên $x = 0$ và $h = 0$. Với $x, x' \in D(A^* A)$, $\langle x', A^* A x \rangle = \langle A x', A x \rangle = \langle A^* A x', x \rangle$, và $\langle x, A^* A x \rangle = \lVert A x \rVert^2 \ge 0$.
3. Phần 1 nói rằng $\operatorname{ran}(A^* A + 1) = \mathcal{H}$. Theo @prop:sadj-real-point với $\lambda = -1$, toán tử đối xứng $A^* A$ là tự liên hợp.
:::

::: solution exr:sadj-punctured-laplacian
$|u|^2 = \frac{e^{-\sqrt 2 r}}{r^2}$, nên $\int_{\mathbb{R}^3} |u|^2 = 4\pi \int_0^\infty e^{-\sqrt 2 r} \, dr = 2\sqrt 2 \, \pi < \infty$. Với $r > 0$, $u$ trơn và $\Delta u = \frac{f''(r)}{r}$ với $f = e^{-\omega r}$, $f'' = \omega^2 f = -i f$, nên $-\Delta u = i u$ ở ngoài $0$. Với $\phi \in C_c^\infty(\mathbb{R}^3 \setminus \{0\})$, giá của $\phi$ tránh một hình cầu quanh $0$, và công thức Green ở đó cho $\langle u, -\Delta \phi \rangle = \langle -\Delta u, \phi \rangle = \langle i u, \phi \rangle$. Vậy $u \in D(A^*)$ và $A^* u = i u$, $u \ne 0$. Theo @cor:sadj-essential-criterion, $A$ không tự liên hợp cốt yếu. Các hàm thử của $C_c^\infty(\mathbb{R}^3)$ có thể khác không tại $0$, nơi $\Delta \frac{1}{r} = -4\pi \delta$, và chúng loại $u$ khỏi miền xác định của toán tử liên hợp.
:::

::: solution exr:sadj-weyl-1910
1. Theo chứng minh của @lem:sadj-weyl-circles, $Q_b(m) = -y P_b |m|^2 + 2 \operatorname{Re}(e m) + d$ và $c_b = \frac{\bar e}{y P_b}$. Hoàn thành bình phương, $-y P_b |m - c_b|^2 = -y P_b |m|^2 + 2 \operatorname{Re}(e m) - \frac{|e|^2}{y P_b}$, nên $Q_b(m) = -y P_b |m - c_b|^2 + \frac{|e|^2 + y P_b d}{y P_b}$. Vì $|e|^2 - a d = |e|^2 + y P_b d = \frac{1}{4}$ và $r_b = \frac{1}{2 y P_b}$, số hạng cuối là $\frac{1}{4 y P_b} = y P_b r_b^2$.
2. $m_\infty \in D_b$ với mọi $b$, nên $|m_\infty - c_b| \le r_b$, và phần 1 cho $0 \le Q_b(m_\infty) \le y P_b r_b^2 = \frac{1}{4 y P_b}$.
3. Trong trường hợp điểm giới hạn, $r_b = \frac{1}{2 y P_b} \to 0$, nên $P_b \to \infty$ và $Q_b(m_\infty) \to 0$ theo phần 2. Khi đó @eq:sadj-weyl-identity cho $y \int_0^b |\psi_{m_\infty}|^2 = \operatorname{Im} m_\infty - Q_b(m_\infty) \to \operatorname{Im} m_\infty$. Hơn nữa, $\varphi \notin L^2(0, \infty)$, vì $P_b \to \infty$. Các nghiệm bình phương khả tích lập thành một không gian con chứa $\psi_{m_\infty} \ne 0$ nhưng không chứa $\varphi$, nên nó có số chiều $1$.
4. Ở đây $m_\infty = -\omega$ và $\psi = e^{-\omega x}$, và $\operatorname{Im} m_\infty = \frac{1}{\sqrt 2} = \int_0^\infty e^{-\sqrt 2 x} \, dx$ (@chk:sadj-weyl).
:::

::: solution exr:sadj-von-neumann-1930
1. Cho $B$ là một mở rộng đối xứng đóng, nên $A \subset B \subset A^*$. Như trong phần 2 của chứng minh của @thm:sadj-extensions, $D(B) = D(A) \oplus M$, và @eq:sadj-boundary-form-deficiency cho thấy $M$ là đồ thị của một phép đẳng cự $W$ từ một không gian con $D_W \subset K_+$ vào $K_-$. Chuẩn đồ thị bằng $\sqrt 2$ lần chuẩn của $\mathcal{H}$ trên $K_+$ và trên $K_-$ riêng rẽ, nên $D_W$ đóng vì $D(B)$ đóng. Đảo lại, với một $W$ như vậy, dạng này triệt tiêu trên $\{ x + u + W u \}$ theo phép phân cực, và miền xác định này đóng.
2. Một mở rộng đối xứng thực sự có một mở rộng đối xứng đóng thực sự, là bao đóng của nó, và theo phần 1 điều này cần một phép đẳng cự từ một $D_W \ne 0$ nào đó vào $K_-$. Một phép đẳng cự như vậy tồn tại khi và chỉ khi $K_+ \ne 0$ và $K_- \ne 0$.
3. Theo @exr:sadj-half-line-indices, các chỉ số là $(1, 0)$. Vậy $n_- = 0$ và không có mở rộng đối xứng thực sự, và $n_+ \ne 0$, nên toán tử không tự liên hợp theo @thm:sadj-basic-criterion.
:::

::: solution exr:sadj-robin-compute
Một vòng lặp theo $h$ gọi `RobinEigenvalues(h, 3, 0.01)` cho các giá trị dưới đây.

1. Mỗi $\lambda_k$ tăng theo $h$. Tại $h = -2.5$, $-2$ và $-1.5$, trị riêng thứ hai là $-3.1543$, $0$ và $2.8543$, nên nó đi qua $0$ tại $h = -2$, nơi $F_o(0) = 1 + \frac{h}{2} = 0$.
2. Với $k = 1, 2, 3$, các giá trị $h \big( 1 - \lambda_k(h) / (k\pi)^2 \big)$ là $3.882$, $3.878$, $3.872$ tại $h = 100$, $3.988$ tại $h = 1000$ và $3.999$ tại $h = 10000$, nên chúng dần tới $4$. Điều kiện Robin tác động như một điều kiện Dirichlet ở khoảng cách $\frac{1}{h}$ bên ngoài mỗi đầu mút, nên $\lambda_k \approx \frac{(k\pi)^2}{(1 + 2/h)^2} \approx (k\pi)^2 (1 - \frac{4}{h})$.
3. Với $h = -10$, hai trị riêng đầu tiên là $-100.0181$ và $-99.9818$, và với $h = -20, -40$ cả hai là $-h^2$ tới bốn chữ số thập phân: các hàm riêng gần với $e^{h x}$ và $e^{h(1 - x)}$. Trị riêng thứ ba là $15.0716$, $12.1578$ và $10.9332$, và giảm về phía $\pi^2 = 9.8696$.
:::

::: solution exr:sadj-lean
Đây là nhận xét sau @def:sadj-self-adjoint: một toán tử tự liên hợp là đóng, vì nó bằng toán tử liên hợp của nó, vốn đóng theo @prop:sadj-adjoint-graph. Trong Mathlib, `A.IsClosed` nói rằng đồ thị của `A` là đóng.

```lean
import Mathlib

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (A : E →ₗ.[ℂ] E) (hA : IsSelfAdjoint A) : A.IsClosed :=
  hA.isClosed
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
