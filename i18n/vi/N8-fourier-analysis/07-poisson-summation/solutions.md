---
title: "Lời giải"
source: content/N8-fourier-analysis/07-poisson-summation/solutions.md
source_hash: "5e86956c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:psum-examples
1. $\hat f(\xi) = \frac{4\pi}{4\pi^2 + 4\pi^2 \xi^2} = \frac{1}{\pi(1 + \xi^2)}$. Các tổng là $\sum_n e^{-2\pi|n|} = \coth \pi$ và $\sum_k \frac{1}{\pi(1 + k^2)}$, ví dụ thứ nhất với hai vế đổi chỗ.
2. Cả hai là $\sum_n e^{-\pi n^2} = 1 + 2e^{-\pi} + 2e^{-4\pi} + \cdots = 1.086435$.
3. Chỉ $n = 0$ nằm trong khoảng, nên tổng thứ nhất là $1$. Theo @ex:ftr-four, $\hat f(k) = \frac{\sin \pi k}{\pi k} = 0$ với $k \ne 0$ và $\hat f(0) = 1$. Tổng thứ hai cũng là $1$.
:::

::: answer chk:psum-periodization
1. $f_{\mathrm{per}} = 3$ trên $[0, \frac12)$, từ $n = 0, 1, 2$, và $f_{\mathrm{per}} = 2$ trên $[\frac12, 1)$. Trung bình là $\frac52 = \int f = \hat f(0)$.
2. Theo @prop:ftr-rules, $c_k(g_{\mathrm{per}}) = \hat g(k) = e^{-2\pi i k h} \hat f(k)$.
3. Vế phải là $\frac{1 - r}{1 + r}$ với $r = e^{-2\pi y} \to 0$, nên giới hạn là $1$. Nhân $q_y$ có tích phân $1$ và trở nên phẳng, nên các giá trị của nó tại các điểm $\frac12 + n$ có tổng gần bằng tích phân của nó.
:::

::: answer chk:psum-formula
1. $L^* = \frac12 \mathbb{Z}$ và $\operatorname{vol}(L) = 2$, nên $\sum_n e^{-4\pi n^2} = \frac12 \sum_k e^{-\pi k^2/4}$. Cả hai là $1.00001$.
2. $\sum_n f(n + \frac12) = \sum_k (-1)^k \hat f(k)$.
3. Vế phải là $1$ với mọi $x$. Vế trái là $1$ nếu $x$ không nguyên và $0$ nếu nó nguyên. Vậy công thức đúng khi và chỉ khi $x \notin \mathbb{Z}$.
:::

::: answer chk:psum-theta
1. $\vartheta(4) = 1 + 2e^{-4\pi} = 1.000007$, và $\vartheta(\frac14) = \sqrt4 \, \vartheta(4) = 2.000014$.
2. Lấy $f(x) = t^{-1/2} e^{-\pi x^2/t}$ với $\hat f(\xi) = e^{-\pi t\xi^2}$, và $x = \frac12$.
3. Phép tịnh tiến $2i$ nhân số hạng thứ $n$ với $e^{-2\pi i n^2} = 1$.
:::

::: answer chk:psum-zeta
1. Thừa số là $\frac{(1 + i) \cdot 2}{2}$, nên $G(8) = (1 + i)\sqrt8 = 2\sqrt2 \, (1 + i)$. Các bình phương modulo $8$ là $0, 1, 4, 1, 0, 1, 4, 1$, và $2 + 4e^{\pi i/4} + 2e^{\pi i} = 4e^{\pi i/4}$ là cùng số đó.
2. $\vartheta(t)^2 = t^{-1} \vartheta(\frac1t)^2$, nên lũy thừa là $t^{-1}$.
3. $|G(N)|^2 = \frac{2 \, |1 + i^{-N}|^2}{4} N$, và $|1 + i^{-N}|^2$ là $2, 4, 2, 0$ khi $N$ là $1, 0, 3, 2$ modulo $4$.
:::

::: answer chk:psum-sampling
1. Ở đây $\frac W2 = 3400$, nên $W = 6800$ mẫu mỗi giây.
2. $7 - 10 = -3$, nên đó là tần số $-3$.
3. Biến đổi là hàm tam giác $\Lambda$, bằng $0$ khi và chỉ khi $|\xi| \ge 1$. Vậy tốc độ Nyquist là $2$. Với $W = 2$ các mẫu là $\operatorname{sinc}(\frac n2)^2$, và $\int \operatorname{sinc}^4 = \frac12 \sum_n \operatorname{sinc}(\frac n2)^4 = \int \Lambda^2 = \frac23$. Giá trị của tổng, $\frac43$, cũng được tìm thấy trong @exr:psum-zeta-four.
:::

::: answer chk:psum-link-c1
1. $c_5 = c_{-5} = \frac12$. Vì $5 = 1 + 4$ và $-5 = -1 - 4$, $\tilde c_1 = \tilde c_{-1} = \frac12$, và $p(x) = \cos x$.
2. Vế trái là $a(0) + a(2) = 1 + 3 = 4$. Ở vế phải, $\hat a(0) = 10$ và $\hat a(2) = 1 - 2 + 3 - 4 = -2$, và $\frac12 (10 - 2) = 4$.
:::

## Lời giải

::: solution exr:psum-exp
Với $0 \le x \le 1$ các số hạng $n \ge 0$ có tổng $\frac{e^{-x}}{1 - e^{-1}}$, và các số hạng $n \le -1$ là $e^{x - |n|}$ với tổng $\frac{e^{x-1}}{1 - e^{-1}}$. Nhân tử số và mẫu số với $e^{1/2}$: tổng cộng là $\frac{e^{1/2 - x} + e^{x - 1/2}}{e^{1/2} - e^{-1/2}} = \frac{\cosh(x - 1/2)}{\sinh(1/2)}$. Tiếp theo, $\int_0^1 e^{-x} e^{-2\pi i k x} \, dx = \frac{1 - e^{-1}}{1 + 2\pi i k}$ và $\int_0^1 e^{x-1} e^{-2\pi i k x} \, dx = \frac{1 - e^{-1}}{1 - 2\pi i k}$. Vậy $c_k(f_{\mathrm{per}}) = \frac{1}{1 + 2\pi i k} + \frac{1}{1 - 2\pi i k} = \frac{2}{1 + 4\pi^2 k^2}$, bằng $\hat f(k)$ theo @ex:ftr-four.
:::

::: solution exr:psum-dual-lattice
1. $\operatorname{vol}(L) = |1 \cdot 1 - 0 \cdot \frac12| = 1$. Cơ sở $(1, -\frac12)$, $(0, 1)$ của $L^*$ có các tích $(1, 0) \cdot (1, -\frac12) = 1$, $(\frac12, 1) \cdot (1, -\frac12) = 0$, $(1, 0) \cdot (0, 1) = 0$ và $(\frac12, 1) \cdot (0, 1) = 1$.
2. Phép quay $(x, y) \mapsto (-y, x)$ đưa $(1, 0)$ thành $(0, 1)$ và $(\frac12, 1)$ thành $(-1, \frac12) = -(1, -\frac12)$. Vậy nó đưa một cơ sở của $L$ thành một cơ sở của $L^*$. Theo @thm:ftr-gaussian, $\hat f(\xi) = \frac1t e^{-\pi|\xi|^2/t}$, và một phép quay giữ nguyên độ dài, nên $\sum_{v \in L} e^{-\pi t|v|^2} = \frac1t \sum_{v \in L} e^{-\pi|v|^2/t}$.
:::

::: solution exr:psum-nyquist
Các tần số là $100$ và $150$ héc, nên tốc độ Nyquist là $300$. Với $250$ mẫu mỗi giây tần số $150$ bị gập thành $150 - 250 = -100$: tại $t = \frac{n}{250}$, $\sin(300\pi t) = \sin(300\pi t - 2\pi n) = \sin(-200\pi t)$. Vậy $\cos(200\pi t) - \sin(200\pi t)$ có cùng các mẫu. Không còn phân biệt được hai sóng của tín hiệu nữa.
:::

::: solution exr:psum-coth-a
1. $f(x) = \frac{1}{a^2 + x^2} = \frac{1}{a^2} \cdot \frac{1}{1 + (x/a)^2}$ có $\hat f(\xi) = \frac\pi a e^{-2\pi a|\xi|}$ theo @prop:ftr-rules. Cả hai hàm thỏa mãn @eq:psum-decay. Tổng của $\hat f(k)$ là $\frac\pi a \cdot \frac{1 + e^{-2\pi a}}{1 - e^{-2\pi a}} = \frac\pi a \coth \pi a$.
2. $2 \sum_{n \ge 1} \frac{1}{a^2 + n^2} = \frac\pi a \coth \pi a - \frac{1}{a^2}$. Từ $\coth y = \frac1y + \frac y3 + O(y^3)$ vế phải là $\frac{\pi^2}{3} + O(a^2)$. Vế trái tăng tới $2 \sum \frac{1}{n^2}$ khi $a$ giảm tới $0$. Vậy $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: solution exr:psum-zeta-four
$g$ bằng $0$ bên ngoài $(-2, 2)$, nên $\sum_n f(n) = 2 \sum_n g(2n) = 2g(0) = \frac43$, trong đó $g(0) = \int \Lambda^2 = \frac23$. Theo @prop:ftr-rules, $\hat f(\xi) = \hat g(\frac\xi2) = \operatorname{sinc}(\frac\xi2)^4$. Vậy $f$ thỏa mãn @eq:psum-decay. Tại $k = 0$ giá trị này là $1$, tại các $k$ chẵn khác nó là $0$, và tại $k$ lẻ nó là $\frac{16}{\pi^4 k^4}$. Công thức cho $\frac43 = 1 + \frac{32}{\pi^4} \sum_{k \text{ lẻ}, \, k > 0} \frac{1}{k^4}$, nên tổng trên các $k$ lẻ là $\frac{\pi^4}{96}$. Các $k$ chẵn cộng thêm $\frac{1}{16}$ của cả tổng. Vậy $\sum \frac{1}{k^4} = \frac{16}{15} \cdot \frac{\pi^4}{96} = \frac{\pi^4}{90}$.
:::

::: solution exr:psum-fejer
$\operatorname{sinc}^2$ có biến đổi $\Lambda$, nên $\hat f(\xi) = \Lambda(\frac\xi N)$. Cả hai hàm thỏa mãn @eq:psum-decay, và @eq:psum-poisson là khẳng định. Với $N = 1$ chỉ còn $k = 0$, và $\sum_n \frac{\sin^2 \pi(x + n)}{\pi^2 (x + n)^2} = 1$. Ở đây $\sin^2 \pi(x + n) = \sin^2 \pi x$, điều này cho công thức. Tại $x = \frac12$ nó là $\sum_n \frac{4}{(2n + 1)^2} = \pi^2$, nên $\sum_n \frac{1}{(2n + 1)^2} = \frac{\pi^2}{4}$.
:::

::: solution exr:psum-heat-small
1. Trong @eq:psum-heat tại $\theta = \pi$ các số $\pi - 2\pi k$ là các bội lẻ của $\pi$, mỗi số $\pm(2k + 1)\pi$ xuất hiện một lần. Với $t = 0.1$ số hạng $k = 0$ cho $2\sqrt{10\pi} \, e^{-5\pi^2/2} = 2.16 \cdot 10^{-10}$, và số hạng kế tiếp nhỏ hơn theo hệ số $e^{-20\pi^2}$.
2. Hiệu là tổng trên các $k \ne 0$, vốn dương. Với $|\theta| \le \pi$, $|\theta - 2\pi k| \ge (2|k| - 1)\pi$. Vậy tổng không quá $2\sqrt{\pi/t} \, \sum_{k \ge 1} e^{-(2k-1)^2\pi^2/(4t)} = H_t(\pi)$.
3. Số hạng $n = 0$ là $1$, nên các tổng riêng được làm tròn với sai số gần $10^{-16}$. Kết quả gần $2 \cdot 10^{-10}$, nên nhiều nhất sáu chữ số của nó là đúng.
:::

::: solution exr:psum-gauss-small
$G(3) = 1 + 2e^{2\pi i/3} = i\sqrt3$. Với $p = 7$, $\overline\eta = \zeta^6 + \zeta^5 + \zeta^3$. Vậy $\eta + \overline\eta = -1$, tổng của mọi lũy thừa $\zeta, \dots, \zeta^6$. Trong tích $\eta\overline\eta$ ba trong chín số hạng là $1$ và các số hạng khác là $\zeta, \dots, \zeta^6$ mỗi số một lần, nên $\eta\overline\eta = 3 - 1 = 2$. Vậy $\eta$ là một nghiệm của $X^2 + X + 2$, tức là $\eta = \frac{-1 \pm i\sqrt7}{2}$. Bây giờ $\operatorname{Im} \eta = \sin \frac{2\pi}{7} + \sin \frac{4\pi}{7} - \sin \frac\pi7 > 0$, vì $\sin \frac{2\pi}{7} > \sin \frac\pi7$. Dấu là $+$. Các bình phương $n^2$ modulo $7$ với $n = 1, \dots, 6$ là $1, 4, 2, 2, 4, 1$, nên $G(7) = 1 + 2\eta = i\sqrt7$. Cả hai phù hợp với mệnh đề, vì $3$ và $7$ đều là $3$ modulo $4$.
:::

::: solution exr:psum-sine-own
1. $f(\frac n\nu) = A \sin(2\pi n + \varphi) = A \sin \varphi$ với mọi $n$. Các mẫu cho thấy một hằng số.
2. $f(\frac{n}{2\nu}) = (-1)^n A \sin \varphi$. Các sóng với $\varphi$ và $\pi - \varphi$ có cùng các mẫu, và chúng khác nhau trừ khi $\cos \varphi = 0$. Với $\varphi = 0$ mọi mẫu bằng $0$.
3. $f(0) = A \sin \varphi$, và $f(\frac1W) = A \cos \varphi \, \sin \frac{2\pi\nu}{W} + A \sin \varphi \, \cos \frac{2\pi\nu}{W}$. Vì $0 < \frac{2\pi\nu}{W} < \pi$, thừa số $\sin \frac{2\pi\nu}{W}$ khác $0$, và ta giải được $A \cos \varphi$. Khi đó $f(x) = A \cos \varphi \, \sin 2\pi\nu x + A \sin \varphi \, \cos 2\pi\nu x$.
:::

::: hint exr:psum-poisson-variation
1. Có một $y \in [n, n + 1]$ với $|f(y)| \le \int_n^{n+1} |f|$, và $|f(x) - f(y)| \le \int_n^{n+1} |f'|$. Tổng các cận là $\lVert f \rVert_1 + \lVert f' \rVert_1$.
2. Viết $f(b + n) - f(a + n)$ thành tích phân của $f'$, lấy tổng theo $n$, và dùng @thm:fub-tonelli. Biến phân không quá $\lVert f' \rVert_1$.
3. $f_{\mathrm{per}}$ liên tục với biến phân bị chặn. Áp dụng @thm:fejr-jordan tại $x = 0$ cho phần thực và phần ảo của nó.
:::

::: solution exr:psum-theta-hermite
1. Theo @eq:psum-poisson-zero, $\sum_n f(n) = \sum_k \hat f(k) = \lambda \sum_n f(n)$. Vì $\lambda \ne 1$, tổng bằng $0$.
2. Với $\lambda = -1$, $\sum_n n^2 e^{-\pi n^2} = \frac{1}{4\pi} \vartheta(1)$. Có thể lấy đạo hàm chuỗi của $\vartheta$ từng số hạng, nên $\vartheta'(1) = -\pi \sum_n n^2 e^{-\pi n^2} = -\frac14 \vartheta(1)$.
3. Theo @eq:psum-theta với $t = e^{2u}$, $\varphi(-u) = e^{-u/2} \vartheta(e^{-2u}) = e^{-u/2} e^u \vartheta(e^{2u}) = \varphi(u)$. Vậy $0 = \varphi'(0) = \frac12 \vartheta(1) + 2\vartheta'(1)$.
:::

::: hint exr:psum-lattice-theta
1. Dùng @thm:psum-lattice cho $e^{-\pi t|x|^2}$, và $\vartheta_{L^*}(\frac1t) \to 1$ khi $t \to 0$.
2. $\operatorname{vol}(L) = 1$, vì nó bằng $\operatorname{vol}(L^*)$. Mở rộng phần 1 sang $\operatorname{Re} z > 0$ theo @thm:cif-identity, với $(\sqrt z)^n$ thay cho $t^{n/2}$. Rồi dùng $\vartheta_L(z + i) = \vartheta_L(z)$.
3. Cho $z_1 = \frac{1}{z + i}$ và $z_2 = \frac{1}{z_1 + i}$. Ba bước cho $\vartheta_L(z) = P(z)^n \vartheta_L(z)$ với $P(z) = \sqrt{z + i} \sqrt{z_1 + i} \sqrt{z_2 + i}$. Kiểm tra rằng $z z_1 z_2 = -i$, nên $P^2 = i$. $P$ liên tục, nên nó là hằng số, và tại $z = e^{-\pi i/6}$ nó là $(e^{\pi i/12})^3 = e^{\pi i/4}$. Bây giờ lấy $z > 0$, nơi $\vartheta_L(z) > 0$. Đừng lấy điểm bất động: $\vartheta_L$ có thể bằng $0$ ở đó.
:::

::: hint exr:psum-oversampling
1. Các hàm hộp là $\mathbf{1}$ trên $[-\frac W2, \frac W2]$ và $\frac{1}{W-1}$ trên $[-\frac{W-1}{2}, \frac{W-1}{2}]$.
2. Chuỗi $\frac1W \sum_n f(\frac nW) e_n$ là mở rộng của $\hat f$ với chu kỳ $W$, theo @eq:psum-band-series. Nó bằng $0$ với $\frac12 < |\xi| < W - \frac12$. Vậy tích của nó với $\hat\kappa$ là $\hat f$. Biến đổi ngược lại từng số hạng.
3. Với $|n| > N \ge 2W|x|$ ta có $|\kappa(x - \frac nW)| \le \frac{C}{n^2}$, nhưng chỉ có $|\operatorname{sinc}(Wx - n)| \le \frac{C}{|n|}$. Dùng bất đẳng thức Cauchy-Schwarz và @eq:psum-sampling-energy.
:::

::: hint exr:psum-zeta-general
1. $\int_0^\infty f(nt) t^{s-1} \, dt = n^{-s} M_f(s)$. Tổng và tích phân đổi chỗ được cho nhau theo @thm:fub-tonelli và @thm:mct-dominated.
2. Vì $f$ và $\hat f$ chẵn, $\sum_{n \ge 1} f(nt) = \frac1t \sum_{k \ge 1} \hat f(\frac kt) + \frac{\hat f(0)}{2t} - \frac{f(0)}{2}$. Đặt $t = \frac1u$ trong tích phân của số hạng thứ nhất trên $(0, 1)$.
3. Tích phân trên $(1, \infty)$ là hàm nguyên theo $s$, nên công thức đúng với $\operatorname{Re} s > 0$, $s \ne 1$, theo @thm:cif-identity. Vế phải của nó không đổi khi $f$ và $\hat f$ đổi chỗ cho nhau và $s$ trở thành $1 - s$. Với hàm Gauss, $M_f(s) = \frac12 \pi^{-s/2} \Gamma(\frac s2)$, và kết quả là $\Lambda(s) = \Lambda(1 - s)$.
:::

::: hint exr:psum-shannon
1. Lấy $W = 2F$. Shannon viết $f$ thành một tích phân trên băng tần và đọc các mẫu của nó như các hệ số Fourier của $\hat f$ ở đó. Điều này bao gồm các hàm có băng tần giới hạn trong $L^2$. Nó không bao gồm sóng $\sin 2\pi F x$.
2. Các hàm là $\sum_{n=1}^{2FT} a_n \operatorname{sinc}(2Fx - n)$ với các số $a_n$ bất kỳ. Dùng @eq:psum-sampling-energy.
3. Cho $f$ và $f'$ bằng $0$ tại các điểm $\frac{2n}{W}$. Biến đổi của $f'$ là $2\pi i \xi \hat f(\xi)$. Viết cả hai họ mẫu như các hệ số Fourier trên $[0, \frac W2]$, bằng cách cộng các giá trị tại $\xi$ và $\xi - \frac W2$. Vậy $\hat f(\xi) + \hat f(\xi - \frac W2) = 0$ và $\xi \hat f(\xi) + (\xi - \frac W2) \hat f(\xi - \frac W2) = 0$ với hầu hết mọi $\xi \in [0, \frac W2]$. Định thức của hệ này là $-\frac W2$.
:::

::: hint exr:psum-jacobi
1. Dùng @eq:psum-poisson tại $x = \frac12$, như trong câu hỏi tự kiểm tra của Mục 7.4.
2. Nếu $m + n$ chẵn, đặt $m = a + b$ và $n = a - b$, nên $m^2 + n^2 = 2a^2 + 2b^2$. Nếu nó lẻ, $a$ và $b$ cả hai nằm trong $\mathbb{Z} + \frac12$. Với $\vartheta_2(t)^2$ một trong hai số $a$, $b$ là số nguyên và số kia nằm trong $\mathbb{Z} + \frac12$.
3. $\vartheta_3^4 - \vartheta_4^4$ là tích của tổng và hiệu của các bình phương.
:::

::: solution exr:psum-theta-compute
Sai số của tổng thứ nhất là $2 \sum_{n > N} e^{-\pi n^2 t}$, và sai số của tổng thứ hai cũng như vậy với $\frac1t$ và $N'$, nhân với $t^{-1/2}$. Phép thử `TestThetaTerms` của gói tìm ra các số nhỏ nhất:

| $t$ | $N$ | $N'$ | $\vartheta(t)$ |
| --- | --- | --- | --- |
| 0.01 | 26 | 0 | 10.0000000000 |
| 0.1 | 8 | 0 | 3.1622776602 |
| 1 | 2 | 2 | 1.0864348112 |

Tại $t = 0.01$ cả hai tổng cho $\vartheta(t) = 10$ và $\sqrt t \, \vartheta(t) = 1$ đến chín chữ số thập phân, tổng thứ nhất từ $53$ số hạng và tổng thứ hai từ một số hạng.
:::

::: solution exr:psum-lean
Viết $\sqrt a$ thành lũy thừa $a^{1/2}$ bằng `Real.sqrt_eq_rpow`, dùng quy luật, và giản ước $\sqrt a \ne 0$.

```lean
import Mathlib

open Real

theorem sqrt_mul_tsum_exp {a : ℝ} (ha : 0 < a) :
    √a * ∑' n : ℤ, Real.exp (-π * a * (n : ℝ) ^ 2) =
      ∑' n : ℤ, Real.exp (-π / a * (n : ℝ) ^ 2) := by
  have h : √a ≠ 0 := (Real.sqrt_pos.2 ha).ne'
  rw [Real.tsum_exp_neg_mul_int_sq ha, ← Real.sqrt_eq_rpow, ← mul_assoc,
    mul_one_div_cancel h, one_mul]
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
