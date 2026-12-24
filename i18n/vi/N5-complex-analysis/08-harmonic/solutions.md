---
title: Lời giải
source: content/N5-complex-analysis/08-harmonic/solutions.md
source_hash: "fc1097e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:harm-conjugates
1. Hàm $e^z = e^x \cos y + i e^x \sin y$ là hàm nguyên, nên $v = e^x \sin y$ là một liên hợp điều hòa.
2. Không. [[laplacian|Toán tử Laplace]] của $x^2 + y^2$ bằng $4$, nên hàm này không điều hòa, trong khi phần thực của một hàm chỉnh hình là hàm điều hòa.
3. Cho $w = (z - 1)/(z + 1)$. Một giá trị thực $w = t \le 0$ cho $z = (1 + t)/(1 - t) \in (-1, 1]$, và $z = -1$ không thuộc tập này. Vậy trên $\mathbb{C} \setminus [-1, 1]$ giá trị $w$ không thuộc $(-\infty, 0]$, và $\operatorname{Log} w$ chỉnh hình ở đó. Phần thực của nó là hàm đã cho, và $\operatorname{Arg} w$ là một liên hợp điều hòa.
:::

::: answer chk:harm-mean-value
1. Trên đường tròn $u(re^{it}) = r^2 \cos 2t$, và trung bình của $\cos 2t$ bằng $0$. Vậy trung bình bằng $0 = u(0)$.
2. Theo tính chất giá trị trung bình $u(0) = 3$. Hằng số $3$ và $u$ giải cùng một bài toán Dirichlet trên $D(0, 1)$, nên $u = 3$ trên $D(0, 1)$ theo @cor:harm-uniqueness.
3. Không. Một điểm như vậy là một điểm cực đại địa phương của $u$, nên phần 1 của @thm:harm-maximum làm cho $u$ là hằng.
:::

::: answer chk:harm-poisson
1. Với $r = 0.5$ ta có $1 - r^2 = 0.75$. Vậy $P_{0.5}(0) = 0.75/0.25 = 3$, $P_{0.5}(\pi/2) = 0.75/1.25 = 0.6$ và $P_{0.5}(\pi) = 0.75/2.25 = \frac{1}{3}$.
2. Hằng số $u = 1$ điều hòa, và @eq:harm-poisson cho $1 = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, dt$. Với chu kỳ $2\pi$ đây là phần 2.
3. Theo phần 2 của @thm:harm-maximum, giá trị lớn nhất và giá trị nhỏ nhất của $u$ trên $\bar{\mathbb{D}}$ đạt được trên đường tròn, nên chúng nằm trong $[0, 1]$. Theo công thức Poisson, $u(z)$ là một trung bình của các giá trị $u(e^{it}) \in [0, 1]$ với trọng số dương $P_r(\theta - t)$ có trung bình $1$. Vậy $u(z) \in [0, 1]$.
:::

::: answer chk:harm-dirichlet
1. Viết $\sin^2 \theta = \frac{1}{2} - \frac{1}{2} \cos 2\theta$. Số hạng $\cos 2\theta$ là $\operatorname{Re} z^2$ trên đường tròn, nên $u = \frac{1}{2} - \frac{1}{2}(x^2 - y^2)$.
2. Trên đường tròn $\cos 2\theta = \operatorname{Re} z^2$ và $\sin \theta = \operatorname{Re}(-iz)$. Vậy $f(z) = z^2 - iz$.
3. Tại $r = 0$ arctang bằng $0$, nên $u(0) = \frac{1}{2}$. Tại $z = ir$ thương $2r/(1 - r^2)$ tiến tới $+\infty$, nên $u(ir) \to \frac{1}{2} + \frac{1}{2} = 1$. Đây là giá trị biên tại $i$.
:::

::: answer chk:harm-harnack
1. Ở đây $a = 0$, $R = 1$ và $r = \frac{1}{2}$, nên $\frac{R - r}{R + r} = \frac{1}{3}$. Khi đó @eq:harm-harnack cho $\frac{2}{3} \le u(1/2) \le 6$.
2. Khi $z \to 0$ giá trị $\log |z|$ tiến tới $-\infty$, và khi $z \to \infty$ nó tiến tới $+\infty$. Hệ quả cần một hàm điều hòa trên toàn bộ $\mathbb{C}$, mà $\log |z|$ không xác định tại $0$.
3. Không. Hiệu $u_1 - u_0 = x/2$ âm khi $x < 0$. Tổng hội tụ đều địa phương trên $\mathbb{D}$ tới $\operatorname{Re} \frac{1}{1 - z/2} = \operatorname{Re} \frac{2}{2 - z}$.
:::

::: answer chk:harm-reflection
1. Với $\operatorname{Im} z < 0$ ta được $V(z) = -v(\bar z) = -2x(-y) = 2xy$. Vậy $V$ là đa thức $2xy$ trên toàn bộ $\mathbb{C}$.
2. Phần 2 của @thm:harm-schwarz-reflection, với $U = \mathbb{D}$, thác triển $f$ thành một hàm chỉnh hình $F$ trên $\mathbb{D}$. Các không điểm trên $[-\frac{1}{2}, \frac{1}{2}]$ có một điểm giới hạn trong $\mathbb{D}$, nên $F = 0$ theo [[identity-theorem|định lý đồng nhất]]. Vậy $f = 0$.
3. Ban đầu ta không biết $V$ có đạo hàm tại các điểm của $I$. Các giá trị ở hai phía được dán lại với nhau, và chỉ có tính liên tục là rõ ràng. Vì vậy chứng minh dùng @thm:harm-mean-value-converse, định lý này chỉ đòi hỏi tính liên tục và các giá trị trung bình.
:::

::: answer chk:harm-physics
1. Đạo hàm $\Phi'(z) = 1 - 1/z^2$ bằng $0$ tại $z = \pm 1$, nên đây là các điểm dừng. Tại $z = 2$ tốc độ là $|\Phi'(2)| = \frac{3}{4}$.
2. Ở đây $\psi = \operatorname{Im} z^2 = 2xy$, nên các đường dòng là các hypebol $xy = c$. Vận tốc $\overline{2z} = 2x - 2iy$ hướng xuống gần trục $y$ và hướng ra gần trục $x$. Đây là dòng chảy vào một góc, với một điểm dừng tại $0$.
3. Công thức cho $u = \frac{1}{\pi} \int_0^\infty \frac{y \, dt}{(x - t)^2 + y^2} = \frac{1}{\pi} \big( \frac{\pi}{2} + \arctan \frac{x}{y} \big)$. Vậy $u = \frac{1}{2} + \frac{1}{\pi} \arctan \frac{x}{y} = 1 - \frac{\arg z}{\pi}$, với $\arg z \in (0, \pi)$.
:::

## Bài tập

::: solution exr:harm-conjugates
1. Vì $x^2 - y^2 = \operatorname{Re} z^2$ và $2xy = \operatorname{Im} z^2 = \operatorname{Re}(-iz^2)$, lấy $f = (1 - \frac{3i}{2}) z^2$. Khi đó $v = \operatorname{Im} f = 2xy - \frac{3}{2}(x^2 - y^2)$.
2. Hàm $e^{iz} = e^{-y}(\cos x + i \sin x)$ có phần ảo $u$. Vậy $u = \operatorname{Re}(-ie^{iz})$, $f = -ie^{iz}$ và $v = -e^{-y} \cos x$.
3. Vì $\frac{i}{z} = \frac{i(x - iy)}{x^2 + y^2} = \frac{y + ix}{x^2 + y^2}$, lấy $f = i/z$ trên $\mathbb{C} \setminus \{0\}$. Khi đó $v = \frac{x}{x^2 + y^2}$.
:::

::: solution exr:harm-poisson-trig
Đẳng thức $\cos^3 t = \frac{3}{4} \cos t + \frac{1}{4} \cos 3t$ và @eq:harm-poisson-series cho $P[g] = \frac{3}{4} x + \frac{1}{4}(x^3 - 3xy^2)$, vì $\cos 3t$ chuyển thành $\operatorname{Re} z^3$. [[laplacian|Toán tử Laplace]] của $x^3 - 3xy^2$ bằng $6x - 6x = 0$. Đẳng thức $\sin t \cos t = \frac{1}{2} \sin 2t$ cho $P[g] = \frac{1}{2} \operatorname{Im} z^2 = xy$, và $xy$ điều hòa.
:::

::: solution exr:harm-mean-x2y2
Trên đường tròn $x = \alpha + r \cos t$ và $y = \beta + r \sin t$. Vậy
$$ x^2 - y^2 = \alpha^2 - \beta^2 + 2r(\alpha \cos t - \beta \sin t) + r^2 \cos 2t . $$
Các hàm $\cos t$, $\sin t$ và $\cos 2t$ có trung bình $0$ trên $[0, 2\pi]$. Vậy trung bình bằng $\alpha^2 - \beta^2 = u(a)$, với mọi $r > 0$.
:::

::: solution exr:harm-abs-cos
Theo @eq:harm-poisson-series mỗi $\cos 2kt$ trở thành $r^{2k} \cos 2k\theta$, nên
$$ u(re^{i\theta}) = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k + 1}}{4k^2 - 1} r^{2k} \cos 2k\theta . $$
Tại $0$ ta được $u(0) = 2/\pi \approx 0.637$, trung bình của $g$. Tại $z = 1/2$ tổng là $\frac{1}{12} - \frac{1}{240} + \frac{1}{2240} - \frac{1}{16128} + \cdots \approx 0.07956$. Vậy $u(1/2) \approx 0.6366 + 1.2732 \cdot 0.07956 \approx 0.738$.
:::

::: solution exr:harm-unbounded
1. Hàm $\operatorname{Im} z = y$ điều hòa và bằng $0$ trên $\mathbb{R}$. Ngoài ra $-1/z = -\bar z/|z|^2$, nên $\operatorname{Im}(-1/z) = y/(x^2 + y^2)$. Nó là phần ảo của một hàm chỉnh hình trên $\mathbb{H}$, liên tục trên $\bar{\mathbb{H}} \setminus \{0\}$ và bằng $0$ trên $\mathbb{R} \setminus \{0\}$. Cùng với $u = 0$ đây là ba nghiệm cho giá trị biên $0$.
2. Lấy $U = \mathbb{C}$, khi đó $U^+ = \mathbb{H}$ và $I = \mathbb{R}$. Phần 1 của @thm:harm-schwarz-reflection cho một hàm điều hòa $V$ trên $\mathbb{C}$ với $V(z) = -u(\bar z)$ ở dưới trục. Nó bị chặn, nên @cor:harm-liouville làm cho nó là hằng. Nó bằng $0$ trên $\mathbb{R}$, nên $u = 0$.
:::

::: solution exr:harm-half-plane
Với $z \in \mathbb{H}$ ta có $|z + i| \ge 1$, nên $f = \frac{i}{z + i}$ chỉnh hình trên một lân cận của $\bar{\mathbb{H}}$ và $|f| \le 1$. Với $z = x + iy$,
$$ \operatorname{Re} \frac{i}{z + i} = \frac{y + 1}{x^2 + (y + 1)^2} , $$
và tại $y = 0$ biểu thức này bằng $g(x)$. Hàm của @prop:harm-half-plane và $\operatorname{Re} f$ đều bị chặn, điều hòa trên $\mathbb{H}$ và liên tục tới $\mathbb{R}$ với các giá trị $g$. Phần 2 của @exr:harm-unbounded làm cho hiệu của chúng bằng $0$. Vậy $u = \frac{y + 1}{x^2 + (y + 1)^2}$.
:::

::: solution exr:harm-source-vortex
1. Ở đây $\Phi'(z) = 1/z$, nên $v = \overline{1/z} = 1/\bar z = z/|z|^2$, và công thức này đúng trên $\mathbb{C} \setminus \{0\}$. Hàm dòng $\psi = \operatorname{Arg} z$ không đổi trên các tia xuất phát từ $0$, nên các đường dòng là các tia. Trên $|z| = r$ pháp vectơ đơn vị là $z/r$, và $v \cdot (z/r) = |z|^2/(r^2 \cdot r) = 1/r$. Thông lượng bằng $2\pi r \cdot \frac{1}{r} = 2\pi$.
2. Ở đây $\Phi'(z) = -i/z$, nên $v = \overline{-i/z} = i/\bar z = iz/|z|^2$. Hàm dòng $\psi = -\log |z|$ không đổi trên các đường tròn $|z| = r$. Tiếp vectơ đơn vị của đường tròn, theo chiều dương, là $T = iz/r$, và $v \cdot T = 1/r$. Lưu số bằng $2\pi r \cdot \frac{1}{r} = 2\pi$.
:::

::: solution exr:harm-step
Trong @eq:harm-poisson-series mỗi $\sin kt$ trở thành $r^k \sin k\theta = \operatorname{Im} z^k$. Vậy
$$ P[g](z) = \frac{1}{2} + \frac{2}{\pi} \operatorname{Im} \sum_{k \text{ lẻ}} \frac{z^k}{k} = \frac{1}{2} + \frac{1}{\pi} \operatorname{Im} \operatorname{Log} \frac{1 + z}{1 - z} . $$
Chuỗi của lôgarit là hiệu của $\operatorname{Log}(1 + z) = \sum_k (-1)^{k + 1} z^k/k$ và $\operatorname{Log}(1 - z) = -\sum_k z^k/k$. Thương là
$$ \frac{1 + z}{1 - z} = \frac{(1 + z)(1 - \bar z)}{|1 - z|^2} = \frac{1 - r^2 + 2ir \sin\theta}{|1 - z|^2} . $$
Phần thực của nó dương, nên acgumen của nó là $\arctan \frac{2r \sin\theta}{1 - r^2}$. Điều này cho @eq:harm-step.
:::

::: solution exr:harm-schwarz-example
Từ @eq:harm-kernel, $P_{1/2}(t) = \frac{3/4}{5/4 - \cos t} = \frac{3}{5 - 4\cos t}$, nên $g = \frac{1}{3} P_{1/2}$. Chuỗi Fourier của nó là $g(t) = \frac{1}{3} \sum_n 2^{-|n|} e^{int}$. Với $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$, tích phân trong @prop:harm-schwarz-formula là
$$ f(z) = \frac{1}{3} \Big( 1 + 2 \sum_{n \ge 1} \frac{z^n}{2^n} \Big) = \frac{1}{3} \Big( 1 + \frac{2z}{2 - z} \Big) = \frac{2 + z}{3(2 - z)} . $$
Theo cách thứ hai, phép tính đằng sau @eq:harm-kernel-complex cho $\operatorname{Re} \frac{A + B}{A - B} = \frac{|A|^2 - |B|^2}{|A - B|^2}$. Với $A = 2$ và $B = e^{it}$ biểu thức này bằng $\frac{3}{5 - 4\cos t}$. Vậy $\operatorname{Re} \frac{2 + z}{2 - z} = 3g$ trên đường tròn, và ta tìm được cùng hàm $f$. Nó chỉnh hình trên $D(0, 2)$, và $f(0) = \frac{1}{3}$ là số thực.
:::

::: solution exr:harm-poisson-proof
1. Ở đây $|z^*| = 1/|z| > 1$. Hàm $\zeta \mapsto f(\zeta)/(\zeta - z^*)$ chỉnh hình trên đĩa $D(0, \min(R, |z^*|))$, đĩa này chứa đĩa đơn vị đóng. Vậy tích phân bằng $0$ theo @thm:cint-cauchy-disc.
2. Ta có $z - z^* = (|z|^2 - 1)/\bar z$ và $\zeta - z^* = (\zeta \bar z - 1)/\bar z$. Vậy hiệu bằng
$$ \frac{z - z^*}{(\zeta - z)(\zeta - z^*)} = \frac{1 - |z|^2}{(\zeta - z)(1 - \zeta \bar z)} . $$
Với $|\zeta| = 1$ ta có $1 - \zeta \bar z = \zeta (\bar\zeta - \bar z)$, nên mẫu số là $\zeta |\zeta - z|^2$.
3. Theo [[cauchy-integral-formula|công thức tích phân Cauchy]] và phần 1, $f(z) = \frac{1}{2\pi i} \oint f(\zeta) \big( \frac{1}{\zeta - z} - \frac{1}{\zeta - z^*} \big) d\zeta$. Đặt $\zeta = e^{it}$, khi đó $d\zeta = i\zeta \, dt$, và dùng phần 2. Điều này cho công thức của $f$; tại $z = 0$ nó là tính chất giá trị trung bình. Nhân là số thực, nên các phần thực cho @eq:harm-poisson với $u = \operatorname{Re} f$. Một hàm điều hòa $u$ trên một lân cận của $\bar{\mathbb{D}}$ là $\operatorname{Re} f$ trên một đĩa $D(0, R)$ theo @thm:harm-conjugate-exists.
:::

::: solution exr:harm-dirichlet-proof
1. Cho $|g| \le M$, và cho $c_n$ là các hệ số Fourier của $g$, khi đó $|c_n| \le M$. Với $|z| \le \rho < 1$ chuỗi $\frac{e^{it} + z}{e^{it} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-int}$ hội tụ đều theo $t$. Ta lấy tích phân từng số hạng và được $H[g](z) = c_0 + 2 \sum_{n \ge 1} c_n z^n$. Chuỗi lũy thừa này hội tụ trên $\mathbb{D}$, nên $H[g]$ chỉnh hình và $P[g] = \operatorname{Re} H[g]$ điều hòa.
2. Chứng minh của @thm:harm-dirichlet-disc chỉ dùng tính liên tục của $g$ gần $\theta_0$ và tính bị chặn của $g$ ở những nơi khác. Viết $P[g](z) - g(\theta_0) = \frac{1}{2\pi} \int P_r(\theta - t)(g(t) - g(\theta_0)) \, dt$. Chọn $\delta$ với $|g(t) - g(\theta_0)| < \varepsilon$ khi $|t - \theta_0| < \delta$. Phần đó của tích phân nhỏ hơn $\varepsilon$. Với $|\theta - \theta_0| < \delta/2$ phần còn lại không quá $2M \max_{\delta/2 \le |s| \le \pi} P_r(s)$, đại lượng này tiến tới $0$ theo @prop:harm-kernel-properties.
3. Quay đĩa sao cho $\theta_0 = 0$. Cho $s$ là hàm bậc thang trong @eq:harm-step, với $s = 0$ trên $(-\pi, 0)$ và $s = 1$ trên $(0, \pi)$. Đặt $d = g(0^+) - g(0^-)$ và $h = g - ds$. Cả hai giới hạn một phía của $h$ tại $0$ đều bằng $g(0^-)$, nên $h$ liên tục tại $0$ sau khi ta thay đổi một giá trị. Theo phần 2, $P[h](r) \to g(0^-)$. Theo @eq:harm-step, $P[s](r) = \frac{1}{2}$ với mọi $r$. Vậy $P[g](r) = P[h](r) + \frac{d}{2} \to \frac{1}{2}(g(0^-) + g(0^+))$.
:::

::: solution exr:harm-harnack-proof
1. Theo @eq:harm-harnack với $r = h$,
$$ -\frac{2h}{R + h} u(a) \le u(a + he) - u(a) \le \frac{2h}{R - h} u(a) . $$
Chia cho $h$ và cho $h \to 0$. Khi đó $|\nabla u(a) \cdot e| \le \frac{2}{R} u(a)$. Lấy $e$ theo hướng của $\nabla u(a)$.
2. Hàm $u = \operatorname{Re} \frac{1 + z}{1 - z} = \frac{1 - |z|^2}{|1 - z|^2}$ dương trên $\mathbb{D}$, và $u(0) = 1$. Từ $\frac{1 + z}{1 - z} = 1 + 2z + 2z^2 + \cdots$ ta được $u = 1 + 2x + \cdots$, nên $|\nabla u(0)| = 2 = \frac{2}{R} u(0)$ với $R = 1$.
3. Với một hàm điều hòa dương $u$ trên $\mathbb{C}$, phần 1 đúng trên mỗi đĩa $D(a, R)$. Vậy $|\nabla u(a)| \le 2u(a)/R$ với mọi $R > 0$, và $\nabla u(a) = 0$. Một hàm có gradient bằng $0$ trên $\mathbb{C}$ là hằng.
:::

::: solution exr:harm-reflection-proof
1. Đặt $g(z) = \overline{f(\bar z)}$. Với $z$ và $z + h$ thuộc $W^*$,
$$ \frac{g(z + h) - g(z)}{h} = \overline{\Big( \frac{f(\bar z + \bar h) - f(\bar z)}{\bar h} \Big)} \to \overline{f'(\bar z)} $$
khi $h \to 0$. Vậy $g$ chỉnh hình trên $W^*$ và $g'(z) = \overline{f'(\bar z)}$.
2. Theo phần 1, $F$ chỉnh hình trên $U^+$ và trên $U^-$. Nó liên tục trên $U$, vì $f$ nhận giá trị thực trên $I$ và do đó $\overline{f(x)} = f(x)$ ở đó. Lấy một đĩa $D \subseteq U$ quanh một điểm của $I$. Theo [[morera-theorem|định lý Morera]], chỉ cần chứng tỏ $\oint_{\partial T} F \, dz = 0$ với mỗi tam giác $T \subseteq D$. Cắt $T$ bởi trục thực thành các tam giác nằm về một phía và có một cạnh hoặc một đỉnh trên $I$. Cho $T$ là một tam giác như vậy ở trên trục, và cho $T_\varepsilon$ là phần của nó với $\operatorname{Im} z \ge \varepsilon$. Khi đó $\oint_{\partial T_\varepsilon} F \, dz = 0$ theo @thm:cint-cauchy-disc trong tập lồi $D \cap \mathbb{H}$. Khi $\varepsilon \to 0$ các đường $\partial T_\varepsilon$ tiến tới $\partial T$. $F$ liên tục đều trên $T$, nên các tích phân tiến tới $\oint_{\partial T} F \, dz$, do đó tích phân này bằng $0$.
:::

::: solution exr:harm-perron
Ta đưa ra các bước của chứng minh. Mỗi bước chỉ dùng các công cụ của chương này.

1. Cho $v$ đạt giá trị lớn nhất $M$ trên $U$ tại một điểm. Tập $\{v = M\}$ đóng trong $U$. Tại một điểm $b$ của nó, trung bình của $v$ trên các đường tròn nhỏ ít nhất bằng $M$, và $v \le M$, nên $v = M$ trên các đường tròn này. Vậy tập này cũng mở, và nó bằng $U$. Tương tự, một hàm điều hòa dưới $v$ với $\limsup v \le 0$ tại mỗi điểm biên thỏa mãn $v \le 0$ trên $U$. Với $w = \max(v_1, v_2)$ và $w(a) = v_1(a)$, trung bình của $v_1$ ít nhất bằng $v_1(a)$, và trung bình của $w$ ít nhất bằng trung bình của $v_1$.
2. Gọi hàm mới là $V$. Nó liên tục theo @thm:harm-dirichlet-disc. Trên $D(a, r)$ hàm $v - V$ điều hòa dưới với giá trị biên $0$, nên $v \le V$ theo phần 1. Tại các điểm của $D(a, r)$, tính chất giá trị trung bình của $V$ đúng với dấu bằng. Gần các điểm bên ngoài $\bar D(a, r)$, $V = v$. Tại một điểm $b$ của đường tròn, $V(b) = v(b)$ không quá trung bình của $v$, và trung bình này không quá trung bình của $V$.
3. Hằng số $\min g$ thuộc $\mathcal{P}$, và phần 1 cho $v \le \max g$ với mỗi $v \in \mathcal{P}$. Vậy $u$ hữu hạn. Cố định $\bar D(a, r) \subseteq U$ và $b \in D(a, r)$. Lấy $v_n \in \mathcal{P}$ với $v_n(b) \to u(b)$. Thay $v_n$ bởi $\max(v_1, \dots, v_n)$ rồi bởi hàm trong phần 2. Điều này cho một dãy tăng trong $\mathcal{P}$ gồm các hàm điều hòa trên $D(a, r)$ và bị chặn trên. @thm:harm-harnack-principle cho một giới hạn điều hòa $W \le u$ trên $D(a, r)$ với $W(b) = u(b)$. Với một điểm thứ hai $c$, làm tương tự với một dãy cũng nhận các giá trị $\max(v_n, w_n)$, trong đó $w_n(c) \to u(c)$. Giới hạn mới $W'$ thỏa mãn $W \le W' \le u$ và $W'(b) = W(b)$. Vậy $W - W' \le 0$ đạt giá trị lớn nhất $0$ tại $b$, và phần 1 của @thm:harm-maximum cho $W' = W$. Vậy $u(c) = W(c)$, và $u = W$ điều hòa trên $D(a, r)$.
4. Cho $v \in \mathcal{P}$ và $\varepsilon > 0$. Hàm $v + \varepsilon \log |z|$ điều hòa dưới trên $D'(0, 1)$. Giới hạn trên của nó không quá $0$ tại đường tròn và bằng $-\infty$ tại $0$, vì $v$ bị chặn trên gần $0$. Theo phần 1 nó không quá $0$, nên $v \le -\varepsilon \log |z|$. Cho $\varepsilon \to 0$. Khi đó $v \le 0$, và vì $0 \in \mathcal{P}$ ta được $u = 0$. Một nghiệm của bài toán Dirichlet sẽ thuộc $\mathcal{P}$, nên nó không quá $0$ và không thể tiến tới $1$ tại $0$.
:::

::: solution exr:harm-harnack-removable
1. Cho $|u| \le M$. Khi đó $|w| \le M$ theo @thm:harm-maximum, nên $|h| \le 2M$, và $h = 0$ trên $|z| = \frac{1}{2}$. Hàm $\phi = h + \varepsilon \log(2|z|)$ điều hòa trên $\delta < |z| < \frac{1}{2}$. Nó bằng $0$ trên đường tròn ngoài. Trên đường tròn trong nó không quá $2M + \varepsilon \log(2\delta)$, đại lượng này âm khi $\delta$ nhỏ. Theo @thm:harm-maximum, $\phi \le 0$ trên hình vành khăn. Mỗi $z$ với $0 < |z| < \frac{1}{2}$ nằm trong một hình vành khăn như vậy.
2. Khi $\varepsilon \to 0$ ta được $h \le 0$. Cùng lập luận cho $-h$ cho $h \ge 0$. Vậy $u = w$ trên $0 < |z| < \frac{1}{2}$. Đặt $u(0) = w(0)$. Khi đó $u$ điều hòa gần $0$, và do đó trên $D(0, 1)$.
3. Một thác triển điều hòa sẽ liên tục tại $0$, nên bị chặn gần $0$. Nhưng $\log |z| \to -\infty$ khi $z \to 0$. Giả thiết không thỏa mãn là tính bị chặn.
:::

::: solution exr:harm-compute
1. Giá trị chính xác là $0.7379180882$. Chương trình cho $0.7330827781$ với $N = 16$, $0.7376114319$ với $N = 64$ và $0.7378989140$ với $N = 256$. Các sai số là $4.8 \cdot 10^{-3}$, $3.1 \cdot 10^{-4}$ và $1.9 \cdot 10^{-5}$. Mỗi bước nhân $N$ với $4$ và chia sai số cho $16$, nên sai số giảm như $N^{-2}$. Công thức hình thang trên $N$ điểm cộng thêm vào trung bình các hệ số Fourier của hàm dưới dấu tích phân tại các bội của $N$. Với $|\cos t|$ các hệ số này có cỡ $1/N^2$. Với một đa thức lượng giác bậc $d$ chúng có cỡ $r^{N - d}$, nên sai số giảm theo cấp số nhân.
2. Giá trị tại nút $(0.5, 0)$ là $0.731818$ với $m = 20$ (1377 vòng quét), $0.734475$ với $m = 40$ (4971 vòng quét) và $0.736057$ với $m = 80$ (18062 vòng quét). Các sai số là $6.1 \cdot 10^{-3}$, $3.4 \cdot 10^{-3}$ và $1.9 \cdot 10^{-3}$, nên chúng giảm như $h$. Các giá trị biên nằm tại các nút lưới gần đường tròn, không nằm trên nó, và điều này gây ra một sai số cỡ $h$. Tích phân Poisson với $N = 256$ chính xác hơn lưới mịn nhất, và nó chỉ tốn $256$ số hạng thay vì hàng triệu lần cập nhật.
:::

::: solution exr:harm-lean
Hai giả thiết cho một hiệu điều hòa nhờ `HarmonicOnNhd.sub`. Tính chất giá trị trung bình cho hiệu đó biến trung bình thành $(u - w)(c)$, và theo định nghĩa đây là $u(c) - w(c)$.

```lean
import Mathlib

open InnerProductSpace Metric

/-- The mean value property for one harmonic function. -/
example (u : ℂ → ℝ) (c : ℂ) (R : ℝ) (hu : HarmonicOnNhd u (closedBall c |R|)) :
    Real.circleAverage u c R = u c :=
  hu.circleAverage_eq

/-- The mean of a difference of two harmonic functions. -/
example (u w : ℂ → ℝ) (c : ℂ) (R : ℝ) (hu : HarmonicOnNhd u (closedBall c |R|))
    (hw : HarmonicOnNhd w (closedBall c |R|)) :
    Real.circleAverage (u - w) c R = u c - w c := by
  rw [(hu.sub hw).circleAverage_eq]
  rfl
```
:::
