---
title: "Các tích phân cho hàm Bessel"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/03-bsfn-integrals.md
source_hash: "b3a80ac1"
translator: agent
reviewed_by: ""
---

Một chuỗi lũy thừa cho thấy một hàm ở gần một điểm. Một tích phân trên một đường cho thấy hàm ấy với mọi $z$ cùng một lúc, vì ta có thể dời đường lấy tích phân. Mục này có ba tích phân cho $J_\nu$ và một ứng dụng của chúng: biến đổi Fourier của một hàm chỉ phụ thuộc khoảng cách đến gốc tọa độ.

## Tích phân Poisson

::: theorem thm:bsfn-poisson-integral (Tích phân Poisson) {lean="none: Mathlib không có tích phân nào cho hàm Bessel loại một"}
Cho $\operatorname{Re} \nu > -\frac12$, và cho $z$ thuộc mặt phẳng có vết cắt. Khi đó
$$ J_\nu(z) = \frac{(z/2)^\nu}{\sqrt\pi \, \Gamma(\nu + \frac12)} \int_0^\pi \cos(z \cos \theta) \, \sin^{2\nu} \theta \, d\theta , $$ {#eq:bsfn-poisson}
trong đó $\sin^{2\nu} \theta = e^{2\nu \ln \sin \theta}$ với $0 < \theta < \pi$.
:::

::: proof
Tích phân hội tụ tuyệt đối, vì $|\sin^{2\nu} \theta| = \sin^{2 \operatorname{Re} \nu} \theta$ và $2 \operatorname{Re} \nu > -1$. Ta khai triển côsin:
$$ \cos(z \cos \theta) = \sum_{m=0}^{\infty} \frac{(-1)^m z^{2m}}{(2m)!} \cos^{2m} \theta . $$
Mọi tổng riêng, nhân với $\sin^{2\nu} \theta$, có môđun không vượt quá $e^{|z|} \sin^{2 \operatorname{Re} \nu} \theta$. Hàm này khả tích, nên ta có thể lấy tích phân từng số hạng (@thm:mct-dominated). Hàm dưới dấu tích phân đối xứng qua $\theta = \frac\pi2$. Với $t = \cos^2 \theta$ trên $(0, \frac\pi2)$ và [[beta-function|tích phân Beta]] (@prop:gz-beta-gamma),
$$ \int_0^\pi \cos^{2m} \theta \, \sin^{2\nu} \theta \, d\theta = \int_0^1 t^{m - 1/2} (1 - t)^{\nu - 1/2} \, dt = \frac{\Gamma(m + \frac12) \, \Gamma(\nu + \frac12)}{\Gamma(\nu + m + 1)} . $$ {#eq:bsfn-beta}
Ở đây $\Gamma(m + \frac12) = \frac{(2m)!}{4^m m!} \sqrt\pi$. Vậy tích phân của @eq:bsfn-poisson là
$$ \sqrt\pi \; \Gamma(\nu + \tfrac12) \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{2m} , $$
và thừa số đứng trước tích phân biến biểu thức này thành chuỗi của $J_\nu(z)$.
:::

Với $t = \cos \theta$, và vì phần lẻ của $e^{izt}$ có tích phân bằng 0, định lý cho
$$ J_\nu(z) = \frac{(z/2)^\nu}{\sqrt\pi \, \Gamma(\nu + \frac12)} \int_{-1}^1 e^{izt} (1 - t^2)^{\nu - 1/2} \, dt . $$ {#eq:bsfn-poisson-line}
Vậy $z^{-\nu} J_\nu(z)$ là biến đổi Fourier của một hàm đơn giản trên $[-1, 1]$. Với $\nu > -\frac12$ thực, ta có $|e^{izt}| \le e^{|\operatorname{Im} z|}$, và tại $z = 0$ tích phân bằng $\sqrt\pi \, \Gamma(\nu + \frac12)/\Gamma(\nu + 1)$. Từ đó ta có một cận thường dùng:
$$ |J_\nu(z)| \le \frac{|z/2|^\nu}{\Gamma(\nu + 1)} \, e^{|\operatorname{Im} z|} \qquad (\nu > -\tfrac12) . $$ {#eq:bsfn-bound}

## Hàm sinh và tích phân Bessel

N4 có hàm sinh với $x > 0$ (@eq:frob-generating). Công thức đúng với mọi $z$ phức và mọi $t \ne 0$ phức:
$$ e^{z(t - 1/t)/2} = \sum_{n=-\infty}^{\infty} J_n(z) \, t^n . $$ {#eq:bsfn-generating}
Để chứng minh, ta nhân chuỗi của $e^{zt/2}$ với chuỗi của $e^{-z/(2t)}$. Cả hai hội tụ tuyệt đối, nên chuỗi kép cũng vậy. Các số hạng có $t^{n+m}$ của chuỗi thứ nhất và $t^{-m}$ của chuỗi thứ hai cho hệ số
$$ \sum_{m \ge \max(0, -n)} \frac{(-1)^m}{m! \, (n + m)!} \Big( \frac z2 \Big)^{n + 2m} = J_n(z) $$
của $t^n$, vì $1/\Gamma(n + m + 1) = 0$ khi $n + m < 0$.

Với $t = e^{i\theta}$ ta có $\frac12(t - \frac1t) = i \sin \theta$, và @eq:bsfn-generating là một chuỗi Fourier:
$$ e^{iz \sin \theta} = \sum_{n=-\infty}^{\infty} J_n(z) \, e^{in\theta} , \qquad J_n(z) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(z \sin \theta - n\theta)} \, d\theta . $$ {#eq:bsfn-fourier}
Chuỗi hội tụ tuyệt đối và đều theo $\theta$, theo @eq:bsfn-bound và $J_{-n} = (-1)^n J_n$. Vậy ta có thể nhân với $e^{-in\theta}$ và lấy tích phân từng số hạng, và điều đó cho công thức thứ hai. Đây là *tích phân Bessel*. Với $x$ thực, công thức này cho thấy $|J_n(x)| \le 1$.

## Tích phân Schläfli

Có một công thức giống như tích phân Bessel cho cấp phức không? Nếu $\nu$ không phải là số nguyên thì hàm $e^{-i\nu\theta}$ không có chu kỳ $2\pi$. Đường tròn $t = e^{i\theta}$ không còn khép kín nữa, và ta phải thêm một đường dẫn từ hai đầu của nó ra vô cực.

::: theorem thm:bsfn-schlafli-integral (Tích phân Schläfli) {lean="none: Mathlib không có tích phân nào cho hàm Bessel loại một"}
Cho $\operatorname{Re} z > 0$ và $\nu \in \mathbb{C}$. Khi đó
$$ J_\nu(z) = \frac1\pi \int_0^\pi \cos(\nu\theta - z \sin \theta) \, d\theta - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-z \sinh t - \nu t} \, dt . $$ {#eq:bsfn-schlafli}
:::

Kế hoạch: ta đưa tích phân Hankel cho $1/\Gamma$ vào chuỗi của $J_\nu$ và lấy tổng dưới dấu tích phân. Với $z > 0$, một phép đổi tỉ lệ biến đường tròn của [[hankel-contour|chu tuyến Hankel]] thành đường tròn đơn vị, và ba phần của chu tuyến cho các số hạng của @eq:bsfn-schlafli.

::: proof
*Bước 1: một tích phân chu tuyến.* Gọi $H = H_{r,0}$ là chu tuyến Hankel của @sec:gmfn-hankel với bán kính $r > 0$, chạy dọc theo cả hai bờ của vết cắt. Với mọi $z$ trong mặt phẳng có vết cắt
$$ J_\nu(z) = \Big( \frac z2 \Big)^\nu \frac{1}{2\pi i} \int_H e^{t - z^2/(4t)} \, t^{-\nu-1} \, dt . $$ {#eq:bsfn-schlafli-contour}
Để chứng minh, ta đưa $\frac{1}{\Gamma(\nu + m + 1)} = \frac{1}{2\pi i} \int_H e^t t^{-\nu-m-1} dt$ (@thm:gmfn-hankel) vào @eq:bsfn-series. Trên $H$ ta có $|t| \ge r$, nên
$$ \sum_{m=0}^{\infty} \Big| \frac{1}{m!} \Big( - \frac{z^2}{4t} \Big)^m \Big| \le e^{|z|^2/(4r)} . $$
Vì $|e^t t^{-\nu-1}|$ khả tích trên $H$, ta có thể đổi chỗ tổng và tích phân (@thm:mct-dominated). Tổng là $e^{-z^2/(4t)}$.

*Bước 2: $z$ dương.* Cho $z = x > 0$. Ta lấy $r = \frac x2$ và đặt $t = \frac x2 s$. Khi đó $t - \frac{x^2}{4t} = \frac x2 \big( s - \frac1s \big)$, các lũy thừa của $\frac x2$ triệt tiêu nhau, và
$$ J_\nu(x) = \frac{1}{2\pi i} \int_{H_{1,0}} e^{x(s - 1/s)/2} \, s^{-\nu-1} \, ds . $$
Chu tuyến có ba phần, và @fig:bsfn-paths cho thấy chúng ở bên trái. Trên đường tròn đơn vị, $s = e^{i\theta}$ với $-\pi < \theta < \pi$ và $ds = i s \, d\theta$. Phần này cho
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ix \sin \theta - i\nu\theta} \, d\theta = \frac1\pi \int_0^\pi \cos(\nu\theta - x \sin \theta) \, d\theta . $$
Ở phía trên vết cắt, $s = e^{t + i\pi}$ với $t$ đi từ 0 đến $\infty$. Tại đó $s - \frac1s = -2 \sinh t$ và $s^{-\nu-1} ds = e^{-\nu t - i\nu\pi} dt$. Ở phía dưới vết cắt, $s = e^{t - i\pi}$ với $t$ đi từ $\infty$ đến 0. Hai phần này cho
$$ \frac{e^{-i\nu\pi} - e^{i\nu\pi}}{2\pi i} \int_0^\infty e^{-x \sinh t - \nu t} \, dt = - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \sinh t - \nu t} \, dt . $$

*Bước 3: $z$ phức.* Tích phân thứ nhất của @eq:bsfn-schlafli là hàm nguyên theo $z$ (@prop:cif-integral-holomorphic). Tích phân thứ hai chỉnh hình với $\operatorname{Re} z > 0$, theo @lem:gmfn-parameter: với $\operatorname{Re} z \ge \varepsilon$, hàm dưới dấu tích phân có môđun không vượt quá $e^{-\varepsilon \sinh t + |\nu| t}$. Hai vế của @eq:bsfn-schlafli chỉnh hình với $\operatorname{Re} z > 0$ và bằng nhau với $z > 0$. Theo @thm:cif-identity, chúng bằng nhau.
:::

::: figure fig:bsfn-paths {fig=n23-bsfn-paths width=0.95}
Các đường của Schläfli. Trái: mặt phẳng $s$. Đường này đến từ vô cực ở phía dưới vết cắt $(-\infty, 0]$, đi quanh đường tròn đơn vị và trở về ở phía trên vết cắt. Hai bờ của vết cắt được vẽ tách rời nhau. Phải: cùng đường ấy trong mặt phẳng $\tau = \operatorname{Log} s$. Đường này đến từ $\infty - i\pi$, đi từ $-i\pi$ đến $i\pi$, và trở về $\infty + i\pi$.
:::

Với $s = e^\tau$, tích phân của bước 2 có dạng
$$ J_\nu(z) = \frac{1}{2\pi i} \int_{\infty - i\pi}^{\infty + i\pi} e^{z \sinh \tau - \nu\tau} \, d\tau \qquad (\operatorname{Re} z > 0) , $$ {#eq:bsfn-schlafli-tau}
trên đường ở bên phải của @fig:bsfn-paths. Với $\nu = n$ nguyên, thừa số $\sin \nu\pi$ bằng 0, và @eq:bsfn-schlafli là tích phân Bessel. Trong @sec:sdpt-examples, ta đã dùng trường hợp cấp nguyên và dời đường lấy tích phân đến các điểm yên ngựa.

## Biến đổi Fourier của một hàm xuyên tâm

Cho $f \in L^1(\mathbb{R}^d)$ và $\hat f(\xi) = \int_{\mathbb{R}^d} f(x) \, e^{-2\pi i x \cdot \xi} \, dx$, như trong N8. Nếu $f(x) = F(|x|)$ chỉ phụ thuộc $|x|$ thì $\hat f$ chỉ phụ thuộc $|\xi|$, vì tích phân không thay đổi qua một phép quay. Định lý dưới đây cho $\hat f$ dưới dạng một tích phân trên nửa đường thẳng. Hàm Bessel chứa tích phân trên mặt cầu.

Ta cần [[surface-measure|độ đo mặt]] $\sigma$ của mặt cầu đơn vị $S^{d-1}$ (@def:cvar-surface-measure). Đặt $\sigma_d = \sigma(S^{d-1}) = 2\pi^{d/2}/\Gamma(\frac d2)$ (@prop:cvar-sphere-area). Với $d = 1$, số này là 2, số điểm của $S^0 = \{-1, 1\}$.

*Các lát cắt của một mặt cầu.* Với một hàm Borel bị chặn $g$ trên $[-1, 1]$ và $d \ge 2$,
$$ \int_{S^{d-1}} g(u_1) \, d\sigma(u) = \sigma_{d-1} \int_0^\pi g(\cos \theta) \, \sin^{d-2} \theta \, d\theta . $$ {#eq:bsfn-slices}
Ta chứng minh điều này bằng một tích phân được tính theo hai cách: $I = \int_{\mathbb{R}^d} g(x_1/|x|) \, e^{-|x|^2} \, dx$. Đặt $c = \int_0^\infty r^{d-1} e^{-r^2} dr > 0$. Trong tọa độ cực (@thm:cvar-polar), $I = c \int_{S^{d-1}} g(u_1) \, d\sigma(u)$. Mặt khác, viết $x = (x_1, y)$ với $y \in \mathbb{R}^{d-1}$. Định lý Fubini (@thm:fub-fubini) và tọa độ cực đối với $y$, với $\rho = |y|$, cho
$$ I = \sigma_{d-1} \int_{-\infty}^\infty \int_0^\infty g \bigg( \frac{x_1}{\sqrt{x_1^2 + \rho^2}} \bigg) \, e^{-x_1^2 - \rho^2} \, \rho^{d-2} \, d\rho \, dx_1 . $$
Trong nửa mặt phẳng $\rho > 0$, ta đặt $x_1 = r \cos \theta$ và $\rho = r \sin \theta$ với $0 < \theta < \pi$. Khi đó $I = \sigma_{d-1} \, c \int_0^\pi g(\cos \theta) \sin^{d-2} \theta \, d\theta$. Ta chia cho $c$.

::: theorem thm:bsfn-radial-fourier (Biến đổi Fourier của một hàm xuyên tâm) {lean="none: Mathlib có biến đổi Fourier của một hàm Gauss xuyên tâm nhưng trong đó không có hàm Bessel"}
Cho $d \ge 2$, và cho $f \in L^1(\mathbb{R}^d)$ có dạng $f(x) = F(|x|)$ với một hàm Borel $F$. Khi đó với $\xi \ne 0$
$$ \hat f(\xi) = 2\pi \, |\xi|^{1 - d/2} \int_0^\infty F(r) \, J_{d/2-1}(2\pi r |\xi|) \, r^{d/2} \, dr , $$ {#eq:bsfn-radial-fourier}
và tích phân hội tụ tuyệt đối.
:::

::: proof
Hàm $x \mapsto f(x) e^{-2\pi i x \cdot \xi}$ khả tích. Theo @thm:cvar-polar
$$ \hat f(\xi) = \int_0^\infty F(r) \, r^{d-1} \bigg( \int_{S^{d-1}} e^{-2\pi i r \, u \cdot \xi} \, d\sigma(u) \bigg) dr , \qquad \int_0^\infty |F(r)| \, r^{d-1} \, dr < \infty . $$
Cố định $r > 0$ và đặt $s = 2\pi r |\xi|$. Độ đo $\sigma$ bất biến qua các phép quay, nên ta có thể lấy $\xi = |\xi| (1, 0, \dots, 0)$ trong tích phân bên trong. Theo @eq:bsfn-slices, tích phân này là
$$ \sigma_{d-1} \int_0^\pi e^{-is \cos \theta} \sin^{d-2} \theta \, d\theta = \sigma_{d-1} \int_0^\pi \cos(s \cos \theta) \, \sin^{d-2} \theta \, d\theta , $$
vì $\sin(s \cos \theta) \sin^{d-2} \theta$ là lẻ đối với $\theta = \frac\pi2$. Đây là tích phân Poisson với $\nu = \frac d2 - 1 \ge 0$, khi đó $\nu + \frac12 = \frac{d-1}{2}$. Vậy theo @thm:bsfn-poisson-integral, tích phân bên trong là
$$ \frac{2\pi^{(d-1)/2}}{\Gamma(\frac{d-1}{2})} \cdot \sqrt\pi \; \Gamma \Big( \frac{d-1}{2} \Big) \Big( \frac s2 \Big)^{-\nu} J_\nu(s) = 2\pi^{d/2} \, (\pi r |\xi|)^{1 - d/2} J_{d/2-1}(2\pi r |\xi|) . $$ {#eq:bsfn-sphere}
Hằng số là $2\pi^{d/2} \pi^{1 - d/2} = 2\pi$. Ta nhân với $F(r) \, r^{d-1}$ và được @eq:bsfn-radial-fourier. Tích phân bên trong có môđun không vượt quá $\sigma_d$, nên tích phân theo $r$ hội tụ tuyệt đối.
:::

::: example ex:bsfn-disc (Biến đổi Fourier của một đĩa)
Cho $d = 2$ và cho $f$ bằng 1 với $|x| \le R$ và bằng 0 ở chỗ khác. Định lý và $(s J_1(s))' = s J_0(s)$ cho
$$ \hat f(\xi) = 2\pi \int_0^R J_0(2\pi r |\xi|) \, r \, dr = \frac{R}{|\xi|} \, J_1(2\pi R |\xi|) . $$
Khi $\xi \to 0$, giới hạn là $\pi R^2$, tức là diện tích. Đây là biên độ @eq:bsfn-star của ánh sáng trong ảnh của một ngôi sao. Hình của một ngôi sao qua kính thiên văn là bình phương của một biến đổi Fourier.
:::

Với $d = 3$, hàm Bessel là $J_{1/2}$, và công thức trở thành sơ cấp: $\hat f(\xi) = \frac{2}{|\xi|} \int_0^\infty F(r) \sin(2\pi r |\xi|) \, r \, dr$. Với $F(r) = e^{-r}$, công thức này cho $\frac{8\pi}{(1 + 4\pi^2 |\xi|^2)^2}$. Chương 11 nghiên cứu biến đổi có nhân $J_\nu$ trên nửa đường thẳng, mang tên Hankel.

::: check chk:bsfn-integrals
1. Với $\nu = \frac12$, @eq:bsfn-poisson nói điều gì? Tính tích phân.
2. Lấy $t = 1$, rồi $t = i$ trong @eq:bsfn-generating. Bạn được hai công thức nào với $z = x$?
3. Cho $f$ bằng 1 trên đĩa đơn vị của $\mathbb{R}^2$ và bằng 0 ở chỗ khác. Với những $\xi$ nào thì $\hat f(\xi) = 0$?
:::
