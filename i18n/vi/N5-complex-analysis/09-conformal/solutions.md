---
title: Lời giải
source: content/N5-complex-analysis/09-conformal/solutions.md
source_hash: "aee493f5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:conf-conformal
1. Ở đây $f'(z) = 3z^2 - 3$, nên $f$ bảo giác trừ tại $\pm 1$. Tại đó $f''(\pm 1) = \pm 6 \ne 0$, nên $f(z) - f(\pm 1)$ có một không điểm cấp $2$, và các góc được nhân đôi.
2. Với $u = x^3 + xy^2$ và $v = x^2 y + y^3$, ma trận Jacobi tại $1$ là $\operatorname{diag}(3, 1)$. Nó không phải là phép nhân với một số phức, nên $f$ không bảo giác tại $1$: góc $\frac{\pi}{4}$ từ $1$ tới $1 + i$ đi tới góc từ $3$ tới $3 + i$.
3. Với $0 < y < \pi$, $e^{x + iy}$ có acgumen $y \in (0, \pi)$, và mọi điểm của $\mathbb{H}$ xuất hiện đúng một lần theo @prop:cps-exp-strip. Đạo hàm $e^z$ không có không điểm.
:::

::: answer chk:conf-mobius
1. Các ma trận là $A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 2 & -1 \\ 0 & 1 \end{pmatrix}$. Khi đó $BA = \begin{pmatrix} 1 & 2 \\ 1 & 0 \end{pmatrix}$ cho $\frac{z + 2}{z}$, và $AB = \begin{pmatrix} 2 & 0 \\ 2 & -1 \end{pmatrix}$ cho $\frac{2z}{2z - 1}$.
2. Theo phần 2 của @thm:conf-mobius-group, ánh xạ ngược là $\frac{-iw - i}{-w + 2} = \frac{i(w + 1)}{w - 2}$.
3. Đường tròn đi qua $0$, nên ảnh của nó là một đường thẳng. Nó chứa $2$ và $1 + i$, có ảnh là $\frac12$ và $\frac{1 - i}{2}$, nên ảnh là đường thẳng $\operatorname{Re} w = \frac12$.
:::

::: answer chk:conf-cross-ratio
1. Ánh xạ $\frac{1 - z}{1 + z}$ gửi $1, 0, -1$ tới $0, 1, \infty$, và $w \mapsto iw$ gửi $0, 1, \infty$ tới $0, i, \infty$. Vậy $T(z) = i \frac{1 - z}{1 + z}$.
2. $(i, 1, -1, -i) = \frac{(i - 1)(-1 + i)}{(2i)(-2)} = \frac{-2i}{-4i} = \frac12$. Nó là số thực, nên các điểm nằm trên một đường tròn, đường tròn đơn vị.
3. Theo @eq:conf-symmetric-circle, $3^* = 1 + \frac{1}{2} = \frac32$.
:::

::: answer chk:conf-disc
1. Phép quay $z \mapsto -iz$ thỏa mãn. Nói chung $\varphi_{-b} \circ \varphi_a$ gửi $a$ tới $b$.
2. Ánh xạ $z \mapsto 3z + 2$, với ma trận $\begin{pmatrix} \sqrt3 & 2/\sqrt3 \\ 0 & 1/\sqrt3 \end{pmatrix}$.
3. Ma trận là thực với định thức $2 - 1 = 1$, nên @prop:conf-half-plane-automorphisms áp dụng được.
:::

::: answer chk:conf-schwarz
1. Đẳng thức xảy ra trong bổ đề Schwarz tại $z_0 = \frac12$, nên $f(z) = e^{i\theta} z$, và $f(\frac12) = \frac12$ cho $f(z) = z$.
2. Theo @thm:conf-schwarz-pick tại $z = 0$, $|f'(0)| \le 1 - \frac14 = \frac34$. Ánh xạ $\varphi_{-1/2}$ có $\varphi_{-1/2}(0) = \frac12$ và đạo hàm $\frac34$ tại $0$.
3. $d(0, \frac12) = \log 3$. Với cặp thứ hai $\rho = \frac{1}{5/4} = \frac45$, nên $d = \log 9$.
:::

::: answer chk:conf-types
1. Ánh xạ $\frac1z$ giữ cố định $\pm 1$, và ma trận của nó nhân với $i$ có định thức $1$ và vết $0$, nên nó là eliptic với $k = -1$. Ánh xạ $-\frac1z$ giữ cố định $\pm i$ và là eliptic với $k = -1$ vì cùng lý do.
2. Ma trận $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ có vết $2$, nên ánh xạ là parabolic với điểm bất động $0$. Lũy thừa bậc $n$ của nó là $\begin{pmatrix} 1 & 0 \\ n & 1 \end{pmatrix}$, nên $T^n(z) = \frac{z}{nz + 1}$.
3. Nó giữ cố định $\infty$ và $\frac{1}{1 - 2i}$, và hệ số nhân tại đó là $2i$. Vì $|2i| \ne 1$ và $2i$ không phải là số dương, ánh xạ là loxodromic.
:::

::: answer chk:conf-catalogue
1. Ánh xạ $z^3$ gửi hình quạt lên $\mathbb{H}$, nên $\frac{z^3 - i}{z^3 + i}$ thỏa mãn.
2. Góc phần tư thứ nhất.
3. Đường elip $\frac{u^2}{(10/3)^2} + \frac{v^2}{(8/3)^2} = 1$.
:::

::: answer chk:conf-schwarz-christoffel
1. Các góc tại $f(0)$ và $f(1)$ là góc vuông, và đỉnh $f(\infty)$ có góc $0$. Trên $(0, 1)$ hàm dưới dấu tích phân là $\frac{-i}{\sqrt{t(1 - t)}}$, nên $f(1) = -i\pi$. Ảnh là nửa dải $\{ \operatorname{Re} w > 0, \ -\pi < \operatorname{Im} w < 0 \}$.
2. $\alpha_k = 1 - \frac{\text{góc}}{\pi}$ cho $\frac12, \frac34, \frac34$, với tổng bằng $2$.
3. Trên $(1, \frac1k)$ thừa số $\sqrt{1 - \zeta^2}$ bằng $-i\sqrt{\zeta^2 - 1}$, và thừa số còn lại dương, nên $f'$ bằng $i$ nhân với một số dương.
:::

::: answer chk:conf-transfer
1. $z^2$ ánh xạ góc phần tư lên $\mathbb{H}$, nên $u = \frac{1}{\pi} \arg z^2 = \frac{2}{\pi} \arg z$.
2. $u \circ f = |z|^4 = (x^2 + y^2)^2$ có toán tử Laplace bằng $16 |z|^2$, và $|f'|^2 \Delta u = |2z|^2 \cdot 4 = 16 |z|^2$.
3. $\operatorname{Im} F = y (1 - \frac{1}{x^2 + y^2})$ triệt tiêu trên trục thực. Tại $\pm i$, $F'(z) = 1 - \frac{1}{z^2} = 2$, nên tốc độ gấp đôi tốc độ tại $\infty$.
:::

## Bài tập

::: solution exr:conf-images
1. Trong @eq:conf-circle, đường thẳng có $A = 0$, $\beta = \frac{i}{2}$ và $D = -1$. Chứng minh của @thm:conf-circles cho $-w\bar w + \frac{i}{2} (w - \bar w) = 0$, tức là $|w|^2 + \operatorname{Im} w = 0$, đường tròn $|w + \frac{i}{2}| = \frac12$.
2. $T(1) = -2$, $T(-1) = 0$ và $T(i) = \frac{-1 - 3i}{5}$. Các điểm này nằm trên đường tròn $|w + 1| = 1$, đó là ảnh. Vì $T(0) = -\frac12$, đĩa đi lên $|w + 1| < 1$.
3. $|T(iy)| = \frac{|iy - 1|}{|iy + 1|} = 1$, nên ảnh là đường tròn đơn vị.
:::

::: solution exr:conf-zero-one-inf
Viết $T(0) = \frac{b}{d}$, $T(\infty) = \frac{a}{c}$ và $T(1) = \frac{a + b}{c + d}$.

1. $T(z) = -\frac{iz + 1}{z + i}$, với ma trận $\frac{1}{\sqrt2} \begin{pmatrix} i & 1 \\ -1 & -i \end{pmatrix}$.
2. $T(z) = \frac{z - 1}{z}$, với ma trận $\begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}$.
3. $T(z) = \frac{3z + 1}{z + 1}$, với ma trận $\frac{1}{\sqrt2} \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$.
:::

::: solution exr:conf-fixed-types
1. Vết $2$ và định thức $1$: parabolic, với điểm bất động $0$ và $\frac{1}{T(z)} = \frac1z + 2$.
2. Định thức $4$, nên bình phương vết đã chuẩn hóa là $\frac{16}{4} = 4$: parabolic, với điểm bất động $1$.
3. Định thức $-2$ và vết $2i$, nên $\tau^2 = \frac{-4}{-2} = 2$: eliptic. Các điểm bất động là $\pm 1$, và $T'(1) = \frac{-2}{(1 + i)^2} = i$.
4. Các điểm bất động là $\infty$ và $-3$, và $T'(-3) = 2$: hyperbolic.
:::

::: solution exr:conf-concyclic
1. Acgumen của một tích là tổng các acgumen theo môđun $2\pi$.
2. Giả sử các điểm nằm trên một đường tròn. Giả sử $z$ và $z_2$ nằm trên cùng một cung giữa $z_1$ và $z_3$. Khi đó các góc tại $z$ và tại $z_2$ chắn dây cung $z_1 z_3$ bằng nhau theo định lý góc nội tiếp, nên hiệu trong phần 1 bằng $0$. Nếu chúng nằm trên các cung khác nhau, các góc có tổng bằng $\pi$, và hiệu bằng $\pi$ theo môđun $2\pi$. Trong cả hai trường hợp, tỉ số kép là số thực.
3. Mọi hiệu đều là bội thực của một hướng $e^{i\theta}$, nên mỗi thương là số thực.
:::

::: solution exr:conf-half-plane-disc
1. Nếu $f$ là một ánh xạ như vậy, $f \circ C^{-1}$ là một tự đẳng cấu của $\mathbb{D}$ giữ cố định $0$, nên nó là một phép quay theo @thm:conf-disc-automorphisms.
2. $C'(i) = \frac{2i}{(2i)^2} = -\frac{i}{2}$, nên $e^{i\theta} = i$, và $f(z) = i \frac{z - i}{z + i}$.
3. $z \mapsto iz$ gửi nửa mặt phẳng phải lên $\mathbb{H}$ và $1$ tới $i$, nên $C(iz) = \frac{z - 1}{z + 1}$ thỏa mãn.
:::

::: solution exr:conf-sector-power
1. Hình quạt $0 < \arg w < \frac{3\pi}{4}$, và cùng hình quạt đó bỏ đi $\overline{\mathbb{D}}$.
2. $z^4$ gửi hình quạt lên $\mathbb{H}$ và $e^{i\pi/8}$ tới $i$, nên $\frac{z^4 - i}{z^4 + i}$ thỏa mãn.
3. Với $\arg z \in (0, 2\pi)$, căn $\sqrt z = |z|^{1/2} e^{i \arg z / 2}$ ánh xạ miền đó lên $\mathbb{H}$, và $\frac{\sqrt z - i}{\sqrt z + i}$ ánh xạ nó lên $\mathbb{D}$.
:::

::: solution exr:conf-distance-zero-r
1. $\frac{2}{1 - t^2} = \frac{1}{1 - t} + \frac{1}{1 + t}$ có nguyên hàm $\log \frac{1 + t}{1 - t}$, và $\rho(0, r) = r$.
2. $\rho(0, z) = |z|$. Vậy $d(0, \frac{i}{2}) = \log 3$. Với cặp thứ hai $\rho = \frac{|i - 1|/2}{|1 - i/4|} = 0.6860$ và $d = 1.6807$.
3. Ở đây $\rho(r, s) = \frac{s - r}{1 - rs}$, và công thức cộng cho $\tanh$ cho $\operatorname{artanh} s - \operatorname{artanh} r = \operatorname{artanh} \frac{s - r}{1 - rs}$.
:::

::: solution exr:conf-finite-order
1. $S \circ T^n \circ S^{-1}$ là $w \mapsto e^{in\alpha} w$, ánh xạ này là ánh xạ đồng nhất đúng khi $e^{in\alpha} = 1$.
2. $T^2(z) = \frac{z - 1}{z}$ và $T^3(z) = z$. Ma trận $\begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ có định thức $1$ và vết $1$, và các điểm bất động là $e^{\pm i\pi/3}$.
3. Các điểm bất động là các nghiệm của một phương trình bậc hai thực có biệt thức $\tau^2 - 4 < 0$, nên chúng là $p$ và $\bar p$. Ánh xạ là eliptic theo @thm:conf-types, và $S(z) = \frac{z - p}{z - \bar p}$ liên hợp nó với một phép quay.
:::

::: solution exr:conf-sine-rectangle
1. $\sin(x + iy) = \sin x \cosh y + i \cos x \sinh y$, và $(\frac{u}{\cosh y})^2 + (\frac{v}{\sinh y})^2 = 1$ với $v \ge 0$. Các tiêu điểm là $\pm \sqrt{\cosh^2 y - \sinh^2 y} = \pm 1$.
2. Hợp của các nửa đường elip này với $0 < y < 1$: nửa trên của phần trong đường elip có các bán trục $\cosh 1 = 1.543$ và $\sinh 1 = 1.175$.
3. Theo @prop:conf-joukowski, các đường tròn $|z| = r$, $1 < r < 2$, lấp đầy phần trong của đường elip có các bán trục $\frac52$ và $\frac32$ bên ngoài $[-2, 2]$, và $J$ đơn ánh ở đó.
:::

::: solution exr:conf-harmonic-measure
1. Mỗi acgumen là phần ảo của một lôgarit chỉnh hình trên $\mathbb{H}$, nên $u$ điều hòa. Với $x$ thực nằm giữa $-1$ và $1$, các acgumen dần tới $\pi$ và $0$, và với $|x| > 1$ chúng dần tới các giá trị bằng nhau.
2. $\pi u = \arg \frac{z - 1}{z + 1}$, hàm này không đổi trên các cung của những đường tròn qua $\pm 1$ theo phần 2 của @thm:conf-cross-ratio.
:::

::: solution exr:conf-schwarz-general
1. $g(z) = f(z)/z^m$ chỉnh hình và $|g| < r^{-m}$ trên $|z| = r$. Cho $r \to 1$ như trong chứng minh của bổ đề.
2. Với $|z| = r < R$, $|f(z)/z| \le \frac{M}{r}$. Nguyên lý môđun cực đại và $r \to R$ cho $|f(z)| \le \frac{M |z|}{R}$, và $|f'(0)| = |g(0)| \le \frac{M}{R}$.
3. Giả sử $|f| \le M$ trên $\mathbb{C}$. Phần 2 cho $f - f(0)$, với chặn $2M$ trên mọi đĩa, cho $|f(z) - f(0)| \le \frac{2M |z|}{R}$ với mọi $R$, nên $f$ là hằng.
:::

::: solution exr:conf-automorphisms-proof
1. Theo @prop:conf-inverse, $(g^{-1})'(0) = \frac{1}{g'(0)}$. Cả hai đều có môđun không vượt quá $1$, nên $|g'(0)| = 1$.
2. Trường hợp đẳng thức làm cho $g$ là một phép quay, và $f = g \circ \varphi_a$.
3. Nếu $f(a) = a$, thì $\varphi_a \circ f \circ \varphi_{-a}$ giữ cố định $0$, nên nó là một phép quay $e^{i\theta} z$, và $f = \varphi_{-a} \circ (e^{i\theta} \varphi_a)$.
:::

::: solution exr:conf-schwarz-pick-proof
1. Ánh xạ $g$ trong chứng minh ở bài là chỉnh hình từ $\mathbb{D}$ vào $\mathbb{D}$ vì là một hợp. Đẳng thức tại $\zeta_0 = \varphi_w(z_0) \ne 0$, hoặc cho $g'(0)$, làm cho $g$ là một phép quay theo bổ đề Schwarz.
2. Từ $1 - |C(z)|^2 = \frac{4 \operatorname{Im} z}{|z + i|^2}$ và $|C'(z)| = \frac{2}{|z + i|^2}$ ta được $\frac{|C'(z)|}{1 - |C(z)|^2} = \frac{1}{2 \operatorname{Im} z}$. Áp dụng @thm:conf-schwarz-pick cho $F = C \circ f \circ C^{-1}$ tại $C(z)$ và dùng quy tắc dây chuyền.
3. Theo bất đẳng thức thứ nhất, $\zeta = \varphi_{1/2}(f(z))$ có $|\zeta| \le |z|$, và $f(z) = \varphi_{-1/2}(\zeta)$. Theo @eq:conf-phi-identity và $|1 + \frac12 \zeta| \le 1 + \frac12 |\zeta|$, $|\varphi_{-1/2}(\zeta)| \le \frac{|\zeta| + \frac12}{1 + \frac12 |\zeta|}$, biểu thức này tăng theo $|\zeta|$.
:::

::: solution exr:conf-symmetry-orthogonal
1. Tại một điểm chung $P$, các đường tròn cắt nhau theo góc vuông đúng khi các bán kính $P - c$ và $P - m$ trực giao. Theo định lý Pythagore, điều này có nghĩa là $|m - c|^2 = R^2 + \rho^2$.
2. Lấy $c = 0$ và $R = 1$, khi đó $z^* = z/|z|^2$. Đường thẳng qua $z$ và $z^*$ đi qua $0$. Với một đường tròn tâm $m$ bán kính $\rho$ qua $z$ và $z^*$, phương tích $|m|^2 - \rho^2$ của $0$ bằng $|z| \, |z^*| = 1$, và phần 1 áp dụng được. Ngược lại, cùng lập luận phương tích cho $|w| = 1/|z|$ trên tia qua $z$, nên $w = z^*$.
3. $T$ ánh xạ các đường tròn qua $z$ và $z^*$ lên các đường tròn qua $Tz$ và $Tz^*$, và bảo toàn các góc vuông tại các điểm của $C$ khác cực điểm. Vậy $Tz$ và $Tz^*$ có tính chất của phần 2 đối với $T(C)$.
:::

::: solution exr:conf-lorentz
1. $(AXA^*)^* = AXA^*$, và $\det (AXA^*) = |\det A|^2 \det X = \det X$. Ánh xạ tuyến tính theo $X$.
2. $A v v^* A^* = (Av)(Av)^*$, và $Av$ đại diện cho $T_A(\xi/\eta)$. Với $\zeta = \xi/\eta$, hướng của tia là $\frac{(x, y, w)}{t} = \big( \frac{2\zeta}{1 + |\zeta|^2}, \frac{|\zeta|^2 - 1}{|\zeta|^2 + 1} \big)$, phép chiếu nổi của $\zeta$.
:::

::: solution exr:conf-lemniscate
1. Trên $[0, 1]$ hàm dưới dấu tích phân dương, và $f(1) = \frac{\varpi}{2}$. Phép đổi biến $\zeta = i\eta$ cho $f(iz) = i f(z)$, và với $z = 1$ đoạn $[0, i]$ đi lên $[0, \frac{i\varpi}{2}]$.
2. Với các tiền đỉnh $1, i, -1, -i$ và mọi $\alpha_k = \frac12$, tích bằng $(1 - z^4)^{-1/2}$. Các góc là $f(i^k) = i^k \frac{\varpi}{2}$, và $f(iz) = i f(z)$ làm cho ảnh đối xứng qua phép quay góc $\frac{\pi}{2}$.
3. $t = \sin u$ cho $\frac{\varpi}{2} = \int_0^{\pi/2} \frac{du}{\sqrt{1 + \sin^2 u}}$, và $K(\frac{1}{\sqrt2}) = \int_0^{\pi/2} \frac{du}{\sqrt{1 - \frac12 \sin^2 u}} = \sqrt2 \int_0^{\pi/2} \frac{du}{\sqrt{1 + \cos^2 u}}$. Phép đổi biến $u \mapsto \frac{\pi}{2} - u$ cho thấy hai tích phân bằng nhau. Chương trình cho $K(\frac{1}{\sqrt2}) = 1.854075$, nên $\varpi = 2.622057$.
:::

::: solution exr:conf-three-points-compute
1. Ma trận là $\begin{pmatrix} -i & i \\ 1 & 1 \end{pmatrix}$ sai khác một thừa số, tức là $S(z) = -i \frac{z - 1}{z + 1}$, với $S(1) = 0$, $S(i) = 1$, $S(-1) = \infty$.
2. $S(-i) = -1$ là số thực, nên $-i$ nằm trên đường tròn. $S(2) = -\frac{i}{3}$ và $S(\frac{1 + i}{2}) = \frac{2 + i}{5}$ không phải là số thực.
3. Hai tỉ số kép khớp nhau tới khoảng $10^{-15}$ lần độ lớn của chúng, sai số làm tròn của một vài phép nhân và phép chia.
:::

::: solution exr:conf-lean
1. và 3. Các bổ đề cho trực tiếp các phát biểu.

```lean
import Mathlib

open Metric Set

example (f : ℂ → ℂ) (hd : DifferentiableOn ℂ f (ball 0 1))
    (h_maps : MapsTo f (ball 0 1) (closedBall 0 1)) (h₀ : f 0 = 0) (z : ℂ) (hz : ‖z‖ < 1) :
    ‖f z‖ ≤ ‖z‖ :=
  Complex.norm_le_norm_of_mapsTo_ball hd h_maps h₀ hz

example (f : ℂ → ℂ) (hd : DifferentiableOn ℂ f (ball 0 1))
    (h_maps : MapsTo f (ball 0 1) (closedBall 0 1)) (h₀ : f 0 = 0) :
    ‖deriv f 0‖ ≤ 1 :=
  Complex.norm_deriv_le_one_of_mapsTo_ball hd (by simpa [h₀] using h_maps) one_pos
```

2. Chứng minh chỉ dùng $|f| \le 1$ trên các đường tròn $|z| = r$, điều này cho $|f(z)/z| \le \frac1r$. Đĩa mở được ánh xạ vào đĩa đóng khi $f$ ánh xạ $\mathbb{D}$ vào $\mathbb{D}$, nên phát biểu Lean tổng quát hơn một chút.
:::
