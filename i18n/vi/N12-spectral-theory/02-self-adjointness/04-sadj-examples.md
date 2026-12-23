---
title: "Ví dụ"
source: content/N12-spectral-theory/02-self-adjointness/04-sadj-examples.md
source_hash: "0cf45d6d"
translator: agent
reviewed_by: ""
---

Phần lớn các toán tử tự liên hợp trong thực hành là các toán tử nhân trá hình. Cho $U : \mathcal{H} \to \mathcal{K}$ là unita và $A$ có miền xác định trù mật trong $\mathcal{H}$, và cho $B = U A U^{-1}$ trên $D(B) = U D(A)$. Khi đó
$$ B^* = U A^* U^{-1} , $$ {#eq:sadj-unitary-adjoint}
vì $\langle y, B x \rangle = \langle U^{-1} y, A U^{-1} x \rangle$, và khi $x$ chạy trên $D(B)$ thì $U^{-1} x$ chạy trên $D(A)$. Vậy $B$ là đối xứng, tự liên hợp hay tự liên hợp cốt yếu khi $A$ là như vậy, và $\sigma(B) = \sigma(A)$.

## Toán tử nhân

Theo @ex:sadj-multiplication-adjoint, $M_g$ là tự liên hợp trên miền xác định tối đại của nó khi $g$ là hàm thực, và theo @thm:ubd-multiplication-spectrum, phổ của nó là miền giá trị cốt yếu của $g$, một tập con đóng của $\mathbb{R}$. Một toán tử đường chéo là trường hợp của độ đo đếm trên $\mathbb{Z}$.

## Động lượng và toán tử Laplace trên toàn không gian

Cho $\mathcal{F}$ là phép biến đổi Fourier trên $L^2(\mathbb{R}^n)$, là unita theo định lý Plancherel (@thm:plch-plancherel). Theo @def:tdis-sobolev, $\mathcal{F}$ đưa $H^m(\mathbb{R}^n)$ lên tập các $\varphi \in L^2$ với $(1 + |\xi|^2)^{m/2} \varphi \in L^2$. Theo @prop:tdis-sobolev-integer, các đạo hàm $\partial^\beta u$ cấp $|\beta| \le m$ của $u \in H^m(\mathbb{R}^n)$ nằm trong $L^2$, và theo @prop:fpde-laplacian-multiplier, các biến đổi của chúng là $(2\pi i \xi)^\beta \hat u$.

Với $n = 1$, cho $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$. Khi đó $\widehat{P u} = 2\pi \xi \, \hat u$, và $\mathcal{F}$ đưa $H^1(\mathbb{R})$ lên miền xác định của $M_{2\pi\xi}$. Vậy $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, và theo @eq:sadj-unitary-adjoint, $P$ là tự liên hợp với $\sigma(P) = \mathbb{R}$. Trên toàn đường thẳng, động lượng không cần điều kiện biên nào.

::: proposition prop:sadj-laplacian (Toán tử Laplace)
1. $-\Delta$ trên $H^2(\mathbb{R}^n)$ là tự liên hợp, và $\sigma(-\Delta) = [0, \infty)$.
2. $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$ là tự liên hợp cốt yếu, và bao đóng của nó là toán tử của phần 1.
:::

::: proof
Theo các sự kiện trên, $\widehat{-\Delta u} = 4\pi^2 |\xi|^2 \hat u$ với $u \in H^2(\mathbb{R}^n)$, và $\mathcal{F}$ đưa $H^2(\mathbb{R}^n)$ lên tập các $\varphi \in L^2$ với $(1 + |\xi|^2) \varphi \in L^2$, chính là miền xác định của $M_{4\pi^2 |\xi|^2}$. Vậy $-\Delta = \mathcal{F}^{-1} M_{4\pi^2 |\xi|^2} \mathcal{F}$ là tự liên hợp theo @ex:sadj-multiplication-adjoint và @eq:sadj-unitary-adjoint, và phổ của nó là miền giá trị cốt yếu $[0, \infty)$ của $4\pi^2 |\xi|^2$ (@thm:ubd-multiplication-spectrum).

Theo @prop:ubd-laplacian-core, $C_c^\infty(\mathbb{R}^n)$ là một lõi của toán tử ở phần 1, nên bao đóng của $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$ là toán tử đó, vốn tự liên hợp. Thu hẹp này đối xứng, vì là một thu hẹp của một toán tử tự liên hợp.
:::

## Một điểm thực của tập giải

Tiêu chuẩn cơ bản dùng $\pm i$, nhưng mọi điểm thực mà tại đó ảnh là toàn bộ không gian đều dùng được.

::: proposition prop:sadj-real-point (Một điểm thực)
Cho $A$ đối xứng, và giả sử $\operatorname{ran}(A - \lambda) = \mathcal{H}$ với một $\lambda$ thực nào đó. Khi đó $A$ là tự liên hợp.
:::

::: proof
Cho $y \in D(A^*)$. Chọn $x \in D(A)$ với $(A - \lambda) x = (A^* - \lambda) y$. Vì $A \subset A^*$, $(A^* - \lambda)(y - x) = 0$. Theo @prop:sadj-sum-product và @prop:sadj-kernel-range, $\ker(A^* - \lambda) = \operatorname{ran}(A - \lambda)^\perp = 0$, nên $y = x \in D(A)$.
:::

::: example ex:sadj-dirichlet (Điều kiện Dirichlet)
Cho $A_D = -\frac{d^2}{dx^2}$ trên các $u \in H^2(0, 1)$ với $u(0) = u(1) = 0$. Hai lần tích phân từng phần cho thấy $A_D$ đối xứng, vì các số hạng biên $\big[ \bar v u' - \bar v' u \big]_0^1$ triệt tiêu. Với $f \in L^2(0, 1)$, cho $u(x) = (1 - x) \int_0^x t f(t) \, dt + x \int_x^1 (1 - t) f(t) \, dt$. Khi đó $u(0) = u(1) = 0$, $u'(x) = - \int_0^x t f + \int_x^1 (1 - t) f$ nằm trong $H^1(0, 1)$, và $u'' = -x f - (1 - x) f = -f$. Vậy $\operatorname{ran} A_D = L^2(0, 1)$, và $A_D$ là tự liên hợp theo @prop:sadj-real-point với $\lambda = 0$. Các trị riêng của nó là $(k\pi)^2$, $k \ge 1$, với các hàm riêng $\sin k\pi x$.
:::

## Dao động tử

Toán tử $T = -\frac{d^2}{dx^2} + x^2$ trên $C_c^\infty(\mathbb{R})$ là đối xứng. Nó không là một toán tử nhân tử Fourier, nhưng nó có một hệ trực chuẩn đầy đủ gồm các hàm riêng, và điều đó là đủ. Cho $e_n$ là các hàm Hermite chuẩn hóa của @thm:plch-hermite-basis và $g_n(x) = (2\pi)^{-1/4} e_n(x / \sqrt{2\pi})$. Phép thế $y = x / \sqrt{2\pi}$ biến toán tử $-\frac{d^2}{dy^2} + 4\pi^2 y^2$ của @prop:uncp-oscillator, với các trị riêng $2\pi(2n + 1)$, thành $2\pi T$, nên
$$ -g_n'' + x^2 g_n = (2n + 1) \, g_n . $$ {#eq:sadj-oscillator-eigen}
Phép co giãn là unita trên $L^2(\mathbb{R})$, nên các $g_n$ lập thành một hệ trực chuẩn đầy đủ.

::: example ex:sadj-oscillator (Dao động tử)
Các hàm $g_n$ nằm trong $\mathcal{S}(\mathbb{R})$ nhưng không nằm trong $C_c^\infty(\mathbb{R})$, nên trước hết ta chỉ ra rằng chúng nằm trong $D(\bar T)$. Cho $\chi \in C_c^\infty(\mathbb{R})$ với $\chi = 1$ trên $[-1, 1]$, và $\chi_R(x) = \chi(x / R)$. Khi đó $\chi_R g_n \in C_c^\infty(\mathbb{R})$, $\chi_R g_n \to g_n$ trong $L^2$, và $T(\chi_R g_n) = \chi_R \, T g_n - \frac{2}{R} \chi'(x / R) \, g_n' - \frac{1}{R^2} \chi''(x / R) \, g_n \to T g_n$ trong $L^2$ khi $R \to \infty$, theo hội tụ bị trội. Vậy $g_n \in D(\bar T)$ và $\bar T g_n = (2n + 1) g_n$.

Bây giờ cho $v \in D(T^*)$ với $T^* v = \pm i v$. Vì $\bar T \subset T^*$ và $T^* = (\bar T)^*$, $\pm i \langle g_n, v \rangle = \langle g_n, T^* v \rangle = \langle \bar T g_n, v \rangle = (2n + 1) \langle g_n, v \rangle$, nên $\langle g_n, v \rangle = 0$ với mọi $n$, và $v = 0$ theo tính đầy đủ. Theo @cor:sadj-essential-criterion, $T$ là tự liên hợp cốt yếu. Cho $U v = (\langle g_n, v \rangle)_{n \ge 0}$ và $M$ là phép nhân với $2n + 1$ trên $\ell^2$. Cùng phép tính đó cho $U \bar T u = M U u$, nên $\bar T \subset U^{-1} M U$, và hai toán tử tự liên hợp này bằng nhau theo @prop:sadj-maximal.
:::

Chứng minh này không dùng được cho $A_c$ trên $(0, 1)$: các hàm riêng của $A_\theta$ không triệt tiêu ở hai đầu mút, nên chúng không nằm trong $D(\bar A_c)$.

::: check chk:sadj-examples
1. Các trị riêng và phổ của $M_g$ trên $L^2(0, 1)$ với $g(x) = \lfloor 1/x \rfloor$ là gì?
2. Dùng @eq:sadj-unitary-adjoint để chỉ ra rằng $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$ là tự liên hợp với phổ $\mathbb{R}$ và không có trị riêng.
:::
