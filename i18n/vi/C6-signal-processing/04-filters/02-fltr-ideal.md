---
title: "Bộ lọc thông thấp lý tưởng"
source: content/C6-signal-processing/04-filters/02-fltr-ideal.md
source_hash: "bc782fbe"
translator: agent
reviewed_by: ""
---

## Các hệ số của một hàm hộp

::: definition def:fltr-ideal (Bộ lọc thông thấp lý tưởng) {lean="none: thư viện này chỉ có hàm mà bộ lọc nhân vào, chưa có bộ lọc như một hệ"}
Cho $0 < \omega_c < \pi$. **Bộ lọc thông thấp lý tưởng** với tần số cắt $\omega_c$ là hệ bị chặn trên $\ell^2$ nhân $\hat x$ với hàm $m$ có chu kỳ $2\pi$, trong đó $m(\omega) = 1$ khi $\lvert \omega \rvert \le \omega_c$ và $m(\omega) = 0$ khi $\omega_c < \lvert \omega \rvert \le \pi$.
:::

Đây là một trong các hệ của @thm:ltis-multiplier. Các mẫu của đáp ứng xung của nó là các hệ số Fourier của $m$:
$$ h[n] = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} e^{in\omega}\, d\omega = \frac{\sin \omega_c n}{\pi n} \quad (n \ne 0), \qquad h[0] = \frac{\omega_c}{\pi} . $$ {#eq:fltr-ideal-taps}
Với $\omega_c = \frac{\pi}{2}$, các hệ số là $\frac12$ tại $0$, rồi $\frac1\pi, 0, -\frac{1}{3\pi}, 0, \frac{1}{5\pi}, \dots$ ở cả hai phía.

::: proposition prop:fltr-ideal (Bộ lọc lý tưởng làm được gì và không làm được gì) {lean="none: Mathlib has the Fourier basis of L^2 of the circle, but the Lean files do not identify l^2 signals with L^2 of the circle, which the ideal filter as an orthogonal projection needs"}
Bộ lọc thông thấp lý tưởng với tần số cắt $\omega_c$ là phép chiếu trực giao của $\ell^2$ lên tập các tín hiệu $x$ có $\hat x(\omega) = 0$ với hầu hết $\omega$ thỏa mãn $\omega_c < \lvert \omega \rvert \le \pi$. Nó không nhân quả và cũng không ổn định.
:::

::: proof
Phép nhân với $m$ giữ nguyên đúng các tín hiệu của tập này. Với $x$ bất kỳ, biến đổi của $Tx$ và $x - Tx$ là $m \hat x$ và $(1 - m) \hat x$. Với $y$ thuộc tập này, $\hat y = m \hat y$, nên tích của $(1 - m) \hat x$ và $\overline{\hat y}$ bằng $0$. Theo đẳng thức Parseval, $x - Tx$ trực giao với $y$, nên $T$ là phép chiếu.

Bộ lọc không nhân quả, vì $h[-1] = \frac{\sin \omega_c}{\pi} > 0$. Giả sử nó ổn định. Khi đó $h \in \ell^1$ theo @thm:ltis-stability, và $\hat h$ là giới hạn đều của các hàm liên tục, nên nó liên tục. Nhưng $\hat h = m$ hầu khắp nơi, và không có hàm liên tục nào trùng với $m$ hầu khắp nơi ở gần bước nhảy của $m$.
:::

Bộ lọc lý tưởng cần cả bản ghi, kể cả tương lai. Một độ trễ cũng không giúp được, vì các hệ số kéo dài đến $-\infty$.

## Một bộ lọc nhân quả không thể xóa một dải

Một bộ lọc nhân quả khác có thể bằng đúng $0$ trên một dải không? Tại từng tần số riêng lẻ thì việc này dễ: trung bình của ba mẫu kề nhau xóa $\frac{2\pi}{3}$. Trên một khoảng thì không thể.

::: theorem thm:fltr-causal-gap (Bộ lọc nhân quả ổn định không có khe) {lean="none: Mathlib has no theorem that a causal l^1 filter whose response vanishes on an interval is 0, which needs the boundary uniqueness of functions in the Hardy space"}
Cho $h \in \ell^1$ với $h[n] = 0$ khi $n < 0$. Nếu $\hat h(\omega) = 0$ với mọi $\omega$ trong một khoảng có độ dài dương thì $h = 0$.
:::

::: proof
Đặt $F(z) = \sum_{n \ge 0} h[n]\, z^n$. Chuỗi hội tụ đều với $\lvert z \rvert \le 1$. Vậy $F$ liên tục trên hình tròn đóng và chỉnh hình trong hình tròn mở $\mathbb{D}$, và $F(e^{-i\omega}) = \hat h(\omega)$. Theo giả thiết, $F = 0$ trên một cung mở của đường tròn.

Hữu hạn bản quay của cung này phủ đường tròn, như trong @fig:fltr-rotations. Vậy có các góc $\theta_1, \dots, \theta_m$ sao cho với mọi $z$ có $\lvert z \rvert = 1$, một trong các số $e^{i\theta_j} z$ nằm trên cung. Khi đó tích
$$ G(z) = F(e^{i\theta_1} z)\, F(e^{i\theta_2} z) \cdots F(e^{i\theta_m} z) $$
bằng $0$ trên cả đường tròn. Nó cũng liên tục trên hình tròn đóng và chỉnh hình trong $\mathbb{D}$. Cho $G(z) = \sum_{n \ge 0} g_n z^n$ trong $\mathbb{D}$. Với $0 < r < 1$, ta lấy tích phân từng số hạng và được
$$ g_n r^n = \frac{1}{2\pi} \int_0^{2\pi} G(re^{it})\, e^{-int}\, dt . $$
Khi $r \to 1$, các hàm $G(re^{it})$ dần đều đến $G(e^{it}) = 0$. Vậy $g_n = 0$ với mọi $n$, và $G = 0$ trong $\mathbb{D}$.

Bây giờ mỗi $z \in \mathbb{D}$ là một không điểm của một trong $m$ thừa số. Hình tròn không đếm được, nên một thừa số có không đếm được không điểm trong $\mathbb{D}$. Các hình tròn $\lvert z \rvert \le 1 - \frac1k$, $k = 2, 3, \dots$, phủ $\mathbb{D}$. Một hình trong số đó chứa vô hạn không điểm này, và chúng có một điểm giới hạn trong hình đó. Theo @thm:cif-identity, thừa số này bằng $0$ trong $\mathbb{D}$. Vậy $F = 0$, và mọi hệ số $h[n]$ của nó bằng $0$.
:::

::: figure fig:fltr-rotations {fig=c6-fltr-rotations width=0.8}
Chứng minh của @thm:fltr-causal-gap. (a) Một cung của đường tròn đơn vị mà trên đó $F$ triệt tiêu. (b) Bốn bản quay phủ đường tròn.
:::

Vậy sai số dải chắn $\delta_s$ trong @def:fltr-specification phải dương.

## Cắt các hệ số

Ta vẫn có thể bắt đầu từ các hệ số lý tưởng, giữ lại những hệ số có $\lvert n \rvert \le K$, và làm chúng trễ $K$ bước. Kết quả là một bộ lọc nhân quả với $2K + 1$ hệ số. Trước khi làm trễ, đáp ứng của nó là hàm thực
$$ A_K(\omega) = \frac{\omega_c}{\pi} + \frac{2}{\pi} \sum_{n=1}^{K} \frac{\sin \omega_c n}{n} \cos n\omega , $$ {#eq:fltr-cut}
một tổng riêng Fourier của hàm hộp $m$. Một tổng riêng ở gần một bước nhảy cho thấy [[gibbs-phenomenon|hiện tượng Gibbs]].

::: example ex:fltr-gibbs (Phần vọt lố không mất đi)
Cho $\omega_c = \frac{\pi}{2}$. Hàm hộp là $m(\omega) = \frac12 + \frac12 w\big(\omega + \frac{\pi}{2}\big)$, trong đó $w$ là sóng vuông có giá trị $1$ trên $(0, \pi)$ và $-1$ trên $(-\pi, 0)$. Vậy @thm:fejr-gibbs cho chính xác giá trị lớn nhất của $A_K$. Với $K$ chẵn, giá trị này đạt được tại $\omega = \frac{\pi}{2} - \frac{\pi}{K}$. Các đỉnh là $1.0912$, $1.0896$ và $1.0895$ với 21, 101 và 401 hệ số (@fig:fltr-gibbs). Giới hạn của chúng là
$$ \frac12 + \frac1\pi \int_0^\pi \frac{\sin t}{t}\, dt = 1.08949 . $$

Khi có nhiều hệ số hơn, phần vọt lố tiến gần bước nhảy hơn chứ không nhỏ đi. Do đối xứng, điều đó cũng đúng trong dải chắn. Vậy độ suy giảm ở gần tần số cắt vẫn là 21 dB với mọi số hệ số.
:::

::: figure fig:fltr-gibbs {fig=c6-fltr-gibbs width=1}
Đáp ứng $A_K$ của bộ lọc thông thấp lý tưởng với tần số cắt $\frac{\pi}{2}$, bị cắt còn (a) 21, (b) 101 và (c) 401 hệ số. Dấu chấm đánh dấu giá trị lớn nhất.
:::

Các tần số cắt khác cho cùng giới hạn này. Các Mục 4.4 đến 4.6 từ bỏ cạnh dốc đứng theo ba cách, tất cả đều với các hệ số đối xứng, nên trước hết ta xét tính đối xứng.

::: check chk:fltr-ideal
1. Tính các hệ số $h[0], h[1], h[2], h[3]$ của bộ lọc thông thấp lý tưởng với tần số cắt $\frac{\pi}{3}$.
2. Bộ lọc lý tưởng với tần số cắt $\frac{\pi}{2}$ trả về tín hiệu nào khi $x[n] = \delta[n]$? Nó giữ lại bao nhiêu phần năng lượng?
3. Vì sao @thm:fltr-causal-gap không mâu thuẫn với sự tồn tại của bộ lọc thông thấp lý tưởng? Bộ lọc nào ổn định nhưng không nhân quả mà có một khe?
:::
