---
title: "Nhân tử Fourier và phương trình eliptic"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/05-fpde-multipliers.md
source_hash: "6ea1e187"
translator: agent
reviewed_by: ""
---

Mọi nghiệm cho đến nay đều nhân biến đổi với một hàm của $\xi$.

::: definition def:fpde-multiplier (Nhân tử Fourier)
Cho $m$ là một hàm trên $\mathbb{R}^n$. Toán tử $T_m$ đưa $u$ đến biến đổi ngược của $m \hat u$. Nó được định nghĩa trong hai trường hợp.

1. Nếu $m$ là hàm tăng ôn hòa, thì $T_m$ tác động trên mọi $u \in \mathcal{S}'(\mathbb{R}^n)$, và nó ánh xạ $\mathcal{S}(\mathbb{R}^n)$ vào chính nó.
2. Nếu $m$ bị chặn và đo được, thì $T_m$ tác động trên $L^2(\mathbb{R}^n)$, với phép biến đổi $\mathcal{F}$.

Hàm $m$ là một **nhân tử Fourier**, và $T_m$ là toán tử với nhân tử $m$.
:::

::: lean def:fpde-multiplier
:::

Nếu cả hai trường hợp áp dụng được cho $m$, chúng trùng nhau trên $L^2(\mathbb{R}^n)$ theo @thm:tdis-l2-restriction. Trong cả hai trường hợp $T_m T_k = T_{mk}$, nên các toán tử này giao hoán. Trong trường hợp thứ hai định lý Plancherel cho $\lVert T_m f \rVert_2 \le \lVert m \rVert_\infty \lVert f \rVert_2$, và @exr:fpde-multiplier-norm chứng tỏ rằng $\lVert m \rVert_\infty$ là chuẩn của $T_m$.

Các thừa số cho nhiệt, sóng và phương trình Schrödinger thuộc trường hợp 1. Thừa số $e^{-2\pi y|\xi|}$ của nửa mặt phẳng và nhân tử $-i \operatorname{sgn}(\xi)$ của biến đổi Hilbert chỉ thuộc trường hợp 2. @fig:fpde-multiplier so sánh ba trong số chúng.

::: figure fig:fpde-multiplier {fig=n8-fpde-multiplier width=0.85}
Ba nhân tử trên đường thẳng tại thời điểm $0.1$: nhiệt, $e^{-4\pi^2 t \xi^2}$, nửa mặt phẳng tại $y = 0.1$, $e^{-2\pi y|\xi|}$, và sóng, $\cos(2\pi t|\xi|)$. Tại $\xi = 1$ các giá trị của chúng là $0.019$, $0.533$ và $0.809$.
:::

::: proposition prop:fpde-laplacian-multiplier (Toán tử vi phân như các nhân tử)
1. Toán tử Laplace là toán tử $T_m$ trên $\mathcal{S}'(\mathbb{R}^n)$ với $m(\xi) = -4\pi^2 |\xi|^2$.
2. Toán tử $\sum_\beta a_\beta \partial^\beta$ với hệ số hằng (một tổng hữu hạn) có nhân tử $\sum_\beta a_\beta (2\pi i \xi)^\beta$.
:::

::: proof
Phần 2 là quy tắc cho các đạo hàm (@prop:tdis-rules), và phần 1 là trường hợp $\sum_j (2\pi i \xi_j)^2 = -4\pi^2 |\xi|^2$.
:::

::: lean prop:fpde-laplacian-multiplier
:::

## Một phương trình eliptic

Để giải $u - \Delta u = f$ ta chia cho $1 + 4\pi^2 |\xi|^2$, và hàm này không có không điểm. Một toán tử như $1 - \Delta$, có nhân tử với giá trị tuyệt đối ít nhất là một hằng số nhân với $|\xi|^2$ khi $|\xi|$ lớn, được gọi là *eliptic*. Định lý tiếp theo cho $u$ nhiều hơn $f$ hai đạo hàm.

::: theorem thm:fpde-elliptic (Được thêm hai đạo hàm) {lean="none: Mathlib has Bessel potentials and Sobolev spaces for the operator 1 minus (2 pi) to the power -2 times the Laplacian, but not the solution of u minus the Laplacian of u equal to f with these bounds"}
Cho $f \in \mathcal{S}'(\mathbb{R}^n)$. Có đúng một $u \in \mathcal{S}'(\mathbb{R}^n)$ với $u - \Delta u = f$. Nó được cho bởi $\hat u = \frac{\hat f}{1 + 4\pi^2 |\xi|^2}$. Nếu $f \in H^s(\mathbb{R}^n)$ với một $s \in \mathbb{R}$ nào đó, thì $u \in H^{s + 2}(\mathbb{R}^n)$ và
$$ \lVert u \rVert_{H^{s + 2}} \le \lVert f \rVert_{H^s} \le 4\pi^2 \lVert u \rVert_{H^{s + 2}} . $$ {#eq:fpde-elliptic}
Nếu $f \in \mathcal{S}(\mathbb{R}^n)$, thì $u \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
Phương trình tương đương với $(1 + 4\pi^2 |\xi|^2) \hat u = \hat f$. Các hàm $1 + 4\pi^2 |\xi|^2$ và $m = \frac{1}{1 + 4\pi^2 |\xi|^2}$ đều là hàm tăng ôn hòa, và tích của chúng là $1$. Vậy phương trình tương đương với $\hat u = m \hat f$, và điều này cho sự tồn tại và tính duy nhất, và $u = T_m f \in \mathcal{S}(\mathbb{R}^n)$ với $f \in \mathcal{S}(\mathbb{R}^n)$. Nếu $\hat f$ là một hàm, thì $\hat u$ cũng vậy, và $1 + |\xi|^2 \le 1 + 4\pi^2 |\xi|^2 \le 4\pi^2 (1 + |\xi|^2)$ cho $(1 + |\xi|^2) |\hat u| \le |\hat f| \le 4\pi^2 (1 + |\xi|^2) |\hat u|$. Ta bình phương, nhân với $(1 + |\xi|^2)^s$ và lấy tích phân.
:::

Theo phép nhúng Sobolev (@thm:tdis-sobolev-embedding) $u$ thuộc lớp $C^k$ ngay khi $s + 2 > \frac n2 + k$.

::: example ex:fpde-elliptic-box (Một vế phải có các bước nhảy)
Cho $n = 1$ và $f = \mathbf{1}_{[-1, 1]}$. Nhân là $\frac12 e^{-|x|}$ (@ex:ftr-four), nên $u(x) = \frac12 \int_{-1}^1 e^{-|x - y|} \, dy$, tức là
$$ u(x) = 1 - e^{-1} \cosh x \quad (|x| \le 1) , \qquad u(x) = \sinh(1) \, e^{-|x|} \quad (|x| \ge 1) . $$
Tại $x = \pm 1$ cả $u$ và $u'$ liên tục, và $u'' = u - f$ có bước nhảy ở những nơi $f$ có bước nhảy. Biến đổi giảm như $|\xi|^{-1}$ với $f$ và như $|\xi|^{-3}$ với $u$ (@fig:fpde-elliptic).
:::

::: figure fig:fpde-elliptic {fig=n8-fpde-elliptic width=0.95}
Bên trái: $f = \mathbf{1}_{[-1, 1]}$ (nét mảnh) và nghiệm $u$ của $u - u'' = f$, với $u(0) = 0.632$ và $u(1) = 0.432$. Bên phải: $\hat f(\xi) = \frac{\sin 2\pi\xi}{\pi \xi}$ (nét mảnh) và $\hat u(\xi) = \frac{\hat f(\xi)}{1 + 4\pi^2 \xi^2}$.
:::

Cùng phép chia ấy giải các phương trình có một tích chập.

::: example ex:fpde-integral-equation (Một phương trình tích phân kiểu tích chập)
Cho $f \in L^2(\mathbb{R})$, và tìm $u \in L^2(\mathbb{R})$ với
$$ u(x) + \int_{-\infty}^{\infty} e^{-|x - y|} \, u(y) \, dy = f(x) . $$
Biến đổi của $e^{-a|x|}$ là $\frac{2a}{a^2 + 4\pi^2 \xi^2}$ với $a > 0$. Vậy $\big( 1 + \frac{2}{1 + 4\pi^2 \xi^2} \big) \hat u = \hat f$, và
$$ \hat u = \frac{1 + 4\pi^2 \xi^2}{3 + 4\pi^2 \xi^2} \, \hat f = \hat f - \frac{2}{3 + 4\pi^2 \xi^2} \, \hat f , \qquad u(x) = f(x) - \frac{1}{\sqrt 3} \int_{-\infty}^\infty e^{-\sqrt3 |x - y|} f(y) \, dy . $$
Đây là nghiệm duy nhất trong $L^2(\mathbb{R})$, vì thừa số trước $\hat u$ ít nhất là $1$.
:::

## Bản thân toán tử Laplace

Với $-\Delta u = f$ thừa số $4\pi^2 |\xi|^2$ bằng không tại $\xi = 0$. Tính duy nhất sai: các nghiệm của $\Delta u = 0$ trong $\mathcal{S}'(\mathbb{R}^n)$ là các đa thức điều hòa (@exr:tdis-liouville). Một nghiệm của $-\Delta \Phi = \delta$ trên $\mathbb{R}^3$ là $\Phi(x) = \frac{1}{4\pi|x|}$, theo @eq:tdis-newton. Nhân nhiệt tìm lại nó. Với $\xi \ne 0$ ta có $\int_0^\infty e^{-4\pi^2 t|\xi|^2} \, dt = \frac{1}{4\pi^2 |\xi|^2}$. Phép đổi biến $s = \frac{|x|^2}{4t}$ cho với $n = 3$
$$ \int_0^\infty K_t(x) \, dt = \frac{1}{4 \pi^{3/2} |x|} \int_0^\infty s^{-1/2} e^{-s} \, ds = \frac{1}{4\pi|x|} , $$ {#eq:fpde-heat-newton}
vì tích phân cuối là $\sqrt\pi$. Vậy $\Phi$ là nhiệt độ tại $x$ cộng lại qua mọi thời điểm, sau khi đặt một đơn vị nhiệt tại $0$. Với $n = 1$ và $n = 2$ tích phân theo $t$ lớn phân kỳ, vì $t^{-n/2}$ không khả tích ở đó.

::: check chk:fpde-multipliers
1. Toán tử nào có nhân tử $e^{2\pi i h \cdot \xi}$ với $h \in \mathbb{R}^n$?
2. Cho $u, f \in \mathcal{S}'(\mathbb{R}^n)$ và $\Delta u + u = f$. Vì sao phép chia thất bại? Cho một $u \ne 0$ bị chặn với $\Delta u + u = 0$.
3. $\delta$ có nằm trong một $H^s(\mathbb{R}^3)$ nào đó không? @thm:fpde-elliptic nói gì với $f = \delta$?
:::
