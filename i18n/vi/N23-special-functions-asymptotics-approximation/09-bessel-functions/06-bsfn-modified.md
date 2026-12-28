---
title: "Các hàm Bessel biến dạng"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/06-bsfn-modified.md
source_hash: "f71f827a"
translator: agent
reviewed_by: ""
---

Trong một bài toán về sóng, phương trình theo bán kính là $u'' + \frac1r u' + \big( 1 - \frac{\nu^2}{r^2} \big) u = 0$. Đối với nhiệt thoát ra từ một thanh, hoặc đối với một điện trường trong nước mặn, dấu của số 1 là dấu ngược lại. Các nghiệm không còn dao động nữa: chúng tăng hoặc giảm dần. Chúng là các hàm Bessel của một đối số ảo, nhưng dùng các hàm thực cho chúng thì tiện hơn.

## Định nghĩa

::: definition def:bsfn-modified (Hàm Bessel biến dạng) {lean="none: Mathlib không có hàm Bessel biến dạng"}
Cho $\nu \in \mathbb{C}$ và cho $z$ thuộc mặt phẳng có vết cắt. **Hàm Bessel biến dạng** loại một là
$$ I_\nu(z) = \sum_{m=0}^{\infty} \frac{1}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{\nu + 2m} . $$ {#eq:bsfn-i-series}
Hàm loại hai là
$$ K_\nu(z) = \frac\pi2 \, \frac{I_{-\nu}(z) - I_\nu(z)}{\sin \nu\pi} $$ {#eq:bsfn-k-definition}
nếu $\nu$ không phải là số nguyên, và $K_n(z) = \lim_{\nu \to n} K_\nu(z)$ với $n$ nguyên.
:::

Vậy $I_\nu(z) = \big( \frac z2 \big)^\nu G_\nu(-z^2)$, và mọi điều ta đã làm trong @sec:bsfn-second-solution cũng dùng được với $-z^2$ thay cho $z^2$. Tử số của @eq:bsfn-k-definition là hàm nguyên theo $\nu$, và bằng 0 tại các số nguyên vì $I_{-n} = I_n$. Vậy các giới hạn tồn tại, $K_\nu(z)$ là hàm nguyên theo $\nu$, và $K_{-\nu} = K_\nu$. Cả hai hàm là nghiệm của *phương trình Bessel biến dạng*
$$ z^2 w'' + z w' - (z^2 + \nu^2) w = 0 . $$ {#eq:bsfn-modified-equation}
Định thức Wronski của $I_\nu$ và $I_{-\nu}$ được tính từ các số hạng đầu tiên, như trong @prop:bsfn-wronskian, và lại là $-\frac{2 \sin \nu\pi}{\pi z}$. Do đó
$$ W(I_\nu, K_\nu)(z) = - \frac1z , $$ {#eq:bsfn-modified-wronskian}
và hai hàm này cho mọi nghiệm. Các hệ thức truy hồi là
$$ I_{\nu-1} - I_{\nu+1} = \frac{2\nu}{z} I_\nu , \qquad I_{\nu-1} + I_{\nu+1} = 2 I_\nu' , $$
$$ K_{\nu-1} - K_{\nu+1} = - \frac{2\nu}{z} K_\nu , \qquad K_{\nu-1} + K_{\nu+1} = - 2 K_\nu' . $$ {#eq:bsfn-modified-recurrence}
Dòng thứ nhất suy ra từ chuỗi. Dòng thứ hai suy ra từ @eq:bsfn-k-definition, vì $\sin (\nu \pm 1)\pi = -\sin \nu\pi$. @fig:bsfn-modified cho thấy các hàm này với cấp 0 và 1.

::: figure fig:bsfn-modified {fig=n23-bsfn-modified width=0.8}
Các hàm $I_0$, $I_1$ (nét liền) và $K_0$, $K_1$ (nét đứt) trên $0 < x < 4$, bị cắt ở độ cao 4. Hai hàm đầu tăng như $e^x/\sqrt{2\pi x}$. Hai hàm kia giảm từ $\infty$ đến 0 như $\sqrt{\pi/(2x)} \, e^{-x}$.
:::

Để dùng các kết quả của @sec:bsfn-hankel, ta cần hệ thức với $J_\nu$ và $H_\nu^{(1)}$. Tích $iz$ có acgumen $\operatorname{Arg} z + \frac\pi2$ nếu số này nhỏ hơn $\pi$. Vậy với $-\pi < \operatorname{Arg} z < \frac\pi2$, ta có $(iz/2)^{\pm\nu} = e^{\pm i\nu\pi/2} (z/2)^{\pm\nu}$, và theo @eq:bsfn-hankel-quotient
$$ I_\nu(z) = e^{-i\nu\pi/2} J_\nu(iz) , \qquad K_\nu(z) = \frac{\pi i}{2} \, e^{i\nu\pi/2} H_\nu^{(1)}(iz) \qquad \big( {-\pi} < \operatorname{Arg} z < \tfrac\pi2 \big) . $$ {#eq:bsfn-modified-turn}
Với các $z$ khác, dùng $\overline{K_\nu(z)} = K_{\bar\nu}(\bar z)$ và đẳng thức tương tự đối với $I_\nu$.

## Tích phân Macdonald

::: theorem thm:bsfn-macdonald-integral (Tích phân Macdonald) {lean="none: Mathlib không có hàm Bessel biến dạng"}
Cho $\operatorname{Re} z > 0$ và $\nu \in \mathbb{C}$. Khi đó
$$ K_\nu(z) = \int_0^\infty e^{-z \cosh t} \cosh \nu t \, dt . $$ {#eq:bsfn-macdonald}
:::

::: proof
Giả sử $\nu$ không phải là số nguyên và $z = x > 0$. Trong bước 1 của chứng minh của @thm:bsfn-schlafli-integral, ta có thể viết $-x^2$ thay cho $z^2$. Với $t = \frac x2 s$, ta được
$$ I_\nu(x) = \frac{1}{2\pi i} \int_H e^{\frac x2 (s + \frac1s)} \, s^{-\nu-1} \, ds . $$
Trên đường tròn đơn vị, $s + \frac1s = 2 \cos \theta$, còn trên hai bờ của vết cắt, $s = e^{t \pm i\pi}$ và $s + \frac1s = -2 \cosh t$. Vậy, như trong bước 2 ở đó,
$$ I_\nu(x) = \frac1\pi \int_0^\pi e^{x \cos \theta} \cos \nu\theta \, d\theta - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \cosh t - \nu t} \, dt . $$ {#eq:bsfn-i-integral}
Trong $I_{-\nu} - I_\nu$, tích phân thứ nhất triệt tiêu, và hai tích phân kia có tổng là
$$ I_{-\nu}(x) - I_\nu(x) = \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \cosh t} \big( e^{\nu t} + e^{-\nu t} \big) \, dt . $$
Đây là @eq:bsfn-macdonald với $z = x$. Cả hai vế là hàm nguyên theo $\nu$, vế phải là do @lem:gmfn-parameter, nên công thức cũng đúng với các số nguyên. Cả hai vế chỉnh hình với $\operatorname{Re} z > 0$, vì hàm dưới dấu tích phân có môđun không vượt quá $e^{-\varepsilon \cosh t + |\nu| t}$ khi $\operatorname{Re} z \ge \varepsilon$. Vậy chúng trùng nhau ở đó (@thm:cif-identity).
:::

Tích phân này cho thấy ngay điều mà chuỗi che giấu: với $\nu$ thực và $x > 0$, hàm $K_\nu(x)$ dương và giảm, và tăng theo $|\nu|$. Phép thế $s = \frac x2 e^t$ trong $K_\nu(x) = \frac12 \int_{-\infty}^\infty e^{-x \cosh t - \nu t} \, dt$ cho một dạng thứ hai thường gặp trong xác suất và lý thuyết số:
$$ K_\nu(x) = \frac12 \Big( \frac x2 \Big)^\nu \int_0^\infty e^{-s - x^2/(4s)} \, s^{-\nu-1} \, ds . $$ {#eq:bsfn-k-second}

## Đối số lớn

::: corollary cor:bsfn-modified-expansion (Các khai triển của $K_\nu$ và $I_\nu$) {lean="none: Mathlib không có hàm Bessel biến dạng"}
Cho $\nu \in \mathbb{C}$, $\ell \ge 1$ và $0 < \delta < \pi$, và gọi $a_k(\nu)$ là các số của @eq:bsfn-ak.

1. Với $|z| \ge 1$ và $|\operatorname{Arg} z| \le \pi - \delta$
$$ K_\nu(z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} \bigg( \sum_{k=0}^{\ell-1} \frac{a_k(\nu)}{z^k} + O \big( |z|^{-\ell} \big) \bigg) . $$ {#eq:bsfn-k-expansion}
2. Với $x \ge 1$
$$ I_\nu(x) = \frac{e^x}{\sqrt{2\pi x}} \bigg( \sum_{k=0}^{\ell-1} \frac{(-1)^k a_k(\nu)}{x^k} + O \big( x^{-\ell} \big) \bigg) . $$ {#eq:bsfn-i-expansion}

Các hằng số chỉ phụ thuộc $\nu$, $\ell$ và, trong phần 1, $\delta$.
:::

::: proof
*Phần 1.* Cho $-\pi + \delta \le \operatorname{Arg} z \le 0$. Khi đó $-\frac\pi2 < \operatorname{Arg}(iz) \le \frac\pi2$. Ta đưa $iz$ vào @eq:bsfn-hankel-expansion và dùng @eq:bsfn-modified-turn. Các thừa số là
$$ \frac{\pi i}{2} \, e^{i\nu\pi/2} \sqrt{\frac{2}{\pi z}} \, e^{-i\pi/4} \; e^{-z - i\nu\pi/2 - i\pi/4} = \sqrt{\frac{\pi}{2z}} \, e^{-z} , \qquad \frac{i^k a_k(\nu)}{(iz)^k} = \frac{a_k(\nu)}{z^k} . $$
Với $\operatorname{Arg} z > 0$, ta lấy liên hợp phức.

*Phần 2.* Theo @eq:bsfn-modified-turn và $J_\nu = \frac12 ( H_\nu^{(1)} + H_\nu^{(2)} )$
$$ I_\nu(x) = \tfrac12 e^{-i\nu\pi/2} H_\nu^{(2)}(ix) - \frac i\pi \, e^{-i\nu\pi} K_\nu(x) . $$ {#eq:bsfn-i-two-parts}
Đối với phần thứ nhất, ta dùng khai triển của $H_\nu^{(2)}$ tại $\operatorname{Arg}(ix) = \frac\pi2$, nằm bên trong hình quạt của khai triển ấy. Cùng phép tính như trên cho $e^x/\sqrt{2\pi x}$ và các số hạng $\frac{(-i)^k a_k(\nu)}{(ix)^k} = \frac{(-1)^k a_k(\nu)}{x^k}$. Phần thứ hai là $O(e^{-x})$ theo phần 1. So với $e^x/\sqrt{2\pi x}$, phần này là $O(\sqrt{x} \, e^{-2x})$, nhỏ hơn mọi lũy thừa của $\frac1x$.
:::

Phần thứ hai của @eq:bsfn-i-two-parts không thấy được khi $x > 0$. Nhưng nếu $x$ quay đến $z$ với $\operatorname{Arg} z \to \pm \frac\pi2$ thì cả hai phần có cùng độ lớn, và ở đó $I_\nu$ dao động như $J_\nu$. Vậy @eq:bsfn-i-expansion đúng với $|\operatorname{Arg} z| \le \frac\pi2 - \delta$, và không đúng trong một hình quạt lớn hơn. Đây là hiện tượng Stokes của @sec:asxp-stokes.

::: remark rem:bsfn-k-bound (Một cận cho $K_\nu$)
Với $\operatorname{Re} \nu > -\frac12$ và $x > 0$, công thức @eq:bsfn-hankel-integral tại $ix$ là
$$ K_\nu(x) = \sqrt{\frac{\pi}{2x}} \, \frac{e^{-x}}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{u}{2x} \Big)^{\nu - 1/2} du . $$
Bây giờ chứng minh của @prop:bsfn-hankel-bound dùng được nguyên văn. Với $\nu$ thực và $\ell \ge \max(1, |\nu| - \frac12)$, sai số trong dấu ngoặc của @eq:bsfn-k-expansion tại $x$ không vượt quá $|a_\ell(\nu)| x^{-\ell}$. Ví dụ, $K_0(2) = 0.113894$. Số hạng đầu tiên là $0.119938$, và hai số hạng cho $0.112442$. Khi đó sai số của dấu ngoặc là $0.0121$, và cận là $\frac{9}{512} = 0.0176$.
:::

## Hàm Airy

Phương trình $y'' = xy$ có một hệ số tăng, và phép thế $\zeta = \frac23 x^{3/2}$ biến phương trình này thành một phương trình Bessel biến dạng cấp $\frac13$.

::: proposition prop:bsfn-airy (Hàm Airy và $K_{1/3}$) {lean="none: Mathlib không có hàm Airy và cũng không có hàm Bessel biến dạng"}
Với $x > 0$ và $\zeta = \frac23 x^{3/2}$
$$ \mathrm{Ai}(x) = \frac1\pi \sqrt{\frac x3} \; K_{1/3}(\zeta) . $$ {#eq:bsfn-airy}
:::

::: proof
Ta dùng định nghĩa của N4, $\mathrm{Ai} = c_1 y_1 - c_2 y_2$ (@eq:frob-ai-bi). Ở đây $c_1 = \frac{3^{-2/3}}{\Gamma(2/3)}$ và $c_2 = \frac{3^{-1/3}}{\Gamma(1/3)}$, còn $y_1 = 1 + \frac{x^3}{6} + \cdots$ và $y_2 = x + \frac{x^4}{12} + \cdots$ là hai chuỗi của @eq:frob-airy-series. Trong mỗi chuỗi, hệ số của $x^{k+3}$ bằng hệ số của $x^k$ chia cho $(k + 2)(k + 3)$. Với $k = 3m$, số chia là $9 (m + 1)(m + \frac23)$, và với $k = 3m + 1$, số chia là $9 (m + 1)(m + \frac43)$. Bây giờ $\frac\zeta2 = \frac13 x^{3/2}$, nên $\big( \frac\zeta2 \big)^2 = \frac{x^3}{9}$, và
$$ \begin{aligned} \sqrt{x} \; I_{-1/3}(\zeta) &= \frac{3^{1/3}}{\Gamma(\frac23)} \sum_{m=0}^{\infty} \frac{x^{3m}}{9^m \, m! \, (\frac23)_m} = 3 c_1 y_1(x) , \\ \sqrt{x} \; I_{1/3}(\zeta) &= \frac{3^{-1/3}}{\Gamma(\frac43)} \sum_{m=0}^{\infty} \frac{x^{3m+1}}{9^m \, m! \, (\frac43)_m} = 3 c_2 y_2(x) . \end{aligned} $$
Trong bước cuối, $\Gamma(\frac43) = \frac13 \Gamma(\frac13)$. Vì $\sin \frac\pi3 = \frac{\sqrt3}{2}$, ta có $K_{1/3} = \frac{\pi}{\sqrt3} (I_{-1/3} - I_{1/3})$. Vậy vế phải của @eq:bsfn-airy là $\frac{\sqrt x}{3} (I_{-1/3} - I_{1/3})(\zeta) = c_1 y_1 - c_2 y_2$.
:::

Cùng với @eq:bsfn-k-expansion và $a_1(\frac13) = -\frac{5}{72}$, mệnh đề này cho $\mathrm{Ai}(x) = \frac{e^{-\zeta}}{2 \sqrt\pi \, x^{1/4}} \big( 1 - \frac{5}{72 \zeta} + O(\zeta^{-2}) \big)$. Trong @sec:sdpt-examples, các điểm yên ngựa đã cho số hạng đầu tiên.

::: check chk:bsfn-modified
1. Viết $I_{1/2}(z)$ dưới dạng đóng.
2. Chỉ ra rằng với $\nu > -1$, mọi không điểm của $z^{-\nu} I_\nu(z)$ nằm trên trục ảo.
3. Một nghiệm của @eq:bsfn-modified-equation với $\nu$ thực bị chặn trên $[1, \infty)$. Đó là những nghiệm nào?
:::
