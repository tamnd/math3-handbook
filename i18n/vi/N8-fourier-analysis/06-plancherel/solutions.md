---
title: "Lời giải"
source: content/N8-fourier-analysis/06-plancherel/solutions.md
source_hash: "cdaa5b15"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plch-examples
1. $\int e^{-|x|} \, dx = 2$ và $\int e^{-2|x|} \, dx = 1$, nên $e^{-|x|}$ nằm trong cả hai không gian. Hàm $\frac{1}{1 + |x|}$ không khả tích, vì $\int_0^R \frac{dx}{1 + x} = \ln(1 + R)$, nhưng $\int \frac{dx}{(1 + |x|)^2} = 2$, nên nó nằm trong $L^2$.
2. $\hat s_R(0) = \frac{2}{\pi} \operatorname{Si}(\pi R)$, dần tới $\frac{2}{\pi} \cdot \frac{\pi}{2} = 1 = \chi(0)$.
3. Bình phương của khoảng cách gần bằng $\frac{1}{\pi^2 R}$, như Mục 6.3 chứng tỏ, nên khoảng cách giảm như $R^{-1/2}$. Nhân $R$ với $4$ làm nó giảm một nửa.
:::

::: answer chk:plch-schwartz
1. Ở đây $\hat f = f$, và cả hai vế bằng $\int e^{-2\pi x^2} \, dx = \frac{1}{\sqrt 2}$.
2. $\check g(x) = \hat g(-x)$, và phép đổi biến $x \mapsto -x$ cho $\lVert \check g \rVert_2 = \lVert \hat g \rVert_2 = \lVert g \rVert_2$.
3. Với $b = 2\pi$, $\lVert f \rVert_2^2 = \frac{\sqrt\pi}{2 (2\pi)^{3/2}} = \frac{1}{4\sqrt2 \, \pi}$. Vì $\hat f = -i f$, biến đổi có cùng chuẩn.
:::

::: answer chk:plch-extension
1. Cho trước $\varepsilon > 0$, lấy $\delta = \varepsilon$. Khi đó $\lVert f - g \rVert < \delta$ cho $\lVert T f - T g \rVert < \varepsilon$.
2. $f$ nằm trong $L^1 \cap L^2$, nên $\mathcal{F} f(\xi) = \int_0^1 e^{-2\pi i x \xi} \, dx = \frac{1 - e^{-2\pi i \xi}}{2\pi i \xi} = e^{-\pi i \xi} \frac{\sin \pi \xi}{\pi \xi}$.
3. Hàm $\frac{\sin 2\pi x}{2\pi x} = s(2x)$ có biến đổi $\frac12 \chi(\frac{\xi}{2}) = \frac12 \mathbf{1}_{[-1, 1]}$. Cả hai hàm đều thực, nên tích phân là $\langle \chi, \frac12 \mathbf{1}_{[-1, 1]} \rangle = \frac12$.
:::

::: answer chk:plch-hermite
1. $H_2 = 2y \cdot 2y - 2 = 4y^2 - 2$, và $H_3 = 2y (4y^2 - 2) - 4 \cdot 2y = 8y^3 - 12y$.
2. $\lVert h_2 \rVert_2^2 = 2^{3/2} \cdot 2 = 4\sqrt2$.
3. $\mathcal{F} f = -i e_1 + i e_3$. Đây không phải là một bội của $e_1 + e_3$, vì $e_1$ và $e_3$ độc lập. Vậy $f$ không phải là một vectơ riêng.
:::

::: answer chk:plch-convolution
1. $|f g| \le \frac12 (|f|^2 + |g|^2)$, một hàm khả tích.
2. $A_f(x)$ là độ dài của $[0, 2] \cap [-x, 2 - x]$, nên $A_f(x) = \max(2 - |x|, 0)$.
3. Đổi biến $y = z + x$ trong $A_f(-x) = \int \overline{f(y)} f(y - x) \, dy$. Điều này cho $\int \overline{f(z + x)} f(z) \, dz = \overline{A_f(x)}$.
:::

::: answer chk:plch-hilbert
1. $H(H f) = -f$ và $\lVert H f \rVert_2 = \lVert f \rVert_2$, theo @thm:plch-hilbert-unitary.
2. Phép phản xạ $g \mapsto g(-\cdot)$ giao hoán với $\mathcal{F}$ và $\mathcal{F}^{-1}$. Vậy $\mathcal{F} f$ chẵn, và $m \, \mathcal{F} f$ lẻ vì $m$ lẻ. Do đó $H f$ lẻ.
3. Hàm hộp bị chặn, nhưng biến đổi Hilbert của nó không bị chặn gần $\pm 1$ theo @eq:plch-hilbert-box.
:::

::: answer chk:plch-lp
1. Với $p = 1$, $p' = \infty$, và nó nói rằng $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$. Với $p = 2$, nó nói rằng $\lVert \mathcal{F} f \rVert_2 \le \lVert f \rVert_2$, điều mà định lý Plancherel cải thiện thành một đẳng thức.
2. Với $q = 2$ và $p = 1$, $\lVert \hat f_\lambda \rVert_2 / \lVert f_\lambda \rVert_1 = \lambda^{1/2} \lVert \hat f \rVert_2 / \lVert f \rVert_1$, không bị chặn khi $\lambda \to \infty$ cho hàm Gauss.
3. Với $p = \frac43$ số mũ $\frac14 - \frac{1}{2p} = -\frac18$ âm. Tỉ số giảm theo $|t|$, và giá trị của nó tại $t = 0$ là tỉ số của hàm Gauss $0.936687$.
:::

## Lời giải

::: solution exr:plch-exp-norms
$\lVert f \rVert_2^2 = 2 \int_0^\infty e^{-2ax} \, dx = \frac1a$. Tiếp theo, $\hat f(\xi) = 2 \operatorname{Re} \int_0^\infty e^{-(a + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{a + 2\pi i \xi} = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. Vì $f \in L^1 \cap L^2$, phần 2 của @thm:plch-plancherel cho $4a^2 \int \frac{d\xi}{(a^2 + 4\pi^2 \xi^2)^2} = \frac1a$, và tích phân là $\frac{1}{4a^3}$.
:::

::: solution exr:plch-sinc-square
$\int_{-a}^{a} e^{-2\pi i x \xi} \, dx = \frac{e^{2\pi i a \xi} - e^{-2\pi i a \xi}}{2\pi i \xi} = \frac{\sin 2\pi a \xi}{\pi \xi}$. Hàm chỉ thị nằm trong $L^1 \cap L^2$ với $\lVert \mathbf{1}_{[-a, a]} \rVert_2^2 = 2a$, và định lý Plancherel cho tích phân cần tìm.
:::

::: solution exr:plch-h3
Với $y = \sqrt{2\pi} x$, $H_3(y) = 8y^3 - 12y = 4\sqrt{2\pi} \, (4\pi x^3 - 3x)$. Cho $g = e^{-\pi x^2}$, nên $\hat g = g$. Biến đổi của $x^k g$ là $(\frac{i}{2\pi})^k g^{(k)}$. Ở đây $g' = -2\pi \xi g$ và $g''' = (12\pi^2 \xi - 8\pi^3 \xi^3) g$, nên $x g$ và $x^3 g$ có các biến đổi $-i \xi g$ và $i (\xi^3 - \frac{3\xi}{2\pi}) g$. Do đó $\mathcal{F} h_3 = 4\sqrt{2\pi} \, i \, (4\pi \xi^3 - 6\xi + 3\xi) g = i h_3$.
:::

::: solution exr:plch-double
Với $f \in \mathcal{S}(\mathbb{R}^n)$, $\mathcal{F}(\hat f)(x) = \int \hat f(\xi) e^{2\pi i (-x) \cdot \xi} \, d\xi = f(-x)$ theo @thm:ftr-inversion. Các ánh xạ $f \mapsto \mathcal{F} \mathcal{F} f$ và $f \mapsto f(-\cdot)$ là các phép đẳng cự của $L^2(\mathbb{R}^n)$, nên chúng liên tục. Chúng trùng nhau trên tập trù mật $\mathcal{S}(\mathbb{R}^n)$, nên chúng trùng nhau trên $L^2(\mathbb{R}^n)$.
:::

::: solution exr:plch-oscillator
Theo biến $y = \sqrt{2\pi} x$, $C = \frac{1}{\sqrt{2\pi}} (y - \frac{d}{dy})$ và $D = \frac{1}{\sqrt{2\pi}} (y + \frac{d}{dy})$. Chứng minh của @prop:plch-hermite-transform cho $C h_n = \frac{1}{\sqrt{2\pi}} h_{n+1}$, và $D h_n = \frac{1}{\sqrt{2\pi}} H_n'(y) e^{-y^2/2} = \frac{2n}{\sqrt{2\pi}} h_{n-1}$. Do đó $C D h_n = \frac{n}{\pi} h_n$ và $D C h_n = \frac{n + 1}{\pi} h_n$, nên $(C D + D C) h_n = \frac{2n + 1}{\pi} h_n$. Mặt khác, $\frac{d}{dx}(x g) = x g' + g$ cho $C D + D C = 2x^2 - \frac{1}{2\pi^2} \frac{d^2}{dx^2}$. Nhân với $2\pi^2$ cho khẳng định.
:::

::: solution exr:plch-sinc-cube
$\hat B(x) = \pi \int_{-1/(2\pi)}^{1/(2\pi)} e^{-2\pi i x \xi} \, d\xi = \frac{\sin x}{x}$. Tích chập $B * B$ là hàm tam giác $\pi^2 \max(\frac1\pi - |\xi|, 0)$, và biến đổi của nó là $(\frac{\sin x}{x})^2$ theo @thm:ftr-convolution. Mọi hàm đều thực, nên định lý Plancherel cho
$$ \int \Big( \frac{\sin x}{x} \Big)^3 dx = \langle \mathcal{F}(B * B), \mathcal{F} B \rangle = \langle B * B, B \rangle = \pi^3 \int_{-1/(2\pi)}^{1/(2\pi)} \Big( \frac1\pi - |\xi| \Big) d\xi = \pi^3 \cdot \frac{3}{4\pi^2} = \frac{3\pi}{4} . $$
:::

::: solution exr:plch-hilbert-cos
Khai triển $\cos(x - y) = \cos x \cos y + \sin x \sin y$. Số hạng có $\frac{\cos y}{y}$ lẻ và có tích phân $0$ trên tập đối xứng. Vậy $H_\varepsilon \cos(x) = \frac{2}{\pi} \sin x \int_\varepsilon^{1/\varepsilon} \frac{\sin y}{y} \, dy$, dần tới $\sin x$ theo tích phân Dirichlet.
:::

::: solution exr:plch-hilbert-interval
Cho $c = \frac{a + b}{2}$ và $r = \frac{b - a}{2}$, nên $\mathbf{1}_{[a, b]}(x) = \mathbf{1}_{[-1, 1]}(\frac{x - c}{r})$. Hàm nhân $-i \operatorname{sgn}(\xi)$ không đổi dưới $\xi \mapsto r \xi$ với $r > 0$, nên $H$ giao hoán với phép co giãn này và với các phép tịnh tiến. Theo @eq:plch-hilbert-box,
$$ H \mathbf{1}_{[a, b]}(x) = \frac{1}{\pi} \ln \Big| \frac{(x - c)/r + 1}{(x - c)/r - 1} \Big| = \frac{1}{\pi} \ln \Big| \frac{x - a}{x - b} \Big| . $$
Hàm này thực, và @thm:plch-hilbert-unitary cho $\lVert H \mathbf{1}_{[a, b]} \rVert_2^2 = b - a$.
:::

::: solution exr:plch-chirp
$\lVert f_t \rVert_p^p = \int e^{-p\pi x^2} \, dx = p^{-1/2}$, nên $\lVert f_t \rVert_p = p^{-1/(2p)}$. Với $q = p'$,
$$ \lVert \hat f_t \rVert_q^q = (1 + t^2)^{-q/4} \int e^{-q\pi \xi^2 / (1 + t^2)} \, d\xi = (1 + t^2)^{-q/4} \Big( \frac{1 + t^2}{q} \Big)^{1/2} , $$
nên $\lVert \hat f_t \rVert_q = q^{-1/(2q)} (1 + t^2)^{-1/4 + 1/(2q)}$. Vì $\frac{1}{2q} = \frac12 - \frac{1}{2p}$, số mũ là $\frac14 - \frac{1}{2p}$, và $c_p = p^{1/(2p)} p'^{-1/(2p')}$. Với $p = 4$, $c_4 = 4^{1/8} (\frac43)^{-3/8} = 1.0676$, và tỉ số là $c_4 (1 + t^2)^{1/8}$, có bậc $t^{1/4}$.
:::

::: hint exr:plch-schwartz-second
$A_f = f^* * f$ với $f^*(x) = \overline{f(-x)}$, và tích chập của hai hàm Schwartz là một hàm Schwartz. Biến đổi của $f^*$ là $\overline{\hat f}$. Phép nghịch đảo cho $A_f(0) = \int |\hat f|^2$, và $A_f(0) = \lVert f \rVert_2^2$. Phép phân cực cho các tích trong.
:::

::: hint exr:plch-gauss-proof
$|A_f| \le |f^*| * |f|$ khả tích, và $A_f$ liên tục theo @prop:lsp-translation. Công thức nhân (@thm:ftr-multiplication) chuyển hàm Gauss sang vế kia. Các nhân $\delta^{-n/2} e^{-\pi |x|^2 / \delta}$ tạo thành một đơn vị xấp xỉ, nên vế phải dần tới $A_f(0) = \lVert f \rVert_2^2$. Vế trái tăng tới $\int |\hat f|^2$ theo sự hội tụ đơn điệu.
:::

::: hint exr:plch-generating
Công thức Taylor cho $t \mapsto e^{-(y - t)^2}$ tại $t = 0$ và @eq:plch-rodrigues cho hàm sinh. Khi đó $\sum_n h_n(x) \frac{t^n}{n!} = e^{t^2} e^{-\pi (x - a)^2}$ với $a = \sqrt{2/\pi} \, t$. Biến đổi của nó là $e^{t^2 - \pi \xi^2 - 2\pi i a \xi}$, chính là chuỗi đó theo $\xi$ với $t$ thay bằng $-it$. Có thể biến đổi chuỗi theo từng số hạng nhờ sự hội tụ bị trội.
:::

::: hint exr:plch-conjugate
Dùng đẳng thức Parseval của Chương 3 (@thm:ltwo-parseval-fejer). Các hệ số của $\tilde{\tilde f}$ là $(-i \operatorname{sgn} n)^2 \hat f(n)$. Một $f$ thực có $\hat f(-n) = \overline{\hat f(n)}$, và tính chất này được giữ nguyên. Hàm trong phần 3 có các hệ số $r^{|n|}$, và $\tilde f(\theta) = \frac{2r \sin \theta}{1 - 2r \cos \theta + r^2}$.
:::

::: hint exr:plch-projections
Tổng $\sum_{k=0}^{3} i^{jk}$ là $4$ nếu $4$ chia hết $j$ và $0$ trong các trường hợp khác. Điều này cho $\sum_k P_k = I$, và với $\mathcal{F}^a \mathcal{F}^b = \mathcal{F}^{a + b}$ và $\mathcal{F}^4 = I$ nó cho $P_j P_k = 0$ với $j \ne k$ và $P_k^2 = P_k$. Vì $(\mathcal{F}^j)^* = \mathcal{F}^{4 - j}$, $P_k^* = P_k$. Nếu $\mathcal{F} f = (-i)^k f$, thì $P_k f = f$.
:::

::: hint exr:plch-plancherel-1910
Nhân là $\int_0^\xi e^{-2\pi i x \eta} \, d\eta$, biến đổi của $\mathbf{1}_{[0, \xi]}$ với $\xi > 0$ và của $-\mathbf{1}_{[\xi, 0]}$ với $\xi < 0$. Với $u, v \in L^2$, định lý Plancherel và @eq:plch-rules cho $\int (\mathcal{F} u) v = \int u (\mathcal{F} v)$. Vậy tích phân bằng $\int_0^\xi \mathcal{F} f(\eta) \, d\eta$, có đạo hàm $\mathcal{F} f(\xi)$ hầu khắp nơi theo định lý vi phân Lebesgue.
:::

::: hint exr:plch-wiener
Với phần 2, $g = e^{-\pi a^2 / 2} \sum_n h_n \frac{t^n}{n!}$ với $t = \sqrt{\pi/2} \, a$, một chuỗi hội tụ trong $L^2$, và gợi ý của @exr:plch-generating cho $W g = \hat g$. Với phần 3, công thức nhân (@thm:ftr-multiplication) và @prop:plch-hermite-transform cho $\int \hat f \, h_n = \int f \, \hat h_n = (-i)^n \int f \, h_n$, và đây là $\int (W f) \, h_n$. Vậy $\hat f - W f$ là tổng của một hàm bị chặn và một hàm thuộc $L^2$, và nó có tích phân $0$ khi nhân với mỗi $h_n$. Chứng minh của @thm:plch-hermite-basis chỉ cần $\int |u(x)| e^{-\pi x^2 + 2\pi |x \xi|} \, dx < \infty$, điều này đúng với các $u$ như vậy. Vậy $\hat f = W f$ hầu khắp nơi.
:::

::: solution exr:plch-hermite-compute
Phép thử của gói thấy rằng ma trận khác ma trận đơn vị ít hơn $10^{-14}$ ở mỗi phần tử, và $\mathcal{F} e_5$ khác $-i e_5$ ít hơn $10^{-14}$ tại mỗi điểm. Theo công thức Euler-Maclaurin, sai số của công thức hình thang là một tổng các số hạng chứa các đạo hàm cấp lẻ của hàm dưới dấu tích phân tại $\pm 10$. Với các hàm Hermite chúng nhỏ hơn nhiều so với sai số làm tròn, nên công thức đúng trong phạm vi làm tròn.
:::

::: solution exr:plch-lean
Đây là phần 1 của @thm:plch-plancherel, rằng phép biến đổi giữ nguyên chuẩn trên $L^2$. Ký hiệu `𝓕` đến từ `open FourierTransform`.

```lean
import Mathlib.Analysis.Fourier.LpSpace

open MeasureTheory FourierTransform

example (f : Lp (α := ℝ) ℂ 2) : ‖𝓕 f‖ = ‖f‖ :=
  MeasureTheory.Lp.norm_fourier_eq f
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
