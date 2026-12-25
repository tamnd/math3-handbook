---
title: "Các nhân"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/04-hip-kernels.md
source_hash: "a8212afd"
translator: agent
reviewed_by: ""
---

Nhiều toán tử có dạng $Tf(y) = \int_X K(y, x) f(x) \, d\mu(x)$ với một nhân đo được $K$. Các cận của $K$ nói gì về $T$?

::: corollary cor:hip-young (Bất đẳng thức Young) {lean="none: Mathlib has convolution but not Young's inequality for its norms"}
Cho $1 \le p, q, r \le \infty$ với $1 + \frac1q = \frac1p + \frac1r$. Nếu $f \in L^p(\mathbb{R}^n)$ và $g \in L^r(\mathbb{R}^n)$, thì $f * g$ tồn tại hầu khắp nơi, và $\lVert f * g \rVert_q \le \lVert f \rVert_p \lVert g \rVert_r$.
:::

::: proof
Cố định $g \in L^r$, và đặt $Tf = f * g$. Theo @prop:lsp-young-convolution, $T$ có chuẩn không quá $\lVert g \rVert_r$ từ $L^1$ đến $L^r$, và tích phân hội tụ tuyệt đối hầu khắp nơi. Theo bất đẳng thức Hölder $|f * g| \le \lVert f \rVert_{r'} \lVert g \rVert_r$ ở mọi nơi, nên $T$ có chuẩn không quá $\lVert g \rVert_r$ từ $L^{r'}$ đến $L^\infty$. Do đó $T$ tuyến tính trên $L^1 + L^{r'}$. Điểm ứng với tham số $\theta$ giữa hai điểm này là
$$ \frac1p = 1 - \theta + \frac{\theta}{r'} = 1 - \frac{\theta}{r} , \qquad \frac1q = \frac{1 - \theta}{r} = \frac1p + \frac1r - 1 . $$
Với $0 \le \theta \le 1$ điều này cho mỗi $p$ với $1 \le p \le r'$, và đó là tất cả các số mũ mà với chúng có một $q$ nào đó. Vậy @thm:hip-riesz-thorin chứng minh khẳng định.
:::

## Tiêu chuẩn Schur

Tiêu chuẩn sau dùng hai hàm trọng, như @prop:bop-schur đã làm trên $L^2$.

::: proposition prop:hip-schur (Tiêu chuẩn Schur trên $L^p$) {lean="none: Mathlib has no Schur test for integral operators"}
Cho $\mu$ và $\nu$ là $\sigma$-hữu hạn, cho $K$ đo được trên $Y \times X$, và cho $1 < p < \infty$. Giả sử có các hàm đo được $u > 0$ trên $X$ và $v > 0$ trên $Y$, và các hằng số $A, B$, với
$$ \int_X |K(y, x)| \, u(x)^{p'} d\mu(x) \le A^{p'} v(y)^{p'} , \qquad \int_Y |K(y, x)| \, v(y)^{p} \, d\nu(y) \le B^{p} \, u(x)^{p} $$
với hầu khắp $y$ và hầu khắp $x$. Khi đó $\int_X K(y, x) f(x) \, d\mu(x)$ hội tụ tuyệt đối với hầu khắp $y$ nếu $f \in L^p(\mu)$, và toán tử $T$ có nhân $K$ thỏa mãn $\lVert Tf \rVert_p \le A B \lVert f \rVert_p$.
:::

Đây là **tiêu chuẩn Schur**. Chứng minh tách hàm dưới dấu tích phân thành $|K|^{1/p'} u \cdot |K|^{1/p} u^{-1} |f|$ và dùng bất đẳng thức Hölder và định lý Tonelli (@exr:hip-schur). Lấy $u = v = 1$. Nếu $\int |K(y, x)| \, d\mu(x) \le A_\infty$ với hầu khắp $y$ và $\int |K(y, x)| \, d\nu(y) \le A_1$ với hầu khắp $x$, thì chuẩn trên $L^p$ không quá $A_\infty^{1/p'} A_1^{1/p}$, như trong @thm:hip-riesz-thorin. Các hàm trọng giúp ích khi những tích phân này phân kỳ.

::: proposition prop:hip-hilbert-kernel (Nhân $\frac{1}{x + y}$) {lean="none: Mathlib has neither this operator nor its norm"}
Cho $1 < p < \infty$. Toán tử $Tf(y) = \int_0^\infty \frac{f(x)}{x + y} \, dx$ bị chặn trên $L^p(0, \infty)$, và chuẩn của nó đúng bằng $\frac{\pi}{\sin(\pi/p)}$.
:::

::: proof
*Cận trên.* Nhân này thuần nhất. Cho $0 < a < 1$. Vì $\sin \pi (1 - a) = \sin \pi a$, phép thế $x = y t$ và @eq:res-keyhole (với $1 - a$ thay cho $a$) cho
$$ \int_0^\infty \frac{x^{-a}}{x + y} \, dx = y^{-a} \int_0^\infty \frac{t^{-a}}{1 + t} \, dt = \frac{\pi}{\sin \pi a} \, y^{-a} . $$
Ta dùng $u(x) = v(x) = x^{-1/(p p')}$ trong @prop:hip-schur. Khi đó $u^{p'} = x^{-1/p}$ và $v^p = y^{-1/p'}$. Hai điều kiện đúng với $A^{p'} = \frac{\pi}{\sin(\pi/p)}$ và $B^p = \frac{\pi}{\sin(\pi/p')}$. Hai số này bằng nhau, vì $\frac{\pi}{p'} = \pi - \frac{\pi}{p}$. Vậy $AB = \frac{\pi}{\sin(\pi/p)}$.

*Cận dưới.* Cho $N > 1$, $f(x) = x^{-1/p} 1_{(1,N)}(x)$ và $h(y) = y^{-1/p'} 1_{(1,N)}(y)$. Khi đó $\lVert f \rVert_p^p = \lVert h \rVert_{p'}^{p'} = \log N$, nên $\lVert T \rVert \ge \frac{1}{\log N} \int (Tf) h \, dy$. Thế $x = yt$ rồi $y = N^s$. Điều này cho
$$ \frac{1}{\log N} \int_1^N \! \int_{1/y}^{N/y} \frac{t^{-1/p}}{1 + t} \, dt \, \frac{dy}{y} = \int_0^1 \int_{N^{-s}}^{N^{1-s}} \frac{t^{-1/p}}{1 + t} \, dt \, ds . $$
Với mỗi $s \in (0, 1)$ khoảng bên trong tăng tới $(0, \infty)$ khi $N \to \infty$. Theo định lý hội tụ đơn điệu, vế phải tiến tới $\frac{\pi}{\sin(\pi/p)}$.
:::

@exr:hip-hilbert-compute xét ma trận Hilbert của @thm:bop-hilbert-inequality trên $\ell^p$.

::: example ex:hip-hardy (Toán tử Hardy)
Cho $Hf(y) = \frac1y \int_0^y f(x) \, dx$ trên $(0, \infty)$, trung bình của $f$ trên $(0, y)$. Nhân của nó là $\frac1y 1_{\{x < y\}}$. Cho $1 < p < \infty$. Ta có $Hf(y) = \int_0^1 f(ty) \, dt$, và hàm $y \mapsto f(ty)$ có chuẩn $t^{-1/p} \lVert f \rVert_p$. Vậy $\lVert Hf \rVert_p \le \int_0^1 t^{-1/p} \, dt \, \lVert f \rVert_p = p' \, \lVert f \rVert_p$ theo bất đẳng thức tích phân Minkowski (được chứng minh trong lời giải của @exr:hip-beckner). Đây là bất đẳng thức Hardy. @exr:hip-hardy chứng minh nó bằng tiêu chuẩn Schur, và chứng tỏ rằng $p'$ là hằng số tốt nhất.
:::

::: check chk:hip-kernels
1. Bất đẳng thức Young chặn $f * g$ với $q$ nào nếu $f \in L^{3/2}(\mathbb{R}^n)$ và $g \in L^{6/5}(\mathbb{R}^n)$?
2. Một ma trận có các phần tử không nhỏ hơn $0$, có tổng mỗi hàng không quá $2$ và tổng mỗi cột không quá $8$. Tìm một cận trên cho chuẩn của nó trên $\ell^3$.
3. Toán tử có nhân $\frac{1}{x + y}$ có chuẩn bằng bao nhiêu trên $L^4(0, \infty)$?
:::
