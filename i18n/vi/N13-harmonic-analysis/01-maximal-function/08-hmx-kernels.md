---
title: "Các nhân và giá trị biên"
source: content/N13-harmonic-analysis/01-maximal-function/08-hmx-kernels.md
source_hash: "1561b558"
translator: agent
reviewed_by: ""
---

Một trung bình của $f$ trên hình cầu là một tích chập với $\frac{1}{\omega_n r^n} 1_{B_r(0)}$. Ta chứng minh rằng $Mf$ cũng kiểm soát các tích chập với những nhân khác ở mọi tỉ lệ $t$, nếu nhân nằm dưới một hàm giảm của $|x|$.

Với một hàm $k$ trên $\mathbb{R}^n$ và $t > 0$ cho $k_t(x) = t^{-n} k(x/t)$. Phép này không làm đổi tích phân. Một hàm $\psi$ là một **hàm trội xuyên tâm** của $k$ nếu $|k(x)| \le \psi(x)$ và $\psi(x) = \psi_0(|x|)$ với mọi $x \ne 0$, với một hàm giảm $\psi_0 : (0, \infty) \to [0, \infty)$.

::: theorem thm:hmx-majorant (Tích chập và hàm cực đại) {lean="none: Mathlib không có hàm cực đại Hardy-Littlewood"}
Cho $k$ là một hàm đo được trên $\mathbb{R}^n$ với một hàm trội xuyên tâm $\psi \in L^1(\mathbb{R}^n)$. Với mỗi $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ và mỗi $x$
$$ \sup_{t > 0} \int |k_t(y)| \, |f(x - y)| \, dy \le \lVert \psi \rVert_1 \, Mf(x) . $$ {#eq:hmx-majorant}
Nói riêng $\sup_{t > 0} |f * k_t| \le \lVert \psi \rVert_1 \, Mf$ ở mọi chỗ mà $Mf$ hữu hạn.
:::

Ta cắt $\psi$ thành các tầng nằm ngang. Mỗi tầng là một hình cầu quanh $0$, và với một hình cầu thì khẳng định là định nghĩa của $Mf$.

::: proof
Hàm $\psi_t$ là một hàm trội xuyên tâm của $k_t$ có cùng tích phân với $\psi$. Vậy chỉ cần chứng minh $\int \psi(y) |f(x - y)| \, dy \le \lVert \psi \rVert_1 Mf(x)$ với mỗi hàm trội xuyên tâm. Với $s > 0$ cho $L_s = \{y \ne 0 : \psi(y) > s\}$. Vì $\psi_0$ giảm, $L_s$ rỗng, hoặc nó là một hình cầu mở hay đóng quanh $0$ bỏ đi tâm. Độ đo của nó không quá $\frac1s \lVert \psi \rVert_1$, nên bán kính của nó hữu hạn. Các mặt cầu có độ đo $0$, nên $\int_{L_s} |f(x - y)| \, dy \le |L_s| \, Mf(x)$. Bây giờ $\psi(y) = \int_0^\infty 1_{L_s}(y) \, ds$ với $y \ne 0$, và định lý Tonelli cho
$$ \int \psi(y) |f(x - y)| \, dy = \int_0^\infty \int_{L_s} |f(x - y)| \, dy \, ds \le Mf(x) \int_0^\infty |L_s| \, ds = \lVert \psi \rVert_1 \, Mf(x) . $$ {#eq:hmx-layers}
:::

Hàm Gauss $k(x) = e^{-\pi |x|^2}$ là hàm trội xuyên tâm của chính nó và có tích phân $1$. Vậy $\sup_t |f * k_t| \le Mf$. Nhân $1_{[1, 2]}$ trên đường thẳng có hàm trội $1_{[-2, 2]}$, nên hằng số của nó là $4$ dù tích phân của nó là $1$.

## Nhân Poisson

N8 đã giải bài toán Dirichlet trong nửa mặt phẳng bằng [[poisson-kernel-half-plane|nhân Poisson]] $\frac1\pi \frac{y}{x^2 + y^2}$. Trong $\mathbb{R}^n$ ta tìm các hàm $P_t$ có biến đổi $e^{-2\pi t |\xi|}$. Khi đó $\hat{f}(\xi) e^{-2\pi t|\xi|} e^{2\pi i x \cdot \xi}$ điều hòa theo $n + 1$ biến $(x, t)$, và nó là $\hat{f}(\xi) e^{2\pi i x \cdot \xi}$ tại $t = 0$. Ta biết biến đổi của một hàm Gauss, nên ta viết $e^{-2\pi t|\xi|}$ thành một trung bình của các hàm Gauss. Theo @eq:ftr-subordination với $\beta = 2\pi t |\xi|$
$$ e^{-2\pi t |\xi|} = \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \, e^{-\pi^2 t^2 |\xi|^2 / u} \, du . $$ {#eq:hmx-subordination}
Theo @thm:ftr-gaussian hàm $a^{n/2} e^{-\pi a |x|^2}$ có biến đổi $e^{-\pi |\xi|^2 / a}$. Ta cần $a = \frac{u}{\pi t^2}$. Cùng trung bình đó của các hàm này là
$$ \frac{1}{\sqrt \pi} \int_0^\infty \frac{e^{-u}}{\sqrt u} \Big( \frac{u}{\pi t^2} \Big)^{n/2} e^{-u |x|^2 / t^2} \, du = \frac{t^{-n}}{\pi^{(n+1)/2}} \int_0^\infty u^{\frac{n-1}{2}} e^{-u (1 + |x|^2/t^2)} \, du , $$
và tích phân cuối là $\Gamma\big( \frac{n+1}{2} \big) \big( 1 + \frac{|x|^2}{t^2} \big)^{-(n+1)/2}$.

::: definition def:hmx-poisson (Nhân Poisson và mở rộng Poisson)
Nhân Poisson của nửa không gian $\mathbb{R}^{n+1}_+ = \{(x, t) : x \in \mathbb{R}^n, \, t > 0\}$ là
$$ P_t(x) = c_n \frac{t}{(t^2 + |x|^2)^{(n+1)/2}} , \qquad c_n = \frac{\Gamma\big( \frac{n+1}{2} \big)}{\pi^{(n+1)/2}} . $$ {#eq:hmx-poisson}
Với $1 \le p \le \infty$ và $f \in L^p(\mathbb{R}^n)$, mở rộng Poisson của $f$ là $u(x, t) = P_t * f(x)$.
:::

::: lean def:hmx-poisson
:::

::: proposition prop:hmx-poisson (Các tính chất của nhân Poisson) {lean="none: thư viện này chỉ có tính dương của nhân"}
1. Ta có $P_t > 0$, $\int P_t \, dx = 1$, và $\hat{P_t}(\xi) = e^{-2\pi t |\xi|}$.
2. Với $f \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$, hàm $u$ điều hòa trong $\mathbb{R}^{n+1}_+$.
3. Với $f \in L^p(\mathbb{R}^n)$, $\sup_{t > 0} |u(x, t)| \le Mf(x)$ với mỗi $x$.
:::

::: proof
*Phần 1.* Ta đã tính rằng $P_t$ là một trung bình của các hàm Gauss dương. Mỗi hàm đó có tích phân $1$, và trọng số $\frac{1}{\sqrt\pi} e^{-u} u^{-1/2}$ có tích phân $\frac{1}{\sqrt\pi} \Gamma(\frac12) = 1$. Vậy $\int P_t = 1$ theo định lý Tonelli, và định lý Fubini cho phép ta lấy biến đổi dưới dấu tích phân. Điều này cho @eq:hmx-subordination.

*Phần 2.* Cho $X = (x, t)$ và $N = n + 1$. Với $X \ne 0$ ta có $\Delta |X|^{-N} = 2N |X|^{-N-2}$ và $\partial_t |X|^{-N} = -N t |X|^{-N-2}$. Vậy $\Delta ( t |X|^{-N} ) = t \, \Delta |X|^{-N} + 2 \, \partial_t |X|^{-N} = 0$, và $P_t(x)$ điều hòa theo $(x, t)$. Với $(x, t)$ trong một hình cầu nhỏ trong nửa không gian, $P_t(x - y)$ và các đạo hàm của nó tới cấp $2$ không quá $C (1 + |y|)^{-n-1}$. Hàm này thuộc $L^{p'}$ với mỗi $p'$, nên ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), và $\Delta u = 0$.

*Phần 3.* Ta có $P_t = (P_1)_t$, và $P_1$ là hàm trội xuyên tâm của chính nó với tích phân $1$. Dùng @thm:hmx-majorant.
:::

## Các giới hạn không tiếp tuyến

Hàm $u$ có trở về $f$ ở biên không? Với hầu khắp $x$ ta muốn có giới hạn $f(x)$ dọc theo mỗi đường đi tới $(x, 0)$ mà không đến quá gần biên. Với $\beta > 0$ tập $\{(y, t) : |y - x| < \beta t\}$ là một hình nón có đỉnh tại $(x, 0)$. Một hàm $u$ trên nửa không gian có **giới hạn không tiếp tuyến** $L$ tại $x$ nếu, với mỗi $\beta > 0$, $u(y, t) \to L$ khi $(y, t) \to (x, 0)$ bên trong hình nón này.

::: theorem thm:hmx-fatou (Các giới hạn không tiếp tuyến) {lean="none: chứng minh cần cận của mở rộng Poisson bởi hàm cực đại, mà thư viện này chưa phát biểu"}
Cho $1 \le p \le \infty$, $f \in L^p(\mathbb{R}^n)$, và cho $u$ là mở rộng Poisson của nó.

1. Với mỗi $\beta > 0$ và mỗi $x$
$$ \sup_{|y - x| < \beta t} |u(y, t)| \le C_\beta \, Mf(x) , \qquad C_\beta = (2 + 2\beta^2)^{(n+1)/2} . $$ {#eq:hmx-cone-maximal}
2. Tại mỗi [[lebesgue-point|điểm Lebesgue]] $x$ của $f$, và vì thế với hầu khắp $x$, $u$ có giới hạn không tiếp tuyến $f(x)$.
:::

::: proof
*So sánh các nhân.* Cho $|y - x| < \beta t$. Với mỗi $z$ ta có $|x - z|^2 \le 2|y - z|^2 + 2\beta^2 t^2$, nên $t^2 + |x - z|^2 \le (2 + 2\beta^2)(t^2 + |y - z|^2)$. Do đó
$$ P_t(y - z) \le C_\beta \, P_t(x - z) \qquad (|y - x| < \beta t) . $$ {#eq:hmx-kernel-shift}

*Phần 1.* Theo @eq:hmx-kernel-shift, $|u(y, t)| \le C_\beta \int P_t(x - z) |f(z)| \, dz$, và theo @thm:hmx-majorant số này không quá $C_\beta Mf(x)$.

*Phần 2.* Cho $x$ là một điểm Lebesgue của $f$, và đặt $h(z) = |f(z) - f(x)|$. Vì $\int P_t = 1$, với $|y - x| < \beta t$ thì @eq:hmx-kernel-shift cho
$$ |u(y, t) - f(x)| \le \int P_t(y - z) \, h(z) \, dz \le C_\beta \int P_t(x - z) \, h(z) \, dz . $$
Cho $\varepsilon > 0$. Có $\delta > 0$ sao cho trung bình của $h$ trên $B_r(x)$ không quá $\varepsilon$ với mỗi $r \le \delta$. Tách tích phân cuối tại $|x - z| = \delta$.

*Gần $x$.* Nhân $P_t 1_{B_\delta(0)}$ là một hàm giảm của bán kính với tích phân không quá $1$. Các tầng $L_s$ của nó là các hình cầu có bán kính không quá $\delta$. Vậy @eq:hmx-layers cho nhân này và hàm $h$ chỉ cần các trung bình của $h$ trên các hình cầu có bán kính không quá $\delta$, và tích phân trên $|x - z| < \delta$ không quá $\varepsilon$.

*Xa $x$.* Cho $P_t^\delta = P_t 1_{\{|\cdot| \ge \delta\}}$. Theo bất đẳng thức Hölder
$$ \int_{|x - z| \ge \delta} P_t(x - z) \, h(z) \, dz \le \lVert P_t^\delta \rVert_{p'} \lVert f \rVert_p + |f(x)| \, \lVert P_t^\delta \rVert_1 . $$
Ta có $\lVert P_t^\delta \rVert_\infty \le c_n t \delta^{-n-1} \to 0$ khi $t \to 0$, và $\lVert P_t^\delta \rVert_1 = \int_{|y| \ge \delta/t} P_1 \, dy \to 0$. Với $1 < p' < \infty$ ta dùng $\lVert P_t^\delta \rVert_{p'}^{p'} \le \lVert P_t^\delta \rVert_\infty^{p'-1} \lVert P_t^\delta \rVert_1$. Vậy phần ở xa tiến tới $0$ với mỗi $p$.

Do đó giới hạn trên của $|u(y, t) - f(x)|$ trong hình nón không quá $C_\beta \varepsilon$ với mỗi $\varepsilon$, nên nó là $0$. Hầu hết mọi điểm đều là điểm Lebesgue theo @thm:ldiff-lebesgue-differentiation.
:::

Phần 2 không cần một lớp trù mật nào, và vì thế nó cũng đúng với $p = \infty$. Với khối $f = 1_{[0, 1]}$ trên đường thẳng, $u(x, t) = \frac1\pi \big( \arctan \frac{x}{t} + \arctan \frac{1 - x}{t} \big)$. Số này là $\frac1\pi$ nhân với góc mà từ điểm $(x, t)$ ta nhìn thấy khoảng đó. @fig:hmx-cone cho thấy các cung mà trên đó góc này không đổi. Tại điểm biên $x = \frac12$, mọi đường đi trong hình nón dẫn tới giá trị $1$. Tại đầu mút $x = 0$ các cung chụm lại với nhau, và giới hạn dọc theo một đường đi phụ thuộc vào hướng của nó.

::: figure fig:hmx-cone {fig=n13-hmx-cone width=0.95}
Trái: nửa mặt phẳng, với một hình nón $|y - \frac12| < t$ trên điểm $\frac12$ và các cung mà trên đó mở rộng Poisson $u$ của $1_{[0,1]}$ có các giá trị $\frac14$, $\frac12$ và $\frac34$. Phải: giá trị lớn nhất và giá trị nhỏ nhất của $u(y, t)$ trong hình nón ở độ cao $t$. Tại $t = \frac14$ chúng là $0.705$ và $0.648$, và cả hai tiến tới $1$ khi $t \to 0$.
:::

::: check chk:hmx-kernels
1. Tìm $c_2$, và viết $P_t(x)$ với $n = 2$.
2. Cho $k(x) = \frac{1}{1 + x^2}$ trên đường thẳng. Chặn $\sup_t |f * k_t|$ bởi $Mf$.
3. Cho $f = 1_{(0, \infty)}$ trên đường thẳng. Tìm giới hạn của $u(st, t)$ khi $t \to 0$ với $s \in \mathbb{R}$ cố định. Điều này nói gì về @thm:hmx-fatou?
:::
