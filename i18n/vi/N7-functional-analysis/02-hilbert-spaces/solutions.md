---
title: Lời giải
source: content/N7-functional-analysis/02-hilbert-spaces/solutions.md
source_hash: "fbf9e7d6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hilb-examples
1. $\lVert x \rVert^2 = \sum_{k \ge 1} 4^{-k} = \frac13$, nên $\lVert x \rVert = \frac{1}{\sqrt3}$. Và $\langle x, y \rangle = \overline{x_1} \cdot 1 = \frac12$.
2. $f' = 1$ trên $(0, \frac12)$ và $f' = -1$ trên $(\frac12, 1)$, nên $\lVert f \rVert^2 = 1$. Chặn trên cho $|f(\frac12)| \le \sqrt{\frac14} \cdot 1 = \frac12$, và $f(\frac12) = \frac12$, nên đẳng thức xảy ra. Thật ra $f = 2 G_{1/2}$ với $G_{1/2}$ của @ex:hilb-green.
3. $f(1) = 1 \ne 0$.
:::

::: answer chk:hilb-parallelogram
1. $x + y = (4, 1)$ và $x - y = (-2, 3)$, nên vế trái là $17 + 13 = 30$. Vế phải là $2 (5 + 10) = 30$.
2. $\langle x, y \rangle = \frac14 (25 - 9) = 4$.
3. Không, mặt cầu đơn vị của nó là một hình vuông. Cặp $e_1, e_2$ cho $1 + 1$ so với $2 + 2$ trong đẳng thức, nên theo @thm:hilb-jordan-von-neumann chuẩn này không sinh bởi tích trong nào.
:::

::: answer chk:hilb-projection
1. Trung bình của các tọa độ là $\frac13$, nên $P x = (\frac23, -\frac13, -\frac13)$ và $x - P x = (\frac13, \frac13, \frac13)$. Khoảng cách là $\frac{1}{\sqrt3}$.
2. $P f = \mathbf{1}_{(1/2, 1]}$, và khoảng cách là $\lVert \mathbf{1}_{[0, 1/2]} \rVert = \frac{1}{\sqrt2}$.
3. Không. Theo @prop:hilb-perp-perp, $M$ trù mật, nhưng nó không nhất thiết đóng. Không gian con $D$ của @ex:hilb-l2-hyperplanes có $D^\perp = \{0\}$ và $D \ne \ell^2$. Nếu $M$ đóng, thì $M = \overline M = H$.
:::

::: answer chk:hilb-riesz
1. $y = (2, -1, 2)$ và $\lVert f \rVert = \lVert y \rVert = 3$.
2. $y = (1, 1 - i)$, vì $\langle y, z \rangle = z_1 + \overline{(1 - i)} z_2$. Và $\lVert f \rVert = \sqrt{1 + 2} = \sqrt3$.
3. $\lVert \delta_{1/3} \rVert = \sqrt{\frac13 \cdot \frac23} = \frac{\sqrt2}{3} \approx 0.471$. Theo trường hợp đẳng thức của Cauchy-Schwarz, $f$ tốt nhất là $G_{1/3} / \lVert G_{1/3} \rVert = \frac{3}{\sqrt2} G_{1/3}$, với $f(\frac13) = \frac{\sqrt2}{3}$.
:::

::: answer chk:hilb-orthonormal
1. Chuỗi thứ nhất hội tụ, vì $\sum 1/k^2 < \infty$ (@lem:hilb-series). Chuỗi thứ hai không hội tụ, vì $\sum 1/k = \infty$.
2. $a_1 = \frac32 \int_{-1}^{1} x e^x \, dx = \frac32 \cdot \frac2e = \frac3e \approx 1.104$.
3. $\lVert x - y \rVert^2 = \sum_k |c_k - d_k|^2$, theo đẳng thức Parseval cho $x - y$.
:::

::: answer chk:hilb-fourier
1. $c_0 = \frac12$, và với $n \ne 0$, $c_n = \frac{1}{2\pi} \int_0^\pi e^{-i n x} \, dx = \frac{1 - (-1)^n}{2 \pi i n}$. Giá trị này bằng $0$ với $n$ chẵn và bằng $\frac{1}{\pi i n}$ với $n$ lẻ. Đẳng thức Parseval cho $\frac12 = \frac14 + 2 \sum_{n \text{ lẻ}, \, n > 0} \frac{1}{\pi^2 n^2}$, nên tổng bằng $\frac{\pi^2}{8}$.
2. $\langle 1, f \rangle = \frac14$, $\langle \psi_{0,0}, f \rangle = \frac14$, $\langle \psi_{1,0}, f \rangle = \sqrt2 \cdot \frac14$, và mọi hệ số khác bằng $0$, vì $f$ nằm trong $V_2$. Parseval: $\frac{1}{16} + \frac{1}{16} + \frac{2}{16} = \frac14 = \lVert f \rVert^2$.
3. Hội tụ trong $L^2$ không nhìn thấy một điểm đơn lẻ, vì điểm đó có độ đo $0$. Nó không cho thông tin gì về $S_N(\pi)$.
:::

::: answer chk:hilb-lax-milgram
1. $a(u, u) = \lVert u \rVert^2 + 2 \int u' u + \int u^2 = \lVert u \rVert^2 + \int u^2$, vì $\int u' u = 0$. Vậy nó cưỡng bức với $\alpha = 1$, và nó bị chặn với $C = 1 + \frac{2}{\sqrt6} + \frac16$. Nó không đối xứng: với $u = \sin \pi x$ và $v = \sin 2 \pi x$, $a(u, v) - a(v, u) = 2 \int (u' v - v' u) = \frac{16}{3}$.
2. $\int_0^1 u' v' = \int_0^1 v$ với mọi $v \in H_0^1$. Dạng này là tích trong, nên $\alpha = C = 1$. Nghiệm yếu là $u = \frac12 x (1 - x)$ của @sec:hilb-riesz.
3. Với $h = \frac12$, $a(\varphi_1, \varphi_1) = 4$ và $\ell(\varphi_1) = \frac12$, nên $c_1 = \frac18$. Giá trị này đúng bằng $u(\frac12) = \frac18$.
:::

## Bài tập

::: solution exr:hilb-dist-x2
1. Các hằng số là các bội của $1$, và $\lVert 1 \rVert = 1$. Vậy hình chiếu là $\langle 1, x^2 \rangle = \frac13$. Bình phương khoảng cách là $\lVert x^2 \rVert^2 - \frac19 = \frac15 - \frac19 = \frac{4}{45}$, nên khoảng cách là $\frac{2}{3 \sqrt 5} \approx 0.298$.
2. Ma trận Gram của $1, x$ trên $[0, 1]$ là $\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{pmatrix}$, và $b = (\int x^2, \int x^3) = (\frac13, \frac14)$. Các phương trình $a + \frac12 b = \frac13$ và $\frac12 a + \frac13 b = \frac14$ cho $b = 1$ và $a = -\frac16$. Vậy hình chiếu là $x - \frac16$. Sai số là $\int x^4 - \langle x - \frac16, x^2 \rangle = \frac15 - (\frac14 - \frac{1}{18}) = \frac{1}{180}$, nên khoảng cách là $\frac{1}{\sqrt{180}} \approx 0.0745$. Vậy các đường thẳng giảm bình phương sai số từ $\frac{4}{45}$ xuống $\frac{1}{180}$.
:::

::: solution exr:hilb-exp-line
Ở đây $b = (\int e^x, \int x e^x) = (e - 1, 1)$. Các phương trình $a + \frac12 b = e - 1$ và $\frac12 a + \frac13 b = 1$ cho $b = 18 - 6 e$ và $a = 4 e - 10$. Vậy $p = (4 e - 10) + (18 - 6 e) x \approx 0.8731 + 1.6903 x$. Sai số là
$$ \lVert e^x - p \rVert^2 = \int_0^1 e^{2x} - a (e - 1) - b = \frac{e^2 - 1}{2} - (4 e^2 - 20 e + 28) \approx 0.00394 , $$
nên $\lVert e^x - p \rVert \approx 0.0628$. Với đa thức Taylor, $\int_0^1 (e^x - 1 - x)^2 = \frac{e^2 - 1}{2} - 2 e + \frac73 \approx 0.0913$, nên sai số vào khoảng $0.302$, lớn gần gấp năm lần. Đa thức Taylor tốt ở gần $0$ và kém ở gần $1$.
:::

::: solution exr:hilb-riesz-x
1. Đặt $g(x) = x$. Khi đó $g \in L^2[0, 1]$ và $\ell(f) = \int_0^1 \overline{g} f = \langle g, f \rangle$, vì $g$ là hàm thực. Theo tính duy nhất trong @thm:hilb-riesz-frechet, $g$ là vectơ biểu diễn của $\ell$, và $\lVert \ell \rVert = \lVert g \rVert = \big( \int_0^1 x^2 \, dx \big)^{1/2} = \frac{1}{\sqrt 3} \approx 0.577$.
2. Đặt $u = \frac16 (x - x^3)$. Khi đó $u(0) = u(1) = 0$ và $u'' = -x$. Với $v \in H_0^1$, tích phân từng phần cho $\langle u, v \rangle = \int u' v' = -\int u'' v = \int x v = \ell(v)$. Vậy $u$ là vectơ biểu diễn của $\ell$, và
$$ \lVert \ell \rVert^2 = \int_0^1 \frac{(1 - 3x^2)^2}{36} \, dx = \frac{1}{36} \Big( 1 - 2 + \frac95 \Big) = \frac{1}{45} , $$
nên $\lVert \ell \rVert = \frac{1}{\sqrt{45}} \approx 0.149$. Và $\int_0^1 (\min(x, t) - x t) t \, dt = \frac{x^3}{3} + \frac{x (1 - x^2)}{2} - \frac{x}{3} = \frac{x - x^3}{6}$.
:::

::: solution exr:hilb-legendre-p3
Vì $\langle 1, x^3 \rangle = 0$ và $\langle v_2, x^3 \rangle = 0$ (hàm dưới dấu tích phân lẻ), chỉ có $v_1$ đóng góp: $v_3 = x^3 - \frac{\langle x, x^3 \rangle}{\langle x, x \rangle} x = x^3 - \frac{2/5}{2/3} x = x^3 - \frac35 x$. Khi đó $\lVert v_3 \rVert^2 = \frac27 - \frac65 \cdot \frac25 + \frac{9}{25} \cdot \frac23 = \frac{8}{175}$. Vì $v_3(1) = \frac25$, $P_3 = \frac12 (5 x^3 - 3 x)$.
:::

::: solution exr:hilb-dense-perp
1. Các đa thức trù mật trong $L^2[0, 1]$, theo chứng minh của @prop:hilb-legendre trên $[0, 1]$. Cho $g \in L^2[0, 1]$ trực giao với $x^n$ với mỗi $n \ge 1$. Khi đó $x g \in L^2[0, 1]$ trực giao với $x^m$ với mỗi $m \ge 0$, do đó với mọi đa thức. Theo @prop:hilb-perp-perp, $x g = 0$ hầu khắp nơi, nên $g = 0$ hầu khắp nơi. Lại theo @prop:hilb-perp-perp, các đa thức với $p(0) = 0$ là trù mật.
2. Với mỗi $p$ như vậy, $\lVert 1 - p \rVert_\infty \ge |1 - p(0)| = 1$. Vậy hằng số $1$ không thuộc bao đóng của chúng trong $C[0, 1]$.
:::

::: solution exr:hilb-basel-four
Với $n \ne 0$, hai lần tích phân từng phần cho $\int_{-\pi}^{\pi} x^2 e^{-i n x} \, dx = \frac{2}{i n} \int_{-\pi}^{\pi} x e^{-i n x} \, dx = \frac{4 \pi (-1)^n}{n^2}$, vì các số hạng biên triệt tiêu nhau. Vậy $c_n = \frac{2 (-1)^n}{n^2}$, và $c_0 = \frac{1}{2\pi} \int x^2 = \frac{\pi^2}{3}$. Đẳng thức Parseval với $\lVert x^2 \rVert^2 = \frac{1}{2\pi} \int x^4 = \frac{\pi^4}{5}$ cho
$$ \frac{\pi^4}{5} = \frac{\pi^4}{9} + 8 \sum_{n \ge 1} \frac{1}{n^4} , \qquad \text{nên} \qquad \sum_{n \ge 1} \frac{1}{n^4} = \frac{\pi^4}{8} \Big( \frac15 - \frac19 \Big) = \frac{\pi^4}{90} . $$
:::

::: solution exr:hilb-even-odd
1. Đặt $R f(x) = f(-x)$. Khi đó $R$ tuyến tính và bảo toàn chuẩn, nên nó liên tục, và $E = \{ f : R f = f \}$ đóng. Với $f \in E$ và $g \in O$, $\overline f g$ là hàm lẻ, nên $\langle f, g \rangle = 0$, và $O \subseteq E^\perp$. Ngược lại, cho $g \in E^\perp$, và viết $g = e + o$ với $e = \frac12 (g + R g) \in E$ và $o = \frac12 (g - R g) \in O$. Khi đó $0 = \langle e, g \rangle = \lVert e \rVert^2$, nên $g = o \in O$.
2. $f = \frac12 (f + R f) + \frac12 (f - R f)$ với phần thứ nhất trong $E$ và phần thứ hai trong $O = E^\perp$. Theo @thm:hilb-decomposition, $P_E f = \frac12 (f + R f)$.
3. $P_E e^x = \cosh x$, nên khoảng cách là $\lVert \sinh \rVert = \big( \int_{-1}^1 \sinh^2 x \, dx \big)^{1/2} = \big( \frac{\sinh 2}{2} - 1 \big)^{1/2} \approx 0.902$.
:::

::: solution exr:hilb-weak-minus
1. Đặt $u = \frac12 x (1 - x)$. Khi đó $u \in H_0^1$ và $u' = \frac12 - x$. Với $v \in H_0^1$, tích phân từng phần cho $\int_0^1 u' v' = \big[ (\tfrac12 - x) v \big]_0^1 + \int_0^1 v = \int_0^1 v$, vì $v(0) = v(1) = 0$. Theo tính duy nhất, $u$ là nghiệm yếu, và $u(\frac12) = \frac18$.
2. Theo @sec:hilb-riesz, $u = K f$, nên $u(x) = \int_0^{1/2} (\min(x, t) - x t) \, dt$. Với $x \le \frac12$ giá trị này là $\frac{x^2}{2} + x (\frac12 - x) - \frac{x}{8} = -\frac{x^2}{2} + \frac{3x}{8}$, và với $x \ge \frac12$ nó là $\frac18 - \frac{x}{8} = \frac{1 - x}{8}$. Vậy $u(\frac12) = \frac{1}{16}$. Kiểm tra trực tiếp: $u' = \frac38 - x$ trên $(0, \frac12)$ và $u' = -\frac18$ trên $(\frac12, 1)$. Tích phân từng phần trên mỗi nửa cho
$$ \int_0^1 u' v' = \Big( -\frac18 v(\tfrac12) + \int_0^{1/2} v \Big) + \frac18 v(\tfrac12) = \int_0^1 f v . $$
Đạo hàm $u'$ liên tục, với giá trị $-\frac18$ tại $\frac12$, nhưng $u''$ bằng $-1$ ở bên trái và $0$ ở bên phải. Vậy $u$ không có đạo hàm cấp hai tại $\frac12$, và bài toán không có nghiệm nào có hai đạo hàm liên tục.
:::

::: solution exr:hilb-projection-char
1. Nếu $y = Q z$, thì $Q y = Q^2 z = y$. Vậy $M = \{ y : Q y = y \}$, hạt nhân của ánh xạ liên tục $I - Q$, và $M$ đóng. Với $x \in H$, viết $x = Q x + (x - Q x)$. Ở đây $Q x \in M$, và với $m \in M$,
$$ \langle m, x - Q x \rangle = \langle Q m, x - Q x \rangle = \langle m, Q x - Q^2 x \rangle = 0 . $$
Vậy $x - Q x \in M^\perp$, và $Q x = P_M x$ theo tính duy nhất trong @thm:hilb-decomposition.
2. $Q^2 (a, b) = Q(a + b, 0) = (a + b, 0)$. Theo Cauchy-Schwarz, $|a + b| \le \sqrt2 \, \lVert (a, b) \rVert$, với đẳng thức khi $a = b$, nên chuẩn của $Q$ là $\sqrt2$. Một phép chiếu trực giao có chuẩn $1$ theo @prop:hilb-projection-operator. Ngoài ra $\langle Q e_2, e_1 \rangle = 1$ và $\langle e_2, Q e_1 \rangle = 0$. Vậy chỉ $Q^2 = Q$ thôi thì chưa đủ.
:::

::: solution exr:hilb-perp-perp
Mỗi $u \in M$ trực giao với mỗi vectơ của $M^\perp$, nên $M \subseteq (M^\perp)^\perp$. Vế phải đóng, nên $\overline M \subseteq (M^\perp)^\perp$. Bao đóng $N = \overline M$ là một không gian con đóng, và $N^\perp = M^\perp$, vì $z \mapsto \langle z, x \rangle$ liên tục. Cho $x \in (M^\perp)^\perp$, và viết $x = P_N x + z$ với $z \in N^\perp = M^\perp$. Khi đó $\langle z, x \rangle = 0$ và $\langle z, P_N x \rangle = 0$, nên $\lVert z \rVert^2 = \langle z, x - P_N x \rangle = 0$. Vậy $x = P_N x \in N$.

Nếu $M$ trù mật, thì $\overline M = H$, và $M^\perp = H^\perp = \{0\}$. Nếu $M^\perp = \{0\}$, thì $\overline M = \{0\}^\perp = H$.
:::

::: solution exr:hilb-galerkin-two
Với $h = \frac13$, $d = 6 + \frac29 = \frac{56}{9}$ và $e = -3 + \frac{1}{18} = -\frac{53}{18}$, và $b_1 = b_2 = \frac13$. Theo tính đối xứng $c_1 = c_2 = c$, và $(d + e) c = \frac13$ cho $\frac{59}{18} c = \frac13$, nên $c = \frac{6}{59} \approx 0.101695$. Sai số tại các nút vào khoảng $8.6 \cdot 10^{-4}$, so với $2.2 \cdot 10^{-3}$ tại $\frac12$ khi dùng một hàm lều.
:::

::: solution exr:hilb-cosine
1. $\int_0^1 2 \cos n \pi x \cos m \pi x \, dx = \int_0^1 (\cos (n - m) \pi x + \cos (n + m) \pi x) \, dx$, bằng $1$ với $n = m \ge 1$ và bằng $0$ với $n \ne m$. Và $\int_0^1 \sqrt2 \cos n \pi x \, dx = 0$. Vậy hệ là trực chuẩn. Cho $f$ trực giao với mọi hàm của hệ, và cho $F$ là thác triển chẵn của $f$ lên $[-1, 1]$. Khi đó $\int_{-1}^1 F \cos n \pi x = 2 \int_0^1 f \cos n \pi x = 0$ với $n \ge 0$, và $\int_{-1}^1 F \sin n \pi x = 0$, vì hàm dưới dấu tích phân lẻ. Đặt $G(t) = F(t / \pi)$ trên $[-\pi, \pi]$. Khi đó $G$ trực giao với $\cos n t$ và $\sin n t$, do đó với mỗi $e^{i n t}$. Theo @thm:hilb-trig-complete, $G = 0$ hầu khắp nơi, nên $f = 0$.
2. Tính trực chuẩn là cùng phép tính đó với $\cos (n - m) \pi x - \cos (n + m) \pi x$. Về tính đầy đủ, dùng thác triển lẻ của $f$: nó trực giao với các hàm sin theo giả thiết, và với các hàm cos và các hằng số vì các hàm dưới dấu tích phân lẻ.
:::

::: solution exr:hilb-separable-converse
1. Hai vectơ của một họ trực chuẩn có khoảng cách $\sqrt2$. Vậy các hình cầu mở bán kính $\frac{\sqrt2}{2}$ tâm tại chúng rời nhau. Một tập trù mật đếm được $D$ gặp mỗi hình cầu. Chọn một điểm của $D$ trong mỗi hình cầu cho một đơn ánh từ họ vào $D$, nên họ đếm được.
2. $s_n' = \sqrt2 \cos n \pi x$, nên $\langle s_n, s_m \rangle = \int_0^1 2 \cos n \pi x \cos m \pi x = \delta_{nm}$ theo @exr:hilb-cosine. Cho $f \in H_0^1$ với $\langle s_n, f \rangle = 0$ với mọi $n$. Khi đó $f'$ trực giao với $\cos n \pi x$ với $n \ge 1$, và $\int_0^1 f' = f(1) - f(0) = 0$. Vậy $f'$ trực giao với hệ đầy đủ của @exr:hilb-cosine, và $f' = 0$. Khi đó $f(x) = \int_0^x f' = 0$.
:::

::: solution exr:hilb-lax-milgram-second
1. Cho $u \in H_0^1$ và $c_n = \langle s_n, u \rangle$. Theo @thm:hilb-parseval, $u = \sum c_n s_n$ trong $H_0^1$ và $\lVert u \rVert^2 = \sum c_n^2$. Theo phần 2 của @prop:hilb-h01 chuỗi cũng hội tụ trong $L^2$. Trong $L^2$ các $s_n$ trực giao, với $\int s_n^2 = \frac{1}{n^2 \pi^2}$. Vậy
$$ \int_0^1 u^2 = \sum_n \frac{c_n^2}{n^2 \pi^2} \le \frac{1}{\pi^2} \sum_n c_n^2 = \frac{\lVert u \rVert^2}{\pi^2} , $$
với đẳng thức khi và chỉ khi $c_n = 0$ với $n \ge 2$, như với $u = \sin \pi x$.
2. Theo phần 1, $|\int u v| \le \pi^{-2} \lVert u \rVert \lVert v \rVert$, nên $a_c$ bị chặn với $C = 1 + |c| / \pi^2$. Với $0 \le c < \pi^2$, $a_c(u, u) = \lVert u \rVert^2 - c \int u^2 \ge (1 - c / \pi^2) \lVert u \rVert^2$. Với $c < 0$, $a_c(u, u) \ge \lVert u \rVert^2$. Vậy $a_c$ cưỡng bức. Phiếm hàm $v \mapsto \int f v$ bị chặn, như trong @ex:hilb-lax-milgram-one, và @thm:hilb-lax-milgram cho đúng một nghiệm yếu.
:::

::: solution exr:hilb-lax-milgram-proof
Bước 1. Với $u$ cố định, ánh xạ $v \mapsto a(u, v)$ tuyến tính và bị chặn, với chuẩn không vượt quá $C \lVert u \rVert$. Theo @thm:hilb-riesz-frechet có đúng một vectơ $A u \in H$ với $a(u, v) = \langle A u, v \rangle$ với mọi $v$, và $\lVert A u \rVert \le C \lVert u \rVert$. Theo tính duy nhất, $A$ tuyến tính. Tương tự, cho $w$ là vectơ biểu diễn của $\ell$, nên $\ell(v) = \langle w, v \rangle$ và $\lVert w \rVert = \lVert \ell \rVert$. Phương trình $a(u, v) = \ell(v)$ với mọi $v$ nói rằng $A u = w$.

Bước 2. Cố định $\rho > 0$, và đặt $T u = u - \rho (A u - w)$. Khi đó $T u = u$ khi và chỉ khi $A u = w$.

Bước 3. Cho $u, u' \in H$ và $z = u - u'$. Khi đó $T u - T u' = z - \rho A z$, và
$$ \lVert z - \rho A z \rVert^2 = \lVert z \rVert^2 - 2 \rho \, a(z, z) + \rho^2 \lVert A z \rVert^2 \le (1 - 2 \rho \alpha + \rho^2 C^2) \lVert z \rVert^2 . $$
Lấy $\rho = \alpha / C^2$. Khi đó hệ số là $1 - \alpha^2 / C^2$, nằm trong $[0, 1)$, vì $\alpha \le C$ do $\alpha \lVert u \rVert^2 \le a(u, u) \le C \lVert u \rVert^2$. Vậy $T$ là một ánh xạ co của không gian đầy đủ $H$, và nó có đúng một điểm bất động theo @thm:cmap-banach.

Về chặn trên, $\alpha \lVert u \rVert^2 \le a(u, u) = \ell(u) \le \lVert \ell \rVert \lVert u \rVert$.
:::

::: solution exr:hilb-separable
Giả sử $H$ có một tập trù mật đếm được $d_1, d_2, \ldots$. Bỏ đi mỗi $d_k$ là tổ hợp tuyến tính của $d_1, \dots, d_{k-1}$. Phần còn lại là một dãy hữu hạn hoặc vô hạn các vectơ độc lập tuyến tính, có cùng bao tuyến tính, nên bao tuyến tính đó trù mật. Quá trình Gram-Schmidt biến nó thành một hệ trực chuẩn đầy đủ đếm được, như sau @prop:hilb-zorn.

Ngược lại, cho $(e_k)$ là một hệ trực chuẩn đầy đủ đếm được. Cho $D$ là tập các tổ hợp hữu hạn $\sum_{k \le n} c_k e_k$ với $c_k$ trong $\mathbb{Q}$, hoặc trong $\mathbb{Q} + i \mathbb{Q}$ khi $\mathbb{K} = \mathbb{C}$. Khi đó $D$ đếm được. Cho $x \in H$ và $\varepsilon > 0$. Theo @thm:hilb-parseval có một $n$ với $\lVert x - \sum_{k \le n} \langle e_k, x \rangle e_k \rVert < \varepsilon$. Thay mỗi $\langle e_k, x \rangle$ bằng một $c_k$ hữu tỉ với $|c_k - \langle e_k, x \rangle| < \varepsilon / n$. Việc này làm tổng dịch chuyển ít hơn $\varepsilon$. Vậy $D$ trù mật.

Về khẳng định cuối, cho $n$ là số các $e_k$, hữu hạn hoặc không. Ánh xạ $x \mapsto (\langle e_k, x \rangle)_k$ là ánh xạ unita từ $H$ lên $\mathbb{K}^n$ hoặc $\ell^2$, như ta đã chỉ ra sau @thm:hilb-parseval.
:::

::: solution exr:hilb-trig-complete
Với $m \ne n$, $\langle e_m, e_n \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i (n - m) x} \, dx = 0$, vì $e^{i (n - m) x}$ có một nguyên hàm tuần hoàn với chu kỳ $2 \pi$. Và $\langle e_n, e_n \rangle = 1$.

Theo @prop:hilb-perp-perp, chỉ cần chứng minh rằng các đa thức lượng giác $\sum_{|n| \le N} a_n e_n$ trù mật. Cho $f \in L^2[-\pi, \pi]$ và $\varepsilon > 0$.

1. Thác triển $f$ bằng $0$ lên $\mathbb{R}$. Theo @thm:lsp-dense có một hàm liên tục $g$ trên $\mathbb{R}$ có giá compact với $\lVert f - g \rVert < \varepsilon$ trong $L^2[-\pi, \pi]$.
2. Cho $0 < \delta < \pi$, và cho $\varphi$ là hàm liên tục trên $[-\pi, \pi]$ bằng $1$ trên $[-\pi + \delta, \pi - \delta]$, bằng $0$ tại $\pm \pi$ và tuyến tính ở giữa. Khi đó $|g - \varphi g| \le \sup |g|$ trên hai khoảng độ dài $\delta$, và bằng $0$ ở những chỗ khác. Vậy $\lVert g - \varphi g \rVert^2 \le \frac{\delta}{\pi} (\sup |g|)^2 < \varepsilon^2$ với $\delta$ đủ nhỏ.
3. Hàm $h = \varphi g$ liên tục với $h(-\pi) = h(\pi) = 0$, nên nó thác triển thành một hàm liên tục trên $\mathbb{R}$ tuần hoàn với chu kỳ $2\pi$. Theo @cor:sw-trigonometric có một đa thức lượng giác $T$ với $|h - T| < \varepsilon$ trên $[-\pi, \pi]$, nên $\lVert h - T \rVert \le \varepsilon$.

Gộp lại, $\lVert f - T \rVert < 3 \varepsilon$.
:::

::: solution exr:hilb-haar-complete
Viết $I_m = [m 2^{-n}, (m + 1) 2^{-n})$ với $0 \le m < 2^n$. Không gian $V_n$ có số chiều $2^n$. Các hàm $1$ và $\psi_{j,k}$ với $j < n$ nằm trong $V_n$, chúng trực chuẩn, và có $1 + (1 + 2 + \dots + 2^{n - 1}) = 2^n$ hàm như vậy. Vậy chúng sinh ra $V_n$. Cho $A f$ lấy giá trị trung bình của $f$ trên mỗi $I_m$. Khi đó $A f \in V_n$, và $f - A f$ có tích phân $0$ trên mỗi $I_m$, nên nó trực giao với $V_n$. Theo @thm:hilb-decomposition, $A f = P_{V_n} f$.

Theo @thm:lsp-dense, các hàm bậc thang trù mật trong $L^2[0, 1]$. Mỗi hàm bậc thang là một tổ hợp hữu hạn của các hàm chỉ thị $\mathbf{1}_{[a, b)}$. Dời $a$ và $b$ tới các điểm $m 2^{-n}$ gần nhất. Hàm chỉ thị thay đổi trên một tập có độ đo không vượt quá $2^{-n}$, nên khoảng cách trong $L^2$ từ nó tới $V_n$ không vượt quá $2^{-n/2}$. Vậy hợp của các $V_n$ trù mật, và hệ Haar đầy đủ.
:::

::: solution exr:hilb-haar-step
1. $P_{V_n} f$ lấy giá trị trung bình của $f$ trên mỗi khoảng $I$ độ dài $h = 2^{-n}$. Trên một khoảng nằm trong $[0, a)$ hoặc nằm trong $[a, 1]$ nó bằng $f$. Nhiều nhất một khoảng $I$ chứa $a$ ở phần trong. Nếu $f = 1$ trên một phần $t h$ của $I$, thì $P_{V_n} f = t$ trên $I$, và sai số trên $I$ là $h (t (1 - t)^2 + (1 - t) t^2) = h t (1 - t) \le \frac h4$.
2. Nếu $a = m / 2^n$, thì $f \in V_n$, không gian này trực giao với các $\psi_{j,k}$ với $j \ge n$. Nếu chỉ có hữu hạn hệ số khác không, thì $f \in V_N$ với một $N$ nào đó, nên $f$ là hằng số trên các khoảng của mức $N$, và $a$ là một điểm $m / 2^N$. Với $a = \frac13$, chỉ có khoảng của mức $j$ chứa $\frac13$ cho một hệ số khác không. Các chữ số nhị phân của $\frac13$ là $0.0101\ldots$, nên $\frac13$ nằm cách một đầu mút của khoảng này một khoảng $\frac{h}{3}$, trong đó $h = 2^{-j}$. Hệ số là $2^{j/2} \cdot \frac h3 = \frac{2^{-j/2}}{3}$ với mỗi $j$. Đẳng thức Parseval kiểm chứng điều này: $\frac19 + \sum_j \frac{2^{-j}}{9} = \frac13 = \lVert f \rVert^2$.
:::

::: solution exr:hilb-hilbert-forms
1. Cố định $j$ và $n$. Lấy $x = e_j$ và $y_k = b_{jk}$ với $k \le n$, $y_k = 0$ với $k > n$. Giả thiết cho $\sum_{k \le n} b_{jk}^2 \le M \big( \sum_{k \le n} b_{jk}^2 \big)^{1/2}$, nên $\big( \sum_{k \le n} b_{jk}^2 \big)^{1/2} \le M$ với mỗi $n$. Lập luận tương tự đúng cho các cột.
2. Đặt $B_n(x, y) = \sum_{j, k \le n} b_{jk} x_j y_k$. Nó song tuyến tính, và $|B_n(x, y)| \le M \lVert x \rVert \lVert y \rVert$. Nếu $x$ và $y$ chỉ có hữu hạn thành phần khác không, thì $B_n(x, y)$ là hằng số với $n$ đủ lớn. Trong trường hợp tổng quát, cho $\varepsilon > 0$, và cắt $x$ và $y$ thành các dãy hữu hạn $x'$ và $y'$ với $\lVert x - x' \rVert < \varepsilon$ và $\lVert y - y' \rVert < \varepsilon$. Khi đó
$$ |B_n(x, y) - B_n(x', y')| \le |B_n(x - x', y)| + |B_n(x', y - y')| \le M \varepsilon (\lVert y \rVert + \lVert x \rVert) $$
với mỗi $n$. Vậy $(B_n(x, y))$ là một dãy Cauchy, và nó có giới hạn $B(x, y)$. Giới hạn này song tuyến tính và vẫn thỏa mãn chặn trên đó.
3. Với $x$ cố định, ánh xạ $y \mapsto B(x, y)$ là một phiếm hàm tuyến tính bị chặn với chuẩn không vượt quá $M \lVert x \rVert$. Theo @thm:hilb-riesz-frechet có đúng một vectơ $A x$ với $B(x, y) = \langle A x, y \rangle$, và $\lVert A x \rVert \le M \lVert x \rVert$. Theo tính duy nhất, $A$ tuyến tính. Khi đó $(A x)_k = \langle A x, e_k \rangle = B(x, e_k) = \lim_n \sum_{j \le n} b_{jk} x_j$, và chuỗi này hội tụ, vì cột thứ $k$ nằm trong $\ell^2$. Hai ánh xạ như vậy cho cùng $\langle A x, y \rangle$ với mọi $y$, nên chúng bằng nhau. Ví dụ của chính Hilbert là $b_{jk} = 1/(j + k - 1)$, với nó $M = \pi$ thỏa mãn. Điều này khó chứng minh hơn.
:::

::: solution exr:hilb-gram-determinants
1. Cho $p = \sum c_i u_i$ là hình chiếu của $x$ lên bao tuyến tính, và $d = x - p$. Thay $x$ bằng $d$ là trừ $\sum c_i$ lần cột $i$ khỏi cột cuối của ma trận Gram, và trừ $\sum \overline{c_i}$ lần hàng $i$ khỏi hàng cuối. Việc này không làm thay đổi định thức. Ma trận Gram của $u_1, \dots, u_n, d$ có dạng khối $\begin{pmatrix} G & 0 \\ 0 & \lVert d \rVert^2 \end{pmatrix}$, vì $d \perp u_i$. Vậy $\Gamma(u_1, \dots, u_n, x) = \Gamma(u_1, \dots, u_n) \lVert d \rVert^2$.
2. $v_n = u_n - P u_n$, trong đó $P$ chiếu lên bao tuyến tính của $u_1, \dots, u_{n-1}$. Vậy $\lVert v_n \rVert^2$ là bình phương khoảng cách của phần 1, với $u_n$ thay cho $x$.
3. $\Gamma(1) = 2$, $\Gamma(1, x) = \det \begin{pmatrix} 2 & 0 \\ 0 & 2/3 \end{pmatrix} = \frac43$, và $\Gamma(1, x, x^2) = \frac23 \det \begin{pmatrix} 2 & 2/3 \\ 2/3 & 2/5 \end{pmatrix} = \frac23 \cdot \frac{16}{45} = \frac{32}{135}$. Vậy $\lVert v_1 \rVert^2 = \frac{4/3}{2} = \frac23$ và $\lVert v_2 \rVert^2 = \frac{32/135}{4/3} = \frac{8}{45}$. Tính trực tiếp, $\int_{-1}^1 (x^2 - \frac13)^2 = \frac25 - \frac49 + \frac29 = \frac{8}{45}$.
4. Đặt $M_n = \operatorname{span}\{u_1, \dots, u_n\}$, và cho $m > n$. Khi đó $p_m - p_n \in M_m$ và $x - p_m \perp M_m$. Vậy $x - p_n = (x - p_m) + (p_m - p_n)$ là tổng của hai vectơ trực giao, và $d_n^2 = d_m^2 + \lVert p_m - p_n \rVert^2$. Vậy $(d_n^2)$ giảm. Nó bị chặn dưới bởi $0$, nên nó hội tụ, và $(p_n)$ là một dãy Cauchy. Giới hạn $p$ của nó nằm trong không gian con đóng $M$. Với mỗi $k$, $\langle u_k, x - p_n \rangle = 0$ với $n \ge k$, và do đó $\langle u_k, x - p \rangle = 0$ theo tính liên tục. Vậy $x - p$ trực giao với bao tuyến tính của các $u_k$, và theo tính liên tục trực giao với $M$. Theo tính duy nhất trong @thm:hilb-decomposition, $p = P_M x$. Khi đó $d_n \to \lVert x - p \rVert = \operatorname{dist}(x, M)$, và phần 1 cho công thức của $d_n^2$.
:::

::: solution exr:hilb-legendre-errors
1. `GramSchmidt(10)` và `Legendre(10)` trong `examples/N7/hilbert` làm việc này bằng phân số chính xác. Chúng cho
$$ P_{10}(x) = \frac{1}{256} \big( 46189 x^{10} - 109395 x^8 + 90090 x^6 - 30030 x^4 + 3465 x^2 - 63 \big) , $$
và phép thử kiểm tra hệ số cao nhất $\frac{46189}{256}$. Tổng các hệ số bằng $256$, nên $P_{10}(1) = 1$. Với $\langle x^i, x^8 \rangle = \frac{2}{i + 9}$ cho $i$ chẵn, tổng $\frac{46189}{19} - \frac{109395}{17} + \frac{90090}{15} - \frac{30030}{13} + \frac{3465}{11} - \frac{63}{9}$ bằng $0$.
2. Với `Legendre(n)` và `Inner`, hệ số là $a_n = \frac{2n + 1}{2} \langle P_n, |x| \rangle$, trong đó $\langle x^i, |x| \rangle$ bằng $\frac{2}{i + 2}$ với $i$ chẵn. Sai số là $\frac23 - \sum_{k \le n} a_k^2 \frac{2}{2k + 1}$. Cũng các sai số đó có được từ `Best(MonomialGram(n), AbsMoments(n))`, dưới dạng $\frac23 - \sum_i b_i c_i$. Kết quả như sau.

| $n$ | $a_n$ | $\lVert \lvert x \rvert - p_n \rVert^2$ | $\lVert \lvert x \rvert - p_n \rVert$ | $n^{3/2}$ nhân sai số |
|---|---|---|---|---|
| 0 | $1/2$ | $1/6$ | $0.4082$ | |
| 2 | $5/8$ | $1/96$ | $0.1021$ | $0.289$ |
| 4 | $-3/16$ | $1/384$ | $0.0510$ | $0.408$ |
| 6 | $13/128$ | $25/24576$ | $0.0319$ | $0.469$ |
| 8 | $-17/256$ | $49/98304$ | $0.0223$ | $0.505$ |
| 10 | $49/1024$ | $147/524288$ | $0.0167$ | $0.530$ |
| 12 | $-75/2048$ | $363/2097152$ | $0.0132$ | $0.547$ |
| 14 | $957/32768$ | $61347/536870912$ | $0.0107$ | $0.560$ |
| 16 | $-1573/65536$ | $511225/6442450944$ | $0.00891$ | $0.570$ |
| 18 | $5291/262144$ | $5909761/103079215104$ | $0.00757$ | $0.578$ |
| 20 | $-9061/524288$ | $17631601/412316860416$ | $0.00654$ | $0.585$ |

Sai số với $n = 10$ chính là giá trị $\frac{147}{524288}$ của phép thử. Cột cuối tăng ngày càng chậm, nên sai số giảm gần như $n^{-3/2}$. Tốc độ này chậm: điểm gãy của $|x|$ tại $0$ làm các hệ số chỉ nhỏ cỡ $n^{-3/2}$.
:::

::: solution exr:hilb-lean
Mathlib phát biểu đẳng thức này cho một không gian tích trong thực dưới tên `parallelogram_law_with_norm`, với trường `ℝ` là một đối số tường minh.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) :
    ‖x + y‖ ^ 2 + ‖x - y‖ ^ 2 = 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2) :=
  parallelogram_law_with_norm ℝ x y
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
