---
title: "Đáp ứng tần số"
source: content/C6-signal-processing/01-lti-systems/05-ltis-frequency.md
source_hash: "ed2453f6"
translator: agent
reviewed_by: ""
---

Mục này tính số mà một bộ lọc nhân vào một âm.

## Biến đổi của một tín hiệu

::: definition def:ltis-frequency-response (Biến đổi của một tín hiệu, đáp ứng tần số)
[Biến đổi của tín hiệu]{.idx} $x \in \ell^1$ là hàm
$$ \hat x(\omega) = \sum_{n \in \mathbb{Z}} x[n]\, e^{-in\omega}, \qquad \omega \in \mathbb{R} . $$ {#eq:ltis-transform}
Với $x \in \ell^2$ ta dùng cùng công thức đó, trong đó tổng là giới hạn trong $L^2$ trên một chu kỳ của các tổng lấy theo $\lvert n \rvert \le N$. Khi đó $\hat x$ chỉ được xác định ở ngoài một tập có độ đo không. **Đáp ứng tần số** của một bộ lọc với đáp ứng xung $h \in \ell^1$ hoặc $h \in \ell^2$ là hàm $\hat h$.
:::

::: lean def:ltis-frequency-response
:::

Với $x \in \ell^1$ chuỗi hội tụ đều theo tiêu chuẩn M (@thm:weierstrass-m-test), nên $\hat x$ liên tục, và $\lvert \hat x(\omega) \rvert \le \lVert x \rVert_1$. Hàm này có chu kỳ $2\pi$, nên đoạn $[-\pi, \pi]$ chứa mọi thông tin, và âm nhanh nhất có $\omega = \pi$.

Biến đổi này là chuỗi Fourier của N8 với dấu của số mũ đổi ngược: $x[n]$ là [[fourier-coefficient]] của $\hat x$ với chỉ số $-n$. Vậy
$$ x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat x(\omega)\, e^{in\omega}\, d\omega, \qquad \sum_{n} \lvert x[n] \rvert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, d\omega . $$ {#eq:ltis-inversion}
Theo @thm:ltwo-riesz-fischer, giới hạn trong @def:ltis-frequency-response tồn tại với mỗi $x \in \ell^2$, cả hai công thức đều đúng, và mỗi hàm trong $L^2$ của đường tròn là biến đổi của đúng một $x \in \ell^2$. Chuẩn trên đường tròn có thừa số $\frac{1}{2\pi}$, nên $\lVert x \rVert_2 = \lVert \hat x \rVert_2$.

Một phép làm trễ trở thành một thừa số có độ lớn $1$, và một tích chập trở thành một tích:
$$ \widehat{Sx}(\omega) = e^{-i\omega}\, \hat x(\omega), \qquad \widehat{h * x}(\omega) = \hat h(\omega)\, \hat x(\omega) \quad \text{với } h, x \in \ell^1 . $$ {#eq:ltis-product-rule}
Với quy tắc thứ hai, viết $e^{-in\omega} = e^{-ik\omega} e^{-i(n-k)\omega}$ trong tổng kép. Tổng kép hội tụ tuyệt đối, nên ta được lấy tổng theo $n$ trước.

## Các âm là vectơ riêng

::: proposition prop:ltis-eigenvectors (Các âm là vectơ riêng)
Với $\omega \in \mathbb{R}$, đặt $e_\omega[n] = e^{i\omega n}$, và cho $h \in \ell^1$.

(a) $h * e_\omega = \hat h(\omega)\, e_\omega$.

(b) Nếu $x \ne 0$ bị chặn và $Sx = \lambda x$ với $\lambda \in \mathbb{C}$, thì $\lambda = e^{-i\omega}$ và $x = c\, e_\omega$ với một $\omega \in \mathbb{R}$ và một $c \ne 0$ nào đó.

(c) Nếu $h$ thực thì $\hat h(-\omega) = \overline{\hat h(\omega)}$. Viết $\hat h(\omega) = \lvert \hat h(\omega) \rvert\, e^{i\theta}$. Đầu vào $\cos \omega n$ cho đầu ra $\lvert \hat h(\omega) \rvert \cos(\omega n + \theta)$.
:::

::: lean prop:ltis-eigenvectors
:::

Phần (a) chỉ cần một dòng: $\sum_k h[k]\, e^{i\omega(n-k)} = e^{i\omega n} \sum_k h[k]\, e^{-ik\omega}$. @exr:ltis-eigenvectors yêu cầu chứng minh hai phần còn lại. Vậy mọi bộ lọc ổn định có chung các vectơ riêng là các âm, và các trị riêng tạo thành đáp ứng tần số. Trường hợp hữu hạn là @prop:fagr-circulant. Trên $\ell^2$ phép dời không có vectơ riêng, vì $e_\omega$ có năng lượng vô hạn.

::: example ex:ltis-recursion-response (Bộ làm trơn đệ quy)
Với $h[n] = 0.1 \cdot 0.9^n$, $n \ge 0$, chuỗi hình học có công bội $0.9\, e^{-i\omega}$ cho $\hat h(\omega) = \frac{0.1}{1 - 0.9\, e^{-i\omega}}$, khớp với @eq:ltis-recursion-factor. Vậy $\lvert \hat h(\omega) \rvert^2 = \frac{0.01}{1.81 - 1.8 \cos \omega}$. Năng lượng của $h$ là $\frac{0.01}{1 - 0.81} = \frac{1}{19}$, và đó cũng là trung bình của $\lvert \hat h \rvert^2$ trên một chu kỳ.

Tổng quát, cho bộ lọc của @alg:ltis-filter có $h \in \ell^1$. Lấy biến đổi của $h[n] = \sum_k b_k\, \delta[n-k] + \sum_j a_j\, h[n-j]$ ta được
$$ \hat h(\omega) = \frac{\sum_{k=0}^M b_k\, e^{-ik\omega}}{1 - \sum_{j=1}^N a_j\, e^{-ij\omega}} , $$ {#eq:ltis-rational}
tại những chỗ mẫu số khác $0$.
:::

## Mọi hệ bị chặn trên $\ell^2$

Một bộ lọc ổn định nhân $\hat x$ với một hàm liên tục. Có thể gặp những hàm nào khi ta chỉ đòi hỏi một hệ bị chặn trên $\ell^2$? Một hàm thuộc $L^\infty$ của đường tròn nếu nó đo được, có chu kỳ $2\pi$, và bị chặn ở ngoài một tập có độ đo không. Chuẩn $\lVert m \rVert_\infty$ của nó là [[essential-supremum]] của $\lvert m \rvert$.

::: theorem thm:ltis-multiplier (Các hệ LTI trên $\ell^2$ là các phép nhân) {lean="none: Mathlib has the Fourier basis of L^2 of the circle, but not the bounded LTI systems on l^2 as multipliers by L^infinity functions with the equality of norms"}
(a) Cho $m \in L^\infty$ của đường tròn. Với $x \in \ell^2$, cho $T_m x$ là tín hiệu có biến đổi $m\, \hat x$. Khi đó $T_m$ là một hệ LTI bị chặn trên $\ell^2$, và $\lVert T_m \rVert = \lVert m \rVert_\infty$.

(b) Mỗi hệ LTI bị chặn $T$ trên $\ell^2$ là $T_m$ với đúng một $m \in L^\infty$, đó là $m = \hat h$ với $h = T\delta$.
:::

::: proof
(a) Nếu $\hat x \in L^2$ thì $m \hat x \in L^2$, nên $T_m x$ tồn tại theo @thm:ltwo-riesz-fischer. Ánh xạ này tuyến tính. Nó giao hoán với $S$, vì $m(\omega) e^{-i\omega} \hat x(\omega) = e^{-i\omega} m(\omega) \hat x(\omega)$. Theo @eq:ltis-inversion, $\lVert T_m x \rVert_2 = \lVert m \hat x \rVert_2 \le \lVert m \rVert_\infty \lVert x \rVert_2$.

Cận này không thể cải thiện. Cho $0 < \varepsilon < \lVert m \rVert_\infty$. Tập $E$ gồm các $\omega \in [-\pi, \pi]$ với $\lvert m(\omega) \rvert > \lVert m \rVert_\infty - \varepsilon$ có độ đo dương. Cho $x$ là tín hiệu có biến đổi bằng $1$ trên $E$ và bằng $0$ ở ngoài tập đó. Khi đó $x \ne 0$ và $\lVert T_m x \rVert_2 \ge (\lVert m \rVert_\infty - \varepsilon) \lVert x \rVert_2$.

(b) Đặt $h = T\delta \in \ell^2$ và $m = \hat h \in L^2$. Với $x$ hữu hạn ta có $Tx = \sum_k x[k]\, S^k h$. Vậy biến đổi của $Tx$ là $\sum_k x[k]\, e^{-ik\omega}\, m(\omega) = \hat x(\omega)\, m(\omega)$.

*Hàm $m$ bị chặn.* Đặt $C = \lVert T \rVert$ và $g = C^2 - \lvert m \rvert^2$, một hàm khả tích. Với mỗi $x$ hữu hạn, $\lVert Tx \rVert_2^2 \le C^2 \lVert x \rVert_2^2$ nói rằng
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} g(\omega)\, \lvert \hat x(\omega) \rvert^2\, d\omega \ge 0 . $$ {#eq:ltis-positive-mean}
Cố định $\omega_0$ và lấy $x[k] = e^{ik\omega_0} / \sqrt{N+1}$ với $0 \le k \le N$ và $x[k] = 0$ trong trường hợp còn lại. Khi đó $\lvert \hat x(\omega) \rvert^2 = \frac{1}{N+1} \big\lvert \sum_{k=0}^N e^{-ik(\omega - \omega_0)} \big\rvert^2$ là nhân Fejér $F_N(\omega_0 - \omega)$, theo phần 3 của @prop:fejr-fejer-formula. Vậy @eq:ltis-positive-mean nói rằng trung bình Fejér $\sigma_N g(\omega_0)$ ít nhất là $0$, với mọi $N$ và mọi $\omega_0$. Theo phần 2 của @thm:fejr-fejer, $\sigma_N g \to g$ trong $L^1$. Một dãy con hội tụ hầu khắp nơi (@thm:lsp-riesz-fischer), nên $g \ge 0$ hầu khắp nơi. Do đó $\lvert m \rvert \le C$ hầu khắp nơi, và $m \in L^\infty$.

*Hai hệ trùng nhau.* $T$ và $T_m$ bị chặn trên $\ell^2$, và chúng bằng nhau trên các tín hiệu hữu hạn, mà các tín hiệu này trù mật trong $\ell^2$. Vậy $T = T_m$. Nếu cũng có $T = T_{m'}$ thì $m' = m' \hat\delta$ là biến đổi của $T\delta$, nên $m' = m$.
:::

Với $h \in \ell^1$, chuẩn của bộ lọc trên $\ell^2$ là $\max_\omega \lvert \hat h(\omega) \rvert \le \lVert h \rVert_1$. Với đáp ứng của @fig:ltis-worst-input, hai số này là $2.793$ và $3.525$.

## Một hệ bị chặn nhưng không ổn định

Theo @thm:ltis-multiplier ta được chọn bất kỳ $m$ bị chặn nào, kể cả một hàm có bước nhảy. Khi đó $h \notin \ell^1$, vì biến đổi của một tín hiệu trong $\ell^1$ là hàm liên tục.

::: proposition prop:ltis-hilbert-filter (Bộ lọc Hilbert rời rạc) {lean="none: the Fourier series of the discrete Hilbert filter and its norm as a system on l^2 need a computation with Fourier coefficients on the circle that Mathlib does not give as a short proof"}
Cho $h[n] = \frac{2}{\pi n}$ với $n$ lẻ và $h[n] = 0$ với $n$ chẵn. Khi đó $h \in \ell^2$, và $\hat h(\omega) = -i$ khi $0 < \omega < \pi$ và $\hat h(\omega) = i$ khi $-\pi < \omega < 0$. Hệ $x \mapsto x * h$ trên $\ell^2$ bị chặn với chuẩn $1$. Nó giữ nguyên năng lượng của mọi tín hiệu, và áp dụng hai lần nó cho $-x$. Nó không ổn định.
:::

Đây là [[hilbert-transform]] của N8 (@def:plch-hilbert) cho các tín hiệu theo thời gian rời rạc. @exr:ltis-hilbert yêu cầu chứng minh. Một chiếc máy phải cắt đáp ứng này (@fig:ltis-hilbert).

::: figure fig:ltis-hilbert {fig=c6-ltis-hilbert width=1}
Bộ lọc Hilbert bị cắt, chỉ giữ $\lvert n \rvert \le N$. (a) Các hệ số $h[n]$ với $\lvert n \rvert \le 15$. (b) Hàm $i\,\hat h_N(\omega)$, một hàm thực, cho các bộ lọc bị cắt tại $N = 31$ và tại $N = 127$. Phần vọt lố gần các bước nhảy không nhỏ đi.
:::

Các bộ lọc bị cắt là ổn định. Tổng $\lVert h_N \rVert_1$ bằng $3.02$ với $N = 31$ và $3.90$ với $N = 127$, và nó tăng không bị chặn. Giá trị lớn nhất của $\lvert \hat h_N \rvert$ luôn ở gần $1.18$. Đây là [[gibbs-phenomenon|phần vọt lố của Gibbs]].

::: check chk:ltis-frequency
1. Tìm $\hat h$ của $y[n] = x[n] - x[n-1]$. Các giá trị của nó tại $\omega = 0$ và $\omega = \pi$ là bao nhiêu?
2. Một bộ lọc ổn định có $\hat h(\frac{\pi}{2}) = -2i$ và các hệ số thực. Đầu ra của nó với $x[n] = \cos \frac{\pi n}{2}$ là gì?
3. Chuẩn trên $\ell^2$ của trung bình cộng của ba số kề nhau là bao nhiêu? Chuẩn của nó trên $\ell^\infty$ là bao nhiêu?
:::
