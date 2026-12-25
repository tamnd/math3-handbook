---
title: "Lời giải"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/solutions.md
source_hash: "923a1a3d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spbd-opening
1. $A \delta_0 = 2 \delta_0 - \delta_1 - \delta_{-1}$, nên $\langle \delta_0, A^2 \delta_0 \rangle = \lVert A \delta_0 \rVert^2 = 4 + 1 + 1 = 6$. Tích phân là $\int (2 - 2 \cos \theta)^2 \frac{d\theta}{2\pi} = 4 + 4 \cdot \frac12 = 6$, vì $\cos \theta$ có trung bình $0$ và $\cos^2 \theta$ có trung bình $\frac12$.
2. $U \delta_1 = e^{i\theta}$. Vì $|e^{i\theta}|^2 = 1$, $\langle \delta_1, p(A) \delta_1 \rangle = \int p(2 - 2\cos\theta) \frac{d\theta}{2\pi}$, nên độ đo là như nhau.
:::

::: answer chk:spbd-borel
1. $\langle x, p(A) x \rangle = p(3) \lVert x \rVert^2 = 4 p(3)$ với mọi đa thức, nên $\mu_x = 4 \delta_3$. Tương tự, $\mu_{y, x} = \langle y, x \rangle \delta_3$ với mọi $y$, nên $\langle y, f(A) x \rangle = f(3) \langle y, x \rangle$ và $f(A) x = f(3) x$.
2. Theo phần 2 của @thm:spbd-borel-calculus, $\lVert (f - g)(A) x \rVert^2 = \int_N |f - g|^2 \, d\mu_x = 0$ với mọi $x$.
:::

::: answer chk:spbd-pvm
1. $\mathbb{R}$ là hợp rời của $\Omega$ và $\mathbb{R} \setminus \Omega$, nên $I = E(\Omega) + E(\mathbb{R} \setminus \Omega)$. Nếu $\Omega \subseteq \Omega'$, thì $E(\Omega') = E(\Omega) + E(\Omega' \setminus \Omega)$, và $\langle x, E(\Omega' \setminus \Omega) x \rangle = \lVert E(\Omega' \setminus \Omega) x \rVert^2 \ge 0$.
2. $E((-\infty, \lambda])$ là $0$ với $\lambda < 0$, là phép chiếu lên $\mathbb{C} e_1$ với $0 \le \lambda < 1$, và là $I$ với $\lambda \ge 1$. Vậy giá trị là $0$, $1$ và $3$ trên ba miền này.
:::

::: answer chk:spbd-theorem
1. $\frac1n \in (\frac13, 1]$ với $n = 1, 2$, nên $E((\frac13, 1]) = P_1 + P_2$. $\frac1n < \frac1{10}$ với $n \ge 11$, và $0$ không thêm gì, nên $E([0, \frac1{10}))$ là phép chiếu lên bao tuyến tính đóng của các $e_n$ với $n \ge 11$.
2. $E(\mathbb{Q}) = M_{\chi_{\mathbb{Q}}} = 0$, vì $\mathbb{Q}$ có độ đo Lebesgue $0$.
:::

::: answer chk:spbd-multiplication
1. $p(A) x = (p(1), p(2), p(3))$, và bằng phép nội suy với các đa thức bậc $2$ (ma trận Vandermonde khả nghịch), mọi vectơ của $\mathbb{C}^3$ có dạng này. $\mu_x = \delta_1 + \delta_2 + \delta_3$.
2. Nếu $A x = \lambda x$, thì $p(A) x = p(\lambda) x$, nên không gian con cyclic là $\mathbb{C} x$. Vectơ $e_1 + e_2$ là một vectơ riêng ứng với trị riêng $1$, nên không gian con cyclic của nó là $\mathbb{C} (e_1 + e_2)$.
:::

::: answer chk:spbd-types
1. Nếu $A x = \lambda x$, thì $\mu_x = \lVert x \rVert^2 \delta_\lambda$, như trong @chk:spbd-borel, và độ đo này là điểm thuần túy.
2. Với $(v, u)$, độ đo phổ là $|v_1|^2 \delta_1 + |v_2|^2 \delta_2 + |u(t)|^2 \, dt$. Vậy $\mathcal{H}_{pp} = \mathbb{C}^2 \oplus 0$, $\mathcal{H}_{ac} = 0 \oplus L^2[0, 1]$ và $\mathcal{H}_{sc} = 0$.
:::

::: answer chk:spbd-normal
1. $E(\{i\})$ là phép chiếu lên bao tuyến tính của $e_2$ và $e_3$, và độ đo phổ của $(1, 1, 1)$ là $\delta_1 + 2 \delta_i$.
2. $\mathcal{F}^m e_1 = (-i)^m e_1$, nên $P_1 e_1 = \frac14 \sum_m i^m (-i)^m e_1 = e_1$. $\mathcal{F}^m e_2 = (-1)^m e_2$, nên $P_1 e_2 = \frac14 \sum_m (-i)^m e_2 = 0$.
:::

::: answer chk:spbd-computing
1. $\alpha_1 = \langle x, A x \rangle = \frac13 (1 + 2 + 3) = 2$. Khi đó $A x - 2 x = \frac{1}{\sqrt 3} (-1, 0, 1)$, nên $\beta_1 = \sqrt{2/3}$.
2. Không gian con cyclic của $(1, 1, 1)$ được sinh bởi $(1, 1, 0)$ và $(0, 0, 1)$ và có số chiều $2$. Vậy $q_1$ và $q_2$ tồn tại và $\beta_2 = 0$: quá trình bị ngắt ở bước $2$.
:::

::: solution exr:spbd-diagonal-matrix
$p(D) x$ có các phần tử $p(d_j) x_j$, nên $\langle x, p(D) x \rangle = \sum_j |x_j|^2 p(d_j)$, và theo nguyên lý duy nhất của @sec:spbd-borel, $\mu_x = \sum_j |x_j|^2 \delta_{d_j}$. Với $D = \operatorname{diag}(0, 1, 1, 3)$, đây là $|x_1|^2 \delta_0 + (|x_2|^2 + |x_3|^2) \delta_1 + |x_4|^2 \delta_3$. Vậy $\mu_x = \frac12 (\delta_1 + \delta_3)$ đúng khi $x_1 = 0$, $|x_2|^2 + |x_3|^2 = \frac12$ và $|x_4|^2 = \frac12$. Khi đó $E([1, 2]) = \chi_{[1, 2]}(D) = \operatorname{diag}(0, 1, 1, 0)$ và $E([1, 2]) x = (0, x_2, x_3, 0)$.
:::

::: solution exr:spbd-reflection
Với $\lambda \ne \pm 1$, $(R - \lambda)(R + \lambda) = (1 - \lambda^2) I$, nên $R - \lambda$ khả nghịch. Nếu $1 \notin \sigma(R)$, thì $R - I$ khả nghịch và $(R - I)(R + I) = 0$ cho $R = -I$. Vậy $1 \in \sigma(R)$, và tương tự $-1 \in \sigma(R)$. Trên $\{-1, 1\}$, hàm chỉ thị của $\{1\}$ bằng $\frac12 (1 + t)$, nên $E(\{1\}) = \frac12 (I + R)$ và $E(\{-1\}) = \frac12 (I - R)$. Với $u = \chi_{[0, 1]}$, $E(\{1\}) u = \frac12 \chi_{[-1, 1]}$ và $E(\{-1\}) u = \frac12 (\chi_{[0, 1]} - \chi_{[-1, 0]})$, cả hai có bình phương chuẩn $\frac12$. Vậy $\mu_u = \frac12 (\delta_1 + \delta_{-1})$.
:::

::: solution exr:spbd-square-root
Với $\lambda < 0$, $\lVert (A - \lambda) x \rVert \lVert x \rVert \ge \langle x, (A - \lambda) x \rangle \ge |\lambda| \lVert x \rVert^2$, nên $A - \lambda$ bị chặn dưới. Ảnh của nó đóng, và phần bù trực giao của ảnh là $\ker (A - \lambda) = 0$. Vậy $\sigma(A) \subseteq [0, \infty)$, và $f(t) = \sqrt t$ là một hàm Borel thực bị chặn ở đó. Theo phần 1 của @thm:spbd-borel-calculus, $f(A)^* = \overline{f}(A) = f(A)$ và $f(A)^2 = (f^2)(A) = A$, và $\langle x, f(A) x \rangle = \int \sqrt t \, d\mu_x \ge 0$. Vì $f$ liên tục, $f(A)$ là toán tử của @thm:gelf-functional-calculus, căn bậc hai của @prop:gelf-square-root.

Với một đa thức $p$, $p(\sqrt A) = (p \circ f)(A)$ theo phần 1, nên độ đo phổ $\nu_x$ của $x$ đối với $\sqrt A$ thỏa mãn $\int p \, d\nu_x = \int p(\sqrt t) \, d\mu_x(t)$. Do đó $\nu_x(\Omega) = \mu_x(\{ t : \sqrt t \in \Omega \})$, ảnh của $\mu_x$ qua $t \mapsto \sqrt t$.
:::

::: solution exr:spbd-multiplication-measure
$\langle u, p(M_g) u \rangle = \int_0^1 p(t^2) |u(t)|^2 \, dt$. Đặt $\lambda = t^2$, $dt = d\lambda / (2 \sqrt \lambda)$. Với $u = 1$, độ đo phổ có mật độ $\frac{1}{2 \sqrt \lambda}$ trên $(0, 1]$, và với $u(t) = t$, nó có mật độ $\lambda \cdot \frac{1}{2 \sqrt \lambda} = \frac{\sqrt \lambda}{2}$. Ánh xạ $\Omega \mapsto M_{\chi_\Omega \circ g}$ là một độ đo giá trị phép chiếu với $\int \lambda \, dE = M_g$, nên theo tính duy nhất trong @thm:spbd-spectral, nó là độ đo của $M_g$. Vậy $E([0, \frac14]) = M_{\chi_{[0, 1/4]} \circ g} = M_{\chi_{[0, 1/2]}}$.
:::

::: solution exr:spbd-pvm-integral
Viết $\mu^E_{x, y}(\Omega) = \langle x, E(\Omega) y \rangle$, một độ đo phức. Hai biểu diễn của một hàm đơn giản $s$ có một phân hoạch mịn hơn chung, một phân hoạch hữu hạn thành các tập Borel $\Omega_i$ mà trên mỗi tập đó $s$ là hằng. Theo tính cộng tính hữu hạn của $E$, cả hai tổng bằng $\sum_i s(\Omega_i) E(\Omega_i)$, nên $\int s \, dE$ được định nghĩa tốt, và nó tuyến tính. Với một phân hoạch chung, $s = \sum a_i \chi_{\Omega_i}$ và $r = \sum b_i \chi_{\Omega_i}$, và $E(\Omega_i) E(\Omega_k) = E(\Omega_i \cap \Omega_k)$ bằng $0$ với $i \ne k$. Vậy $(\int s \, dE)(\int r \, dE) = \sum a_i b_i E(\Omega_i) = \int s r \, dE$, và $(\int s \, dE)^* = \int \overline{s} \, dE$ vì mỗi $E(\Omega_i)$ tự liên hợp. Các vectơ $E(\Omega_i) x$ trực giao với nhau, nên
$$ \Big\lVert \sum_i a_i E(\Omega_i) x \Big\rVert^2 = \sum_i |a_i|^2 \lVert E(\Omega_i) x \rVert^2 = \int |s|^2 \, d\mu^E_x , $$
và $\lVert \int s \, dE \rVert \le \sup |s|$. Ngoài ra, $\langle x, (\int s \, dE) y \rangle = \sum_i a_i \mu^E_{x, y}(\Omega_i) = \int s \, d\mu^E_{x, y}$.

Một hàm Borel bị chặn $f$ là một giới hạn đều của các hàm đơn giản $s_n$: cắt miền giá trị của $f$ thành các hình vuông cạnh $\frac1n$. Khi đó $\lVert \int s_n \, dE - \int s_m \, dE \rVert \le \sup |s_n - s_m| \to 0$, nên các toán tử hội tụ theo chuẩn, và giới hạn không phụ thuộc vào dãy, vì có thể xen kẽ hai dãy. Mọi đồng nhất thức ở trên chuyển qua giới hạn được, vì cả hai vế liên tục dưới hội tụ đều. Toán tử là duy nhất, vì $\langle x, T y \rangle$ với mọi $x, y$ xác định $T$.
:::

::: solution exr:spbd-support
Phần 1. Cho $\lambda$ nằm ngoài giá, nên $E(I) = 0$ với một khoảng $I = (\lambda - \varepsilon, \lambda + \varepsilon)$. Cho $h(t) = (\lambda - t)^{-1}$ bên ngoài $I$ và $h = 0$ trên $I$, nên $|h| \le \frac1\varepsilon$. Theo @prop:spbd-pvm-integral, $(\int h \, dE)(\lambda - A) = \int h(t) (\lambda - t) \, dE = E(\mathbb{R} \setminus I) = I$, và phía bên kia cũng vậy. Vậy $\lambda \notin \sigma(A)$. Ngược lại, cho $\lambda$ nằm trong giá và $I_n = (\lambda - \frac1n, \lambda + \frac1n)$. Khi đó $E(I_n) \ne 0$; chọn một vectơ đơn vị $x_n$ trong ảnh của nó. Khi đó $\mu^E_{x_n}(\mathbb{R} \setminus I_n) = \lVert E(\mathbb{R} \setminus I_n) E(I_n) x_n \rVert^2 = 0$, và theo @eq:spbd-pvm-norm
$$ \lVert (A - \lambda) x_n \rVert^2 = \int_{I_n} |t - \lambda|^2 \, d\mu^E_{x_n} \le \frac{1}{n^2} . $$
Vậy $\lambda$ là một trị riêng xấp xỉ và nằm trong $\sigma(A)$.

Phần 2. $\lVert (A - \lambda) x \rVert^2 = \int |t - \lambda|^2 \, d\mu^E_x$ bằng $0$ đúng khi $\mu^E_x(\mathbb{R} \setminus \{\lambda\}) = 0$, tức là khi $E(\{\lambda\}) x = x$. Vậy $\ker(A - \lambda)$ là ảnh của $E(\{\lambda\})$.
:::

::: solution exr:spbd-semicircle
$\int_0^\pi 2 \sin n\theta \sin m\theta \, \frac{d\theta}{\pi} = \delta_{nm}$, nên các hàm $\sqrt 2 \sin n\theta$ là trực chuẩn. Chúng đầy đủ: mở rộng $f \in L^2(0, \pi)$ thành một hàm lẻ trên $(-\pi, \pi)$; chuỗi Fourier của nó (@thm:hilb-parseval) chỉ có các số hạng $\sin n\theta$, $n \ge 1$. Vậy $U$ là unita. Dịch chỉ số và dùng $u(0) = 0$,
$$ \sum_n \big( u(n + 1) + u(n - 1) \big) \sin n\theta = \sum_m u(m) \big( \sin (m - 1)\theta + \sin (m + 1)\theta \big) = 2 \cos \theta \sum_m u(m) \sin m\theta , $$
và điều này cho $U A U^{-1} = M_{2 - 2\cos\theta}$. Vì $U \delta_1 = \sqrt 2 \sin \theta$,
$$ \langle \delta_1, p(A) \delta_1 \rangle = \int_0^\pi p(2 - 2 \cos \theta) \, \frac{2 \sin^2 \theta \, d\theta}{\pi} = \int_0^4 p(\lambda) \frac{\sqrt{\lambda (4 - \lambda)}}{2\pi} \, d\lambda , $$
với $\lambda = 2 - 2 \cos \theta$, $d\lambda = 2 \sin \theta \, d\theta$ và $\sin \theta = \frac12 \sqrt{\lambda (4 - \lambda)}$. Về phía $A$: $A \delta_1 = 2 \delta_1 - \delta_2$ và $A^2 \delta_1 = 5 \delta_1 - 4 \delta_2 + \delta_3$, nên các mômen là $1$, $\langle \delta_1, A \delta_1 \rangle = 2$, $\lVert A \delta_1 \rVert^2 = 5$ và $\langle A \delta_1, A^2 \delta_1 \rangle = 10 + 4 = 14$. Về phía độ đo, viết $\lambda = 2 + s$ với $s = -2 \cos \theta$. Dưới $2 \sin^2 \theta \, d\theta / \pi$, các mômen của $s$ bậc $1, 2, 3$ là $0, 1, 0$, nên các mômen của $\lambda$ là $1$, $2$, $4 + 1 = 5$ và $8 + 3 \cdot 2 = 14$.
:::

::: solution exr:spbd-arcsine-moments
Với $\lambda = 4 \sin^2 \varphi$, $\varphi \in (0, \frac\pi2)$, ta có $d\lambda = 8 \sin \varphi \cos \varphi \, d\varphi$ và $\sqrt{\lambda (4 - \lambda)} = 4 \sin \varphi \cos \varphi$, nên mật độ trở thành $\frac{2}{\pi} \, d\varphi$. Do đó
$$ \int_0^4 \lambda^k \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} = \frac{2}{\pi} 4^k \int_0^{\pi/2} \sin^{2k} \varphi \, d\varphi = \frac2\pi 4^k \cdot \frac\pi2 \binom{2k}{k} 4^{-k} = \binom{2k}{k} . $$
Với $k = 0$, điều này nói rằng khối lượng toàn phần bằng $1$.
:::

::: solution exr:spbd-multiplicity
$p(M_x) 1 = p$, và các đa thức trù mật trong $C[0, 1]$ theo chuẩn đều, do đó trong $L^2[0, 1]$. Vậy $1$ là cyclic. Với $A = M_x \oplus M_x$, $p(A)(f, g) = (p f, p g)$ và
$$ \langle (\overline{g}, -\overline{f}), (p f, p g) \rangle = \int_0^1 g p f \, dt - \int_0^1 f p g \, dt = 0 . $$
Nếu $(f, g) \ne 0$, thì $(\overline{g}, -\overline{f}) \ne 0$, nên không gian con cyclic của $(f, g)$ không phải là toàn không gian. Cả hai toán tử có phổ $[0, 1]$, và cả hai thuần túy liên tục tuyệt đối, vì độ đo phổ của $(f, g)$ là $(|f|^2 + |g|^2) \, dt$. Một toán tử unita $V$ với $V M_x V^{-1} = A$ sẽ thỏa mãn $p(A) V 1 = V p(M_x) 1$, nên $V 1$ sẽ là cyclic đối với $A$.
:::

::: solution exr:spbd-spectrum-supports
Cho $S$ là bao đóng của hợp các giá. Nếu $E(U) = 0$ với một tập mở $U$, thì $\mu_x(U) = \lVert E(U) x \rVert^2 = 0$, nên theo @prop:spbd-support, mỗi giá nằm trong $\sigma(A)$, và $S \subseteq \sigma(A)$. Ngược lại, cho $\lambda \in \sigma(A)$ và $I$ là một khoảng mở quanh $\lambda$. Khi đó $E(I) \ne 0$, nên $\mu_x(I) > 0$ với một $x$ nào đó, và giá của $\mu_x$ gặp $I$. Vậy $\lambda \in S$.

Cho $\mathcal{H}$ khả li, và lấy $x = \sum_n x_n$ với các $x_n$ của @lem:spbd-cyclic-decomposition, $\lVert x_n \rVert = 2^{-n}$. Các không gian con $\mathcal{H}_{x_n}$ trực giao với nhau và rút gọn $A$, nên $\mu_x = \sum_n \mu_{x_n}$. Nếu $\mu_x(I) = 0$ với một tập mở $I$, thì $E(I) x_n = 0$ với mọi $n$. Vì $E(I)$ giao hoán với $A$, $E(I) p(A) x_n = p(A) E(I) x_n = 0$, nên $E(I)$ triệt tiêu trên mọi $\mathcal{H}_{x_n}$ và $E(I) = 0$. Do đó giá của $\mu_x$ là giá của $E$, tức là $\sigma(A)$. Với toán tử đồng nhất trên $\mathbb{C}^2$, $p(I) x = p(1) x$, nên không vectơ nào là cyclic.
:::

::: solution exr:spbd-cantor-singular
$\mu_c(\{a\}) = F(a) - F(a^-) = 0$ vì $F$ liên tục. $F$ là hằng trên mỗi khoảng mở $J$ bị bỏ đi trong cách dựng tập Cantor $C$, nên $\mu_c(J) = 0$, và $\mu_c([0, 1] \setminus C) = 0$ theo tính cộng tính đếm được. Vì $\mu_c([0, 1]) = F(1) - F(0) = 1$, $\mu_c(C) = 1$. Các khoảng bị bỏ đi có tổng độ dài $\sum_{k \ge 1} 2^{k-1} 3^{-k} = 1$, nên $C$ có độ đo Lebesgue $0$. Vậy $\mu_c$ liên tục và kỳ dị.

Với phép nhân với $x$ trên $L^2(\mu_c)$, độ đo phổ của $u$ là $|u|^2 \mu_c$. Nó không có nguyên tử và tập trung trên tập $C$ có độ đo Lebesgue không, nên mọi vectơ nằm trong $\mathcal{H}_{sc}$. Vectơ $1$ là cyclic, vì các đa thức trù mật trong $C[0, 1]$ và $C[0, 1]$ trù mật trong $L^2(\mu_c)$. Lập luận của @exr:spbd-spectrum-supports khi đó cho thấy phổ là giá của $\mu_1 = \mu_c$. Giá này là $C$: mỗi điểm của $C$ nằm, với mọi $k$, trong một trong $2^k$ khoảng có độ dài $3^{-k}$ của bước thứ $k$, và khoảng đó có khối lượng $2^{-k}$.
:::

::: solution exr:spbd-rank-one
$\langle v, B_c u \rangle = \langle v, x u \rangle + c \langle 1, u \rangle \langle v, 1 \rangle = \langle B_c v, u \rangle$, vì $c$ thực; $B_c$ bị chặn vì $c \langle 1, \cdot \rangle 1$ có hạng một. Nếu $B_c u = \lambda u$, thì
$$ (\lambda - x) u(x) = c \langle 1, u \rangle . $$
Với $\lambda \in [0, 1]$ và $\langle 1, u \rangle \ne 0$, điều này cho $u = c \langle 1, u \rangle / (\lambda - x)$, không nằm trong $L^2[0, 1]$. Vậy $\langle 1, u \rangle = 0$, khi đó $(\lambda - x) u = 0$ hầu khắp nơi, và $u = 0$.

Với $\lambda \notin [0, 1]$, cùng phương trình đó cho thấy mọi vectơ riêng là một bội của $u = 1/(\lambda - x)$, và $u$ là một vectơ riêng đúng khi $c \langle 1, u \rangle = 1$, tức là $c \log \frac{\lambda}{\lambda - 1} = 1$, cho $\lambda = 1/(1 - e^{-1/c})$. Hàm $h(\lambda) = \log \frac{\lambda}{\lambda - 1}$ giảm từ $+\infty$ xuống $0$ trên $(1, \infty)$ và từ $0$ xuống $-\infty$ trên $(-\infty, 0)$. Vậy với $c > 0$ có đúng một nghiệm, trong $(1, \infty)$, và với $c < 0$ có đúng một nghiệm, trong $(-\infty, 0)$.

Theo @prop:spbd-support, $E(\{\lambda\})$ là phép chiếu lên $\mathbb{C} u$, nên $\mu_1(\{\lambda\}) = |\langle u, 1 \rangle|^2 / \lVert u \rVert^2$. Ở đây $\langle u, 1 \rangle = \frac1c$, và $\lVert u \rVert^2 = \int_0^1 \frac{dx}{(\lambda - x)^2} = \frac{1}{\lambda - 1} - \frac{1}{\lambda} = \frac{1}{\lambda (\lambda - 1)}$. Vậy nguyên tử có khối lượng $\lambda (\lambda - 1) / c^2$.
:::

::: solution exr:spbd-normal-parts
$T^* T - T T^* = 2 i (B C - C B)$, nên $B C = C B$. Cho $K = \sigma(B) \times \sigma(C) \subseteq \mathbb{C}$.

*Các phép chiếu giao hoán.* $C$ giao hoán với $B$, nên theo phần 4 của @thm:spbd-borel-calculus, nó giao hoán với mỗi $E_B(\Omega)$. Áp dụng cho $C$, cùng phần đó cho thấy $E_B(\Omega)$ giao hoán với mỗi $E_C(\Omega')$.

*Một phép tính liên tục trên $K$.* Các tích $P_{ij} = E_B(\Omega_i) E_C(\Omega'_j)$ là các phép chiếu trực giao, $P_{ij} P_{kl} = 0$ với $(i, j) \ne (k, l)$, và $\sum_{i, j} P_{ij} = I$. Vậy $\lVert \sum_{i, j} c_{ij} P_{ij} \rVert \le \max_{i, j} |c_{ij}|$, vì $\lVert \sum c_{ij} P_{ij} x \rVert^2 = \sum |c_{ij}|^2 \lVert P_{ij} x \rVert^2$. Với $f \in C(K)$ và độ mịn $\delta$, cho $S_\delta(f) = \sum_{i, j} f(s_i, t_j) P_{ij}$. Hai tổng như vậy khác một tổng trên một phân hoạch mịn hơn chung nhiều nhất một lượng bằng dao động của $f$ trên các tập có đường kính $2\delta$, và lượng này dần tới $0$ theo tính liên tục đều. Vậy $S_\delta(f)$ có một giới hạn theo chuẩn $\Phi(f)$ khi $\delta \to 0$, không phụ thuộc vào các lựa chọn. Trên một phân hoạch chung, các tổng được cộng và nhân theo từng hệ số, nên $\Phi$ tuyến tính và nhân tính với $\Phi(\overline{f}) = \Phi(f)^*$, $\Phi(1) = I$ và $\lVert \Phi(f) \rVert \le \lVert f \rVert_\infty$. Với $f(z) = \operatorname{Re} z$, $S_\delta(f) = \sum_i s_i E_B(\Omega_i) \to B$ theo @eq:spbd-riemann, và tương tự $\Phi(\operatorname{Im} z) = C$, nên $\Phi(z) = T$.

*Độ đo.* Theo nhận xét sau @thm:spbd-borel-calculus, $\Phi$ mở rộng tới $B_b(K)$ với các phần 1 đến 3. Như trong phép chứng minh của @thm:spbd-spectral, $E(\Omega) = \Phi(\chi_{\Omega \cap K})$ là một độ đo giá trị phép chiếu trên $\mathbb{C}$, và $T = \int z \, dE$.

*Giá.* Cho $z_0 \notin \sigma(T)$, cho $r \lVert (T - z_0)^{-1} \rVert < 1$, và cho $D$ là đĩa mở bán kính $r$ tâm $z_0$. Với $x$ trong ảnh của $E(D)$, @eq:spbd-pvm-norm cho $\lVert (T - z_0) x \rVert^2 = \int_D |z - z_0|^2 \, d\mu^E_x \le r^2 \lVert x \rVert^2$, nên $\lVert x \rVert \le \lVert (T - z_0)^{-1} \rVert \, r \lVert x \rVert$, và $x = 0$. Vậy $E(D) = 0$. Một họ đếm được các đĩa như vậy phủ $\mathbb{C} \setminus \sigma(T)$, nên $E(\mathbb{C} \setminus \sigma(T)) = 0$. Phần còn lại về giá và tính duy nhất suy ra như trong phép chứng minh ở @sec:spbd-normal, vốn chỉ dùng độ đo $E$.
:::

::: solution exr:spbd-powers
$f_n(t) = t^n$ dần tới $\chi_{\{1\}}$ theo từng điểm trên $[0, 1]$ với $|f_n| \le 1$, nên theo phần 3 của @thm:spbd-borel-calculus, $A^n x \to E(\{1\}) x$ với mọi $x$. Nếu $1$ không phải là một điểm giới hạn của $\sigma(A)$, thì $\sigma(A) \setminus \{1\} \subseteq [0, r]$ với $r < 1$, và @eq:spbd-pvm-norm cho $\lVert A^n - E(\{1\}) \rVert \le r^n$. Nếu $1$ là một điểm giới hạn, thì với mỗi $n$ có $\lambda \in \sigma(A)$, $\lambda \ne 1$, với $\lambda^n > \frac12$, và một khoảng mở $I \ni \lambda$ không chứa $1$ với $t^n > \frac12$ trên $I$. Vì $E(I) \ne 0$ (@prop:spbd-support), một vectơ đơn vị $x$ trong ảnh của nó có $\lVert (A^n - E(\{1\})) x \rVert^2 = \int_I t^{2n} \, d\mu_x \ge \frac14$. Vậy sự hội tụ không phải là theo chuẩn. Với $M_x$, $E(\{1\}) = 0$: $M_x^n \to 0$ mạnh, trong khi $\lVert M_x^n \rVert = 1$. Với một phép chiếu $P$, $P^n = P = E(\{1\})$.
:::

::: solution exr:spbd-von-neumann
$F(\{1\})$ là phép chiếu lên $\ker(V - 1)$, theo lập luận của phần 2 của @prop:spbd-support cho toán tử chuẩn tắc $V$, và hạt nhân này là $0$ vì $1 - V$ đơn ánh. Với $z = e^{i\theta}$, $0 < \theta < 2\pi$, $h(z) = i (1 + z)/(1 - z) = -\cot \frac\theta2$, nên $h$ là một phép đồng phôi từ $\mathbb{T} \setminus \{1\}$ lên $\mathbb{R}$. Nghịch ảnh của các tập Borel rời nhau qua $h$ là các tập Borel rời nhau, nên $E$ thừa hưởng @eq:spbd-pvm từ $F$, và $E(\mathbb{R}) = F(\mathbb{T} \setminus \{1\}) = I - F(\{1\}) = I$.

Cho $x \in D(A)$, nên $x = (1 - V) y$ và $A x = i (1 + V) y$. Theo @prop:spbd-pvm-integral,
$$ \langle x, A x \rangle = \int \overline{(1 - z)} \, i (1 + z) \, d\mu^F_y = \int |1 - z|^2 h(z) \, d\mu^F_y , $$
và $d\mu^F_x = |1 - z|^2 \, d\mu^F_y$ theo @eq:spbd-pvm-norm áp dụng cho $\chi_\Omega (1 - z)$. Vậy $\langle x, A x \rangle = \int h \, d\mu^F_x = \int \lambda \, d\mu^E_x$, vì $\mu^E_x$ là ảnh của $\mu^F_x$ qua $h$. Tích phân hội tụ tuyệt đối, vì $|1 - z|^2 |h(z)| = |1 - z| |1 + z| \le 2$.
:::

::: solution exr:spbd-riesz-monotone
Với mỗi $x$, $\langle x, S_n x \rangle$ giảm và $\ge 0$, nên nó hội tụ. Với $m \ge n$ cho $D = S_n - S_m$, nên $0 \le D \le S_1$. Bất đẳng thức Cauchy-Schwarz cho dạng $\langle u, D v \rangle$ cho
$$ \lVert D x \rVert^4 = \langle D x, D x \rangle^2 \le \langle x, D x \rangle \langle D x, D^2 x \rangle \le \langle x, D x \rangle \lVert S_1 \rVert^3 \lVert x \rVert^2 , $$
và vế phải dần tới $0$. Vậy $S_n x$ là một dãy Cauchy và $S_n$ hội tụ mạnh.

Các đa thức $p_n$ giảm trên $\sigma(A)$ và $\ge 0$ ở đó, nên $p_n(A)$ giảm và $\ge 0$ theo @thm:gelf-functional-calculus, và $E(t)$ tồn tại. Theo phần 3 của @thm:spbd-borel-calculus, $p_n(A) \to \chi_{(-\infty, t]}(A)$ mạnh. Vậy $E(t) = E((-\infty, t])$ với độ đo giá trị phép chiếu $E$ của $A$: nó là một phép chiếu và không phụ thuộc vào lựa chọn. Nó tăng theo $t$, và nó liên tục phải vì $E((t, t_k]) x \to 0$ với $t_k \downarrow t$, theo @eq:spbd-pvm. Với một phân hoạch $t_0 < \dots < t_m$ có $t_0 < \min \sigma(A)$, $t_m \ge \max \sigma(A)$ và $\lambda_j \in [t_{j-1}, t_j]$, đặt $s = \sum_j \lambda_j \chi_{(t_{j-1}, t_j]}$. Khi đó $\sum_j \lambda_j (E(t_j) - E(t_{j-1})) = \int s \, dE$, và theo @eq:spbd-pvm-norm
$$ \Big\lVert A - \int s \, dE \Big\rVert \le \sup_{\sigma(A)} |\lambda - s(\lambda)| \le \max_j (t_j - t_{j-1}) . $$
Riesz tránh dùng độ đo: nếu $p_n \downarrow f$ và $q_m \downarrow g$ trên $\sigma(A)$ với $f \le g$, thì theo định lý Dini, $p_n \le q_m + \varepsilon$ trên $\sigma(A)$ với $n$ lớn, nên $\lim p_n(A) \le \lim q_m(A)$. Điều này trực tiếp cho tính độc lập và tính đơn điệu, và cho $E(t)^2 = E(t)$ từ $p_n^2 \downarrow \chi_{(-\infty, t]}$.
:::

::: solution exr:spbd-moments-compute
Khai triển $A^k = (-1)^k S^{-k} (1 - S)^{2k}$ như trong @sec:spbd-computing cho $v_k(j) = (-1)^j \binom{2k}{k + j}$, nên $v_k(0) = \binom{2k}{k}$. Vectơ $v_k$ triệt tiêu với $|j| > k$, nên cửa sổ $\{-31, \dots, 31\}$ không thay đổi gì với $k \le 30$, và phần tử lớn nhất $\binom{60}{30} \approx 1.18 \cdot 10^{17}$ vừa trong số nguyên 64 bit. Phép tính bằng số nguyên là phép tính của @alg:spbd-moments.

Vectơ dấu phẩy động sai lần đầu tại $k = 29$, ở các vị trí $\pm 3$ và $\pm 5$. Với $k \le 28$, các đầu vào $v_{k-1}(j)$ là các số nguyên có giá trị tuyệt đối nhiều nhất $\binom{54}{27} < 2^{51}$. Dù bước này lập $2 v(j) - v(j - 1) - v(j + 1)$ theo thứ tự nào, mọi kết quả trung gian là một số nguyên có giá trị tuyệt đối nhiều nhất $4 \cdot 2^{51} = 2^{53}$, và các số nguyên như vậy là các số double, nên mỗi phép toán là chính xác. Tại $k = 29$, các đầu vào vẫn chính xác, nhưng $\binom{58}{26}$ là số lẻ có $55$ bit và $\binom{58}{24}$ là số lẻ có $54$ bit. Không số double nào bằng chúng, nên mọi thứ tự của các phép cộng đều cho một giá trị sai. Phần tử ở tâm $\binom{58}{29}$ có $51$ bit có nghĩa và vẫn đúng; tại $k = 30$, phần tử ở tâm phụ thuộc vào thứ tự, vì một tổng trung gian có thể vượt $2^{53}$ và bị làm tròn. Theo thứ tự $(2 v(0) - v(-1)) - v(1)$, kết quả nhỏ hơn giá trị đúng $16$.
:::

::: solution exr:spbd-lean-real-spectrum
`H →L[ℂ] H` là một C*-đại số trong Mathlib, theo một instance trong tệp `Mathlib.Analysis.CStarAlgebra.ContinuousLinearMap`, nên bổ đề áp dụng trực tiếp cho nó. Lấy phần ảo của $z = \operatorname{Re} z$ cho $\operatorname{Im} z = 0$.

```lean
import Mathlib.Analysis.CStarAlgebra.Spectrum
import Mathlib.Analysis.CStarAlgebra.ContinuousLinearMap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- A point of the spectrum of a self-adjoint operator equals its real part. -/
theorem spectrum_eq_re_of_selfAdjoint {A : H →L[ℂ] H} (hA : IsSelfAdjoint A) {z : ℂ}
    (hz : z ∈ spectrum ℂ A) : z = (z.re : ℂ) :=
  hA.mem_spectrum_eq_re hz

/-- So its imaginary part is zero. -/
theorem spectrum_im_eq_zero_of_selfAdjoint {A : H →L[ℂ] H} (hA : IsSelfAdjoint A) {z : ℂ}
    (hz : z ∈ spectrum ℂ A) : z.im = 0 := by
  have h := congrArg Complex.im (hA.mem_spectrum_eq_re hz)
  simpa using h
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
