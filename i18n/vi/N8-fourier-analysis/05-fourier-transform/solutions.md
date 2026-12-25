---
title: "Lời giải"
source: content/N8-fourier-analysis/05-fourier-transform/solutions.md
source_hash: "36293315"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ftr-examples
1. $\int_0^1 e^{-2\pi i x \xi} \, dx = \frac{1 - e^{-2\pi i \xi}}{2\pi i \xi} = e^{-\pi i \xi} \, \frac{\sin \pi \xi}{\pi \xi}$, với giá trị $1$ tại $\xi = 0$, độ dài của $[0, 1]$.
2. @prop:res-gaussian-fourier cho $\int e^{-x^2} e^{i\eta x} \, dx = \sqrt\pi \, e^{-\eta^2/4}$. Với $\eta = -2\pi\xi$, biến đổi là $\sqrt\pi \, e^{-\pi^2 \xi^2}$. Tại $0$, nó bằng $\sqrt\pi = \int e^{-x^2} \, dx$.
3. Với $n$ lẻ, thừa số là $1 + e^{-2} = 1.1353$. Các điểm là đường cong nhân với $0.8647$ tại $n$ chẵn và nhân với $1.1353$ tại $n$ lẻ, nên chúng lần lượt nằm dưới và nằm trên nó.
:::

::: answer chk:ftr-l1
1. $\mathbf{1}_{[0,1]}(x) = \chi(x - \frac12)$, nên biến đổi là $e^{-\pi i \xi} \frac{\sin \pi \xi}{\pi \xi}$.
2. $e^{-|x|} \cos 2\pi x = \frac12 (e^{2\pi i x} + e^{-2\pi i x}) e^{-|x|}$ có biến đổi $\frac{1}{1 + 4\pi^2 (\xi - 1)^2} + \frac{1}{1 + 4\pi^2 (\xi + 1)^2}$.
3. Ma trận hoán đổi $A$ trực giao và đối xứng, nên phần 3 của @prop:ftr-rules cho $\hat f(\xi_1, \xi_2) = \hat f(\xi_2, \xi_1)$.
:::

::: answer chk:ftr-convolution
1. Tích chập là $\Lambda(x) = \max(1 - |x|, 0)$, độ dài phần chung của hai khoảng. Biến đổi của nó là $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$.
2. Phần 2, dùng hai lần, cho $\hat f\,''(0) = -4\pi^2 \int x^2 f$. Vì $\frac{2}{1 + 4\pi^2 \xi^2} = 2 - 8\pi^2 \xi^2 + \cdots$, $\hat f\,''(0) = -16\pi^2$, và $\int x^2 e^{-|x|} \, dx = 4$.
3. Hàm hộp không liên tục, nên nó không thuộc lớp $C^1$ và không có đạo hàm khả tích. Biến đổi của nó chỉ giảm cỡ $\frac{1}{\pi|\xi|}$.
:::

::: answer chk:ftr-gaussian
1. $e^{-\pi y^2/4}$ là $e^{-\pi \delta y^2}$ với $\delta = \frac14$, có biến đổi $2 e^{-4\pi \xi^2}$. Phép tịnh tiến theo $1$ nhân nó với $e^{-2\pi i \xi}$, nên biến đổi là $2 e^{-2\pi i \xi} e^{-4\pi \xi^2}$.
2. $M_2 = \frac{1}{2\pi} M_0 = \frac{1}{2\pi}$ và $M_4 = \frac{3}{2\pi} M_2 = \frac{3}{4\pi^2}$. Công thức cho $\frac{2!}{1! \cdot 4\pi}$ và $\frac{4!}{2! \cdot 16\pi^2}$, cùng các giá trị đó.
3. $A = \operatorname{diag}(1, 4)$ với $\sqrt{\det A} = 2$, nên biến đổi là $\frac12 e^{-\pi (\xi_1^2 + \xi_2^2/4)}$.
:::

::: answer chk:ftr-schwartz
1. Có: nó là một đa thức nhân với hàm Gauss. Không: đạo hàm cấp $k$ của $\sin(e^{x^2})$ chứa $(2x)^k e^{k x^2} \sin^{(k)}(e^{x^2})$, và với $k = 4 > \pi$, tích với $e^{-\pi x^2}$ không bị chặn.
2. Giá trị lớn nhất của $x e^{-\pi x^2}$ đạt tại $x = (2\pi)^{-1/2}$, với giá trị $(2\pi)^{-1/2} e^{-1/2} = 0.24197$.
3. Lấy $\alpha = (1, 0)$ và $\beta = (0, 1)$. Hằng số là $\frac{-2\pi i}{2\pi i} = -1$, và $g = \partial_1 (x_2 f) = x_2 \, \partial_1 f$. Vậy $\xi_1 \, \partial_2 \hat f = -\widehat{x_2 \, \partial_1 f}$.
:::

::: answer chk:ftr-inversion
1. Cả hai vế đều là $\int e^{-2\pi y^2} \, dy = \frac{1}{\sqrt2}$.
2. $\check g(x) = \int e^{-\pi \xi^2} e^{2\pi i (x + 1) \xi} \, d\xi = e^{-\pi (x + 1)^2}$.
3. $f(x) = \frac{1}{\pi (1 + x^2)}$, theo hàng Cauchy của @ex:ftr-four. Mọi $f$ khác như vậy đều bằng nó hầu khắp nơi, theo @cor:ftr-injective.
:::

::: answer chk:ftr-table
1. $\frac{1}{a^2 + x^2} = \frac{\pi}{a^2} \, C(\frac{x}{a})$ với $C(x) = \frac{1}{\pi(1 + x^2)}$. Phần 3 của @prop:ftr-rules cho biến đổi $\frac{\pi}{a} e^{-2\pi a |\xi|}$.
2. Nó là phần thực của $\int \hat \Lambda(\xi) e^{2\pi i \xi / 2} \, d\xi = \Lambda(\frac12) = \frac12$.
3. Số hạng đầu của chuỗi là $\frac{(z/2)^{3/2}}{\Gamma(5/2)}$ với $\Gamma(\frac52) = \frac{3\sqrt\pi}{4}$. Vậy biến đổi tại $0$ bằng $\frac{\pi^{3/2}}{\Gamma(5/2)} = \frac{4\pi}{3}$.
:::

::: answer chk:ftr-link-p3
1. $\varphi(t) = \hat\chi(-\frac{t}{2\pi}) = \frac{\sin(t/2)}{t/2}$.
2. Một luật không nhất thiết có mật độ, chẳng hạn một khối lượng điểm hay luật Cantor. @cor:ftr-injective nói về các hàm trong $L^1$, nên nó chỉ bao gồm các luật có mật độ.
3. $\hat f(\xi) = \int_0^\infty e^{-(1 + 2\pi i \xi) x} \, dx = \frac{1}{1 + 2\pi i \xi}$, và $\varphi(t) = \frac{1}{1 - it}$. Khi đó $|\varphi(t)| = (1 + t^2)^{-1/2}$, một hàm không khả tích. Nó cũng không thể khả tích, vì mật độ có bước nhảy tại $0$ và @prop:chf-density sẽ làm cho mật độ liên tục.
:::

## Bài tập

::: solution exr:ftr-exp-scaled
Tính trực tiếp, $\int e^{-a|x|} e^{-2\pi i x \xi} \, dx = 2 \operatorname{Re} \int_0^\infty e^{-(a + 2\pi i \xi) x} \, dx = 2 \operatorname{Re} \frac{1}{a + 2\pi i \xi} = \frac{2a}{a^2 + 4\pi^2 \xi^2}$. Theo phần 3 của @prop:ftr-rules với $\delta = a$, biến đổi là $\frac1a \cdot \frac{2}{1 + 4\pi^2 \xi^2 / a^2}$, cùng hàm đó. Tại $\xi = 0$, nó bằng $\frac2a = \int e^{-a|x|} \, dx$.
:::

::: solution exr:ftr-gaussian-scaled
Phần 2 của @thm:ftr-gaussian với $\delta = a$ cho $a^{-1/2} e^{-\pi \xi^2 / a}$. Với $a = \frac{1}{2\pi}$, $e^{-x^2/2}$ có biến đổi $\sqrt{2\pi} \, e^{-2\pi^2 \xi^2}$. Biến đổi bằng chính hàm đúng khi $a^{-1/2} = 1$ và $\frac1a = a$, tức là $a = 1$.
:::

::: solution exr:ftr-interval
$\int_a^b e^{-2\pi i x \xi} \, dx = \frac{e^{-2\pi i a \xi} - e^{-2\pi i b \xi}}{2\pi i \xi} = e^{-\pi i (a + b) \xi} \, \frac{\sin \pi (b - a) \xi}{\pi \xi}$. Với $c = \frac{a + b}{2}$ và $\ell = b - a$, $\mathbf{1}_{[a,b]}(x) = \chi(\frac{x - c}{\ell})$ trừ tại hai đầu mút. Các phần 3 và 1 của @prop:ftr-rules cho $\ell \, \hat\chi(\ell \xi) \, e^{-2\pi i c \xi}$, cùng hàm đó. Vì $|\sin t| \le |t|$, môđun không vượt quá $\ell$, và nó cũng không vượt quá $\frac{1}{\pi |\xi|}$, một đại lượng dần tới $0$.
:::

::: solution exr:ftr-modulated
$\cos 2\pi a x = \frac12 (e^{2\pi i a x} + e^{-2\pi i a x})$, nên biến đổi là $\frac12 \big( e^{-\pi (\xi - a)^2} + e^{-\pi (\xi + a)^2} \big)$. Với $a = 2$, nó có hai gò cao gần $\frac12$ với tâm tại $\pm 2$, và rất ít khối lượng gần $0$. Dao động có tần số $a$ dời khối lượng của biến đổi tới $\pm a$.
:::

::: solution exr:ftr-triangle
1. $\Lambda$ chẵn, nên $\hat \Lambda(\xi) = 2 \int_0^1 (1 - x) \cos kx \, dx$ với $k = 2\pi\xi$. Tích phân từng phần cho $\int_0^1 (1 - x) \cos kx \, dx = \frac{1 - \cos k}{k^2}$. Vậy $\hat\Lambda(\xi) = \frac{2 (1 - \cos 2\pi\xi)}{4\pi^2 \xi^2} = \frac{\sin^2 \pi \xi}{\pi^2 \xi^2}$, như trong Mục 5.7.
2. Theo @thm:ftr-convolution, $\Lambda * \Lambda$ có biến đổi $\hat\Lambda^2$, một hàm khả tích. $\Lambda * \Lambda$ liên tục, nên phần 2 của @thm:ftr-inversion tại $0$ cho $\int \hat\Lambda^2 = (\Lambda * \Lambda)(0) = \int \Lambda(y) \Lambda(-y) \, dy = 2 \int_0^1 (1 - x)^2 \, dx = \frac23$.
:::

::: solution exr:ftr-derivative-gaussian
1. Phần 2 của @prop:ftr-derivative cho $\hat g\,' = \widehat{-2\pi i x g}$. Vì $\hat g\,'(\xi) = -2\pi \xi e^{-\pi\xi^2}$, $\widehat{xg}(\xi) = \frac{-2\pi\xi}{-2\pi i} e^{-\pi\xi^2} = -i\xi e^{-\pi\xi^2}$.
2. Áp dụng phần 2 hai lần, $\hat g\,'' = \widehat{(-2\pi i x)^2 g} = -4\pi^2 \widehat{x^2 g}$. Vì $\hat g\,''(\xi) = (4\pi^2 \xi^2 - 2\pi) e^{-\pi\xi^2}$, $\widehat{x^2 g}(\xi) = (\frac{1}{2\pi} - \xi^2) e^{-\pi\xi^2}$.
3. $\hat h(\xi) = (\frac{1}{2\pi} - \xi^2 - \frac{1}{4\pi}) e^{-\pi\xi^2} = -(\xi^2 - \frac{1}{4\pi}) e^{-\pi\xi^2} = -h(\xi)$. Phần 1 nói rằng $\widehat{xg}$ là $-i$ nhân với hàm $\xi \mapsto \xi g(\xi)$. Đây là các trị riêng $-1$ và $-i$ của Chương 6.
:::

::: solution exr:ftr-slow-decay
1. Gần $0$, $x^{a-1}$ khả tích vì $a > 0$, và $e^{-x}$ làm cho phần đuôi khả tích. Với $s > 0$ thực, phép thế $y = sx$ cho $\int_0^\infty x^{a-1} e^{-sx} \, dx = \Gamma(a) s^{-a}$. Cả hai vế đều chỉnh hình trên $\operatorname{Re} s > 0$: vế trái là nhờ lấy đạo hàm dưới dấu tích phân, với hàm trội trên $\operatorname{Re} s \ge \sigma > 0$ là $x^{a-1}(1 + x) e^{-\sigma x}$. Theo định lý đồng nhất, chúng bằng nhau trên đó. Đặt $s = 1 + 2\pi i \xi$.
2. $|\hat f_a(\xi)| = \Gamma(a) (1 + 4\pi^2 \xi^2)^{-a/2}$, một hàm có dáng điệu như $\Gamma(a) (2\pi |\xi|)^{-a}$. Với $a \le 1$, hàm này không khả tích. Cho trước $p > 0$, $f_a$ với $a = \min(p, 1)/2$ có biến đổi không phải là $O(|\xi|^{-p})$.
:::

::: solution exr:ftr-radial-plane
1. Theo @prop:ftr-radial, ta có thể lấy $\xi = (\rho, 0)$ với $\rho = |\xi|$. Trong tọa độ cực $x = (r \cos\theta, r\sin\theta)$, $\hat f(\xi) = \int_0^\infty g(r) \big( \int_0^{2\pi} e^{-2\pi i \rho r \cos\theta} \, d\theta \big) r \, dr = 2\pi \int_0^\infty g(r) J_0(2\pi\rho r) \, r \, dr$, theo @thm:cvar-polar và @thm:fub-fubini.
2. Hàm Gauss cho $\int_0^\infty e^{-\pi r^2} J_0(2\pi\rho r) \, r \, dr = \frac{1}{2\pi} e^{-\pi\rho^2}$. Với $e^{-|x|}$, @eq:ftr-exp-rn khi $n = 2$ là $\frac{2\pi}{(1 + 4\pi^2\rho^2)^{3/2}}$, nên $\int_0^\infty e^{-r} J_0(2\pi\rho r) \, r \, dr = (1 + 4\pi^2\rho^2)^{-3/2}$.
:::

::: solution exr:ftr-multiplication-check
Vế trái của @eq:ftr-multiplication là $\int_{-1/2}^{1/2} \frac{2}{1 + 4\pi^2 y^2} \, dy$. Với $u = 2\pi y$, nó bằng $\frac{2}{\pi} \int_0^\pi \frac{du}{1 + u^2} = \frac2\pi \arctan \pi$. Vế phải là $\int e^{-|x|} \hat\chi(x) \, dx$, tích phân trong đề bài.
:::

::: solution exr:ftr-heat
1. Lấy biến đổi theo $x$ với $t$ cố định. Theo @eq:ftr-decay, $\widehat{\partial_x^2 u} = -4\pi^2 \xi^2 \hat u$, nên $\partial_t \hat u(t, \xi) = -4\pi^2 \xi^2 \hat u(t, \xi)$ với mỗi $\xi$. Vì $\hat u(t, \xi) \to \hat f(\xi)$ khi $t \to 0$, nghiệm là $\hat u(t, \xi) = e^{-4\pi^2 t\xi^2} \hat f(\xi)$.
2. $K_t = G_\delta$ với $\delta = 4\pi t$, nên $\hat K_t(\xi) = e^{-4\pi^2 t \xi^2}$ theo @eq:ftr-gauss-kernel. Theo @thm:ftr-convolution, $K_t * f$ có biến đổi $\hat u(t, \cdot)$, và @cor:ftr-injective cho $u(t, \cdot) = K_t * f$. Dòng nhiệt trong thời gian $t$ là trung bình Gauss của @eq:ftr-gauss-means với $\delta = 4\pi t$.
:::

::: solution exr:ftr-lean
Tích phân trong Mathlib là tích phân Bochner, bằng $0$ với một hàm không khả tích. Nếu $f$ không khả tích thì $x \mapsto e^{-2\pi i x \xi} f(x)$ cũng không khả tích, với mọi $\xi$, vì hai hàm có cùng môđun. Vậy `𝓕 f = 0`, và giới hạn đúng ngay lập tức. Ví dụ thứ ba chứng minh điều này bằng `Real.fourierIntegral_convergent_iff`, định lý nói rằng hàm dưới dấu tích phân khả tích đúng khi `f` khả tích. Ví dụ thứ hai là cận $|\hat f(\xi)| \le \lVert f \rVert_1$.

```lean
import Mathlib

open Filter MeasureTheory
open scoped Topology FourierTransform RealInnerProductSpace

example (f : ℝ → ℂ) : Tendsto (𝓕 f) (cocompact ℝ) (𝓝 0) :=
  Real.zero_at_infty_fourier f

example (f : ℝ → ℂ) (ξ : ℝ) : ‖𝓕 f ξ‖ ≤ ∫ x, ‖f x‖ :=
  Real.norm_fourier_le_integral_norm f ξ

example (f : ℝ → ℂ) (hf : ¬ Integrable f) : 𝓕 f = 0 := by
  ext ξ
  rw [Real.fourier_eq, Pi.zero_apply]
  exact integral_undef fun h => hf ((Real.fourierIntegral_convergent_iff ξ).1 h)
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::

::: solution exr:ftr-trapezoid
Phép thử `TestTrapezoidError` của gói kiểm tra rằng sai số bằng $\frac{h^2}{6} = 1.6667 \cdot 10^{-5}$ với độ lệch không quá $2 \cdot 10^{-8}$ tại cả mười điểm, và tổng trên $[-40, 40]$ khớp với dạng đóng tới $10^{-12}$. Đặt $w = q e^{-i\theta}$ với $\theta = 2\pi h \xi$. Tổng trên $h\mathbb{Z}$ là $h \big( 1 + \frac{w}{1 - w} + \frac{\overline w}{1 - \overline w} \big) = h \, \frac{1 - |w|^2}{|1 - w|^2} = \frac{h(1 - q^2)}{1 - 2q\cos\theta + q^2}$. Tại $\xi = 0$, nó bằng $h \frac{1 + q}{1 - q} = h \coth \frac h2$, mà phép thử cho là $2.0000167$. Từ $\coth y = \frac1y + \frac y3 + O(y^3)$, $h \coth \frac h2 = 2 + \frac{h^2}{6} + O(h^4)$. Tại $\xi$ khác, khai triển dạng đóng theo $h$ với $\xi$ cố định: sai số là $\frac{h^2}{6} + O(h^4)$. Chương 7 giải thích sai số này là $\sum_{k \ne 0} \hat f(\xi + \frac kh) \approx \sum_{k \ne 0} \frac{h^2}{2\pi^2 k^2} = \frac{h^2}{6}$.
:::

::: hint exr:ftr-rl-translation
Phép thế $x \mapsto x - h$ cho $\hat f(\xi) = e^{2\pi i h \cdot \xi} \int f(x - h) e^{-2\pi i x \cdot \xi} \, dx$. Lấy trung bình hai công thức của $\hat f(\xi)$. Khi $|\xi| \to \infty$, $|h| = \frac{1}{2|\xi|} \to 0$.
:::

::: hint exr:ftr-schwartz-bounds
Với phần 1, $\int |f| \le \int \frac{dx}{1 + x^2} \cdot \sup (1 + x^2)|f|$. Với phần 2, @eq:ftr-schwartz-rule khi $\alpha = \beta = 1$ có một thừa số có môđun $1$ và $g = (xf)' = f + x f'$; áp dụng phần 1 cho $g$. Với phần 3, $\hat f = f$, và $\lVert f \rVert_{1,1} = 2\pi \sup x^2 e^{-\pi x^2} = \frac2e$. Vế phải là $\pi \big( 1 + \frac2e + \frac{1}{\pi e} + \frac{8}{\pi e^2} \big)$.
:::

::: hint exr:ftr-abel-inversion
$P_t(x) = \frac1t C(\frac xt)$ với mật độ Cauchy $C$, nên phần 3 của @prop:ftr-rules và hàng Cauchy cho $\hat P_t$. Với phần 2, áp dụng @thm:ftr-multiplication cho $g(\xi) = e^{2\pi i x \xi} e^{-2\pi t|\xi|}$, có biến đổi $P_t(y - x)$ theo phần 2 của @ex:ftr-four và phần 3 của @prop:ftr-rules. Các phần đuôi $\int_{|x| > \eta} P_t = 1 - \frac2\pi \arctan \frac\eta t$ dần tới $0$.
:::

::: hint exr:ftr-gaussian-ode
Theo phần 2 của @prop:ftr-derivative, $\hat g\,'$ là biến đổi của $-2\pi i x g = i g'$, và theo phần 1, nó bằng $i \cdot 2\pi i \xi \hat g = -2\pi \xi \hat g$. Khi đó $(e^{\pi\xi^2} \hat g)' = 0$, và $\hat g(0) = \int e^{-\pi x^2} \, dx = 1$. Với phần 3, $e^{-\pi|x|^2}$ là tích của các hàm một biến, và định lý Fubini tách biến đổi của nó thành một tích.
:::

::: hint exr:ftr-fourier-integral
Với $F$ chẵn, $\hat F(\xi) = 2 \int_0^\infty F(\alpha) \cos 2\pi \xi \alpha \, d\alpha$ và $F(x) = 2 \int_0^\infty \hat F(\xi) \cos 2\pi x \xi \, d\xi$; đặt $q = 2\pi\xi$. Phần lẻ cho một công thức sin, và cộng hai công thức cho $\pi F(x) = \int_0^\infty dq \int F(\alpha) \cos q(x - \alpha) \, d\alpha$. Fourier coi tích phân theo $q$ là một tổng trên các điểm $q = k \, dq$, một chuỗi cosin có chu kỳ $\frac{2\pi}{dq}$, tìm $Q$ từ các hệ số của chuỗi đó, rồi cho $dq \to 0$. Cách này đổi thứ tự một giới hạn với một tổng vô hạn. Với hàm hộp, @prop:ftr-dirichlet-integral cho giới hạn tại mọi điểm, với giá trị $\frac12$ tại các bước nhảy.
:::

::: hint exr:ftr-schwartz-book
Với phần 1, nếu mọi $x^\alpha \partial^\beta f$ bị chặn thì $|x|^2 = \sum_j x_j^2$ cho $|x^\alpha \partial^\beta f(x)| \le |x|^{-2} \sum_j \lVert f \rVert_{\alpha + 2e_j, \beta}$, và điều này chứng tỏ sự giảm; so sánh các nửa chuẩn với các trọng số $(1 + |x|^2)^N$. Với phần 2, $\lVert g \rVert_p^p \le \lVert g \rVert_\infty^{p-1} \lVert g \rVert_1$, và $\lVert g \rVert_1 \le C \sup (1 + |x|^2)^n |g(x)|$ không vượt quá một tổng hữu hạn các nửa chuẩn của $g = f_k - f$. Với phần 3, $T(\hat\varphi)$ phải được xác định, điều này cần $\hat\varphi \in \mathcal{S}$, và @thm:ftr-multiplication chứng tỏ rằng nó khớp với $\hat f$ khi $T$ là phép lấy tích phân nhân với $f \in L^1$.
:::
