---
title: "Ứng dụng, và trường hợp nhiều biến"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/03-sdpt-laplace-use.md
source_hash: "2fa20f77"
translator: agent
reviewed_by: ""
---

## Ba tích phân

::: example ex:sdpt-stirling (Trở lại công thức Stirling)
Với $x > 0$, ta đặt $t = xs$ trong tích phân Euler:
$$ \Gamma(x + 1) = \int_0^\infty t^x e^{-t} \, dt = x^{x+1} \int_0^\infty e^{-x(s - \ln s)} \, ds . $$ {#eq:sdpt-gamma}
Hàm $\varphi(s) = s - \ln s$ có điểm cực tiểu tại $s = 1$, với $\varphi(1) = 1$, $\varphi_2 = 1$, $\varphi_3 = -2$ và $\varphi_4 = 6$. Theo @eq:sdpt-correction với $g = 1$, ta có $A = -\frac68 + \frac{20}{24} = \frac1{12}$. Vậy @cor:sdpt-interior cho
$$ \Gamma(x + 1) = \sqrt{2\pi x} \; x^x e^{-x} \Big( 1 + \frac{1}{12x} + O \Big( \frac1{x^2} \Big) \Big) \qquad (x \to \infty) . $$ {#eq:sdpt-stirling}
Kết quả này khớp với các số hạng đầu tiên của chuỗi Stirling (@thm:eums-stirling). Với $x = 10$, thương của $10!$ và $\sqrt{20\pi} \, 10^{10} e^{-10}$ là $1.00836536$, còn $1 + \frac{1}{120} = 1.00833333$.
:::

::: example ex:sdpt-binomial (Hệ số nhị thức ở giữa)
Số $\binom{2n}{n}$ là số hạng hằng của $(e^{i\theta} + e^{-i\theta})^{2n} = (2 \cos\theta)^{2n}$. Ta lấy tích phân trên một chu kỳ. Hàm $\cos^{2n} \theta$ có chu kỳ $\pi$, nên
$$ \binom{2n}{n} = \frac{4^n}{\pi} \int_{-\pi/2}^{\pi/2} \cos^{2n} \theta \, d\theta . $$ {#eq:sdpt-binomial}
Ở đây $x = n$ và $\varphi(\theta) = -2 \ln \cos\theta = \theta^2 + \frac{\theta^4}6 + \cdots$, nên $\varphi_2 = 2$, $\varphi_3 = 0$ và $\varphi_4 = 4$. Khi đó $A = -\frac{4}{32} = -\frac18$, và
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \Big( 1 - \frac{1}{8n} + O \Big( \frac{1}{n^2} \Big) \Big) . $$ {#eq:sdpt-binomial-form}
Với $n = 50$, thương của $\binom{100}{50}$ và $\frac{4^{50}}{\sqrt{50\pi}}$ là $0.99750316$, còn $1 - \frac{1}{400} = 0.9975$.
:::

::: example ex:sdpt-cos-integral (Cực tiểu tại một đầu mút có tính đối xứng)
Đặt $B(x) = \int_0^\pi e^{x \cos t} \, dt$. Điểm cực tiểu của $\varphi(t) = -\cos t$ là đầu mút 0. Hàm dưới dấu tích phân là hàm chẵn, nên $B(x)$ bằng một nửa tích phân trên $(-\pi, \pi)$. Tại 0, ta có $\varphi_2 = 1$, $\varphi_3 = 0$ và $\varphi_4 = -1$, nên $A = \frac18$ và
$$ \int_0^\pi e^{x \cos t} \, dt = \sqrt{\frac{\pi}{2x}} \; e^x \Big( 1 + \frac{1}{8x} + O \Big( \frac{1}{x^2} \Big) \Big) . $$ {#eq:sdpt-cos-integral}
Tại $x = 10$, thương của $B(10)$ và $\sqrt{\frac{\pi}{20}} \, e^{10}$ là $1.013291$, và một số hạng hiệu chỉnh cho $1.0125$. Số hạng tiếp theo của biểu thức trong ngoặc là $\frac{9}{128x^2} = 0.000703$. Trong Chương 9, hàm $\frac1\pi B(x)$ là một hàm Bessel.
:::

## Tích phân Laplace cho các đa thức Legendre

Phương pháp Laplace cần một tích phân có số mũ lớn. Các [[legendre-polynomial-ode|đa thức Legendre]] $P_n$ (@def:frob-legendre-poly) được cho bởi các đạo hàm cấp $n$. Công thức Cauchy biến các đạo hàm này thành một tích phân.

::: proposition prop:sdpt-legendre-integral (Tích phân Laplace cho các đa thức Legendre) {lean="none: Mathlib có các đa thức này nhưng không có tích phân này"}
Cho $n \ge 0$ và $x \in \mathbb{C}$, và gọi $r$ là một trong hai số thỏa mãn $r^2 = x^2 - 1$. Khi đó
$$ P_n(x) = \frac1\pi \int_0^\pi \big( x + r \cos\theta \big)^n \, d\theta . $$ {#eq:sdpt-legendre-integral}
:::

::: proof
Với $x = \pm 1$, ta có $r = 0$, và cả hai vế đều bằng $x^n$, vì $P_n(-1) = (-1)^n$. Cho $x \ne \pm 1$. Theo công thức Rodrigues (@prop:frob-rodrigues) và công thức Cauchy cho các đạo hàm (@thm:cif-derivative-formula) trên đường tròn $|t - x| = |r|$,
$$ P_n(x) = \frac{1}{2^n} \cdot \frac{1}{2\pi i} \oint \frac{(t^2 - 1)^n}{(t - x)^{n+1}} \, dt . $$
Ta viết $t = x + r e^{i\theta}$ với $-\pi \le \theta \le \pi$. Điểm này đi quanh đường tròn một lần theo chiều dương, và $\frac{dt}{t - x} = i \, d\theta$. Với $x^2 - 1 = r^2$, ta được
$$ t^2 - 1 = r^2 + 2xr e^{i\theta} + r^2 e^{2i\theta} = 2r e^{i\theta} \big( x + r \cos\theta \big) , $$
nên $\frac{t^2 - 1}{2(t - x)} = x + r \cos\theta$. Tích phân bằng $\frac{1}{2\pi} \int_{-\pi}^\pi (x + r \cos\theta)^n \, d\theta$, và hàm dưới dấu tích phân là hàm chẵn theo $\theta$.
:::

Hai giá trị của $r$ cho cùng một tích phân, vì phép thế $\theta \mapsto \pi - \theta$ đổi dấu $\cos\theta$. Với $x = \cosh a > 1$ và $r = \sinh a$, hàm dưới dấu tích phân dương và có điểm cực đại tại $\theta = 0$, nên phương pháp Laplace áp dụng được. @exr:sdpt-legendre-large làm điều này. Với $x = \cos\alpha \in (-1, 1)$, số $x + r\cos\theta$ là số phức, và môđun $\sqrt{\cos^2 \alpha + \sin^2 \alpha \cos^2 \theta}$ của nó không vượt quá 1. Vậy $|P_n(x)| \le 1$ trên $[-1, 1]$.

## Nhiều biến

Trong $\mathbb{R}^d$, đỉnh trở thành một hàm Gauss của $d$ biến. Ta chỉ tìm số hạng chính. Bù lại, các giả thiết về $\varphi$ và $g$ là yếu. [[hessian-matrix|Ma trận Hesse]] của $\varphi$ là ma trận các đạo hàm riêng cấp hai của hàm này.

::: theorem thm:sdpt-laplace-many (Phương pháp Laplace cho nhiều biến) {lean="none: Mathlib có tích phân Gauss của một dạng toàn phương nhưng không có phương pháp Laplace"}
Cho $\varphi \colon \mathbb{R}^d \to \mathbb{R}$ và $g \colon \mathbb{R}^d \to \mathbb{C}$ là các hàm đo được, giả sử $\int |g| \, e^{-x\varphi} \, dt < \infty$ với $x \ge x_0$, và cho $c \in \mathbb{R}^d$. Giả sử có các điều kiện sau.

1. Với mỗi $\delta > 0$, cận dưới đúng của $\varphi$ trên tập $|t - c| \ge \delta$ lớn hơn $\varphi(c)$.
2. Ở gần $c$, hàm $\varphi$ có các đạo hàm riêng cấp hai liên tục, và ma trận Hesse $H$ của nó tại $c$ xác định dương.
3. Hàm $g$ liên tục tại $c$.

Khi đó
$$ x^{d/2} \, e^{x\varphi(c)} \int_{\mathbb{R}^d} g(t) \, e^{-x\varphi(t)} \, dt \to \frac{(2\pi)^{d/2}}{\sqrt{\det H}} \, g(c) \qquad (x \to \infty) . $$ {#eq:sdpt-many}
:::

::: proof
Ta có thể lấy $c = 0$ và $\varphi(0) = 0$. Theo điều kiện thứ nhất, 0 là một điểm cực tiểu của $\varphi$, nên gradient của $\varphi$ tại 0 bằng 0. Gọi $\lambda > 0$ là giá trị riêng nhỏ nhất của $H$. Theo công thức Taylor, $\varphi(t) = \frac12 t^{\mathsf T} H t + o(|t|^2)$ khi $t \to 0$, và $t^{\mathsf T} H t \ge \lambda |t|^2$. Vậy có $\delta > 0$ sao cho
$$ \varphi(t) \ge \tfrac14 \lambda |t|^2 \quad \text{và} \quad |g(t)| \le |g(0)| + 1 \qquad \text{với } |t| \le \delta . $$

*Ở ngoài hình cầu.* Đặt $m = \inf_{|t| \ge \delta} \varphi > 0$. Với $x \ge x_0$, tích phân trên $|t| \ge \delta$ có môđun không vượt quá $e^{-(x - x_0) m} \int |g| \, e^{-x_0 \varphi} \, dt$. Khi nhân với $x^{d/2}$, đại lượng này tiến tới 0.

*Ở trong hình cầu.* Ta đặt $t = \frac{s}{\sqrt x}$:
$$ x^{d/2} \int_{|t| \le \delta} g(t) \, e^{-x\varphi(t)} \, dt = \int_{|s| \le \delta \sqrt x} g \Big( \frac{s}{\sqrt x} \Big) \, e^{-x \varphi(s/\sqrt x)} \, ds . $$
Với $s$ cố định, hàm dưới dấu tích phân tiến tới $g(0) \, e^{-s^{\mathsf T} H s / 2}$, và môđun của hàm này không vượt quá $(|g(0)| + 1) \, e^{-\lambda |s|^2/4}$. Theo @thm:mct-dominated, giới hạn là $g(0) \int e^{-s^{\mathsf T} H s/2} \, ds$.

*Tích phân Gauss.* Ta dùng @prop:gaussian-integral-rn với ma trận $\frac12 H$, có định thức bằng $2^{-d} \det H$. Tích phân bằng $\frac{(2\pi)^{d/2}}{\sqrt{\det H}}$.
:::

::: example ex:sdpt-trinomial (Ba phần bằng nhau)
Tích phân beta của Euler có một dạng ứng với tam giác $D$ gồm các điểm $(u, v)$ có $u, v > 0$ và $u + v < 1$. Với $w = 1 - u - v$,
$$ \iint_D (uvw)^n \, du \, dv = \frac{(n!)^3}{(3n + 2)!} . $$
Để thấy điều này, hãy đặt $v = (1 - u) s$ và dùng @prop:gz-beta-gamma hai lần. Ở ngoài $D$, ta đặt $g = 0$ và $\varphi = 4 \ln 3$. Ở đây $\varphi = -\ln(uvw)$ nhỏ nhất tại $u = v = w = \frac13$, với $\varphi = 3 \ln 3$. Các đạo hàm cấp hai tại đó là $\varphi_{uu} = \varphi_{vv} = \frac{1}{u^2} + \frac{1}{w^2} = 18$ và $\varphi_{uv} = \frac{1}{w^2} = 9$. Vậy $\det H = 243$, và tích phân tương đương tiệm cận với $27^{-n} \, \frac{2\pi}{9\sqrt3 \, n}$. Vì $(3n + 2)(3n + 1) \sim 9n^2$,
$$ \frac{(3n)!}{(n!)^3} \sim \frac{\sqrt 3}{2\pi n} \, 27^n . $$ {#eq:sdpt-trinomial}
Với $n = 10$, vế trái là $5550996791340$, và vế phải lớn hơn vế trái $2.2\%$.
:::

::: check chk:sdpt-laplace-use
1. Dùng @eq:sdpt-stirling ba lần để tìm lại @eq:sdpt-binomial-form cùng với số hạng hiệu chỉnh đầu tiên.
2. Kiểm tra @eq:sdpt-legendre-integral với $n = 2$.
3. @thm:sdpt-laplace-many cho kết quả gì đối với $\iint e^{-x(u^2 + uv + v^2)} \, du \, dv$ trên $\mathbb{R}^2$? Kết quả đó có chính xác không?
:::
