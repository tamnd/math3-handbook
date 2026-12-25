---
title: "Độ lợi, pha và độ trễ"
source: content/C6-signal-processing/01-lti-systems/06-ltis-delay.md
source_hash: "acab7c77"
translator: agent
reviewed_by: ""
---

## Độ lợi theo đêxiben

Viết $\hat h(\omega) = g(\omega)\, e^{i\theta(\omega)}$ với $g(\omega) = \lvert \hat h(\omega) \rvert$. Hàm $g$ là [độ lợi]{.idx} của bộ lọc, và $\theta$, xác định sai khác các bội của $2\pi$ tại những chỗ $g \ne 0$, là [pha]{.idx} của nó. Công suất của một âm, tức trung bình của bình phương các mẫu, được nhân với $g^2$. Vậy độ lợi tính theo [[decibel|đêxiben]] (@def:lsc-decibel) là $10 \log_{10} g^2 = 20 \log_{10} g$. Độ lợi $\frac{1}{10}$ là $-20$ dB, và một nửa công suất là $-3.01$ dB. Khi các bộ lọc nối tiếp nhau, các đêxiben cộng lại. @fig:ltis-responses cho thấy độ lợi của ba bộ làm trơn.

::: figure fig:ltis-responses {fig=c6-ltis-responses width=1}
Độ lợi của ba bộ làm trơn. (a) Viết bằng số thường. (b) Tính theo đêxiben. Hai bộ đầu có một không điểm, tại $\frac{2\pi}{3}$ và tại $\pi$. Độ lợi thấp nhất của bộ lọc đệ quy là $-25.575$ dB, tại $\pi$.
:::

Bộ lọc đệ quy giảm công suất còn một nửa ngay tại $\omega = 0.105$, ứng với một chu kỳ khoảng 60 mẫu.

## Hai độ trễ

Một âm $e^{i\omega n}$ đi ra thành $g\, e^{i(\omega n + \theta)} = g\, e^{i\omega(n + \theta/\omega)}$. Vậy với $\omega \ne 0$ nó trễ $-\theta(\omega)/\omega$ mẫu, đó là [độ trễ pha]{.idx}. Ta lấy hàm $\theta$ liên tục xuất phát từ $\theta(0) = 0$. Trong @ex:ltis-smoothers, độ trễ này là $0.507/\omega = 8.07$ mẫu. Nhưng một âm không bao giờ bắt đầu và không bao giờ kết thúc. Để gửi một thông điệp, ta phải thay đổi một điều gì đó, chẳng hạn độ lớn của âm. Khi nào thì sự thay đổi ấy đến nơi?

Lấy hai âm có các tần số gần nhau $\omega_0 \pm \varepsilon$. Tổng của chúng là $2 \cos(\varepsilon n)\, e^{i\omega_0 n}$: một âm nhanh, gọi là [sóng mang]{.idx}, nằm trong [đường bao]{.idx} chậm $2 \cos \varepsilon n$. Nếu độ lợi bằng $1$ ở gần $\omega_0$, bộ lọc cộng thêm các pha $\theta(\omega_0 \pm \varepsilon) \approx \theta(\omega_0) \pm \varepsilon\, \theta'(\omega_0)$. Vậy đường bao trở thành xấp xỉ $2 \cos\big( \varepsilon (n + \theta'(\omega_0)) \big)$. Nó trễ $-\theta'(\omega_0)$ mẫu.

::: definition def:ltis-group-delay (Trễ nhóm)
Cho $\sum_n \lvert n\, h[n] \rvert < \infty$ và $\hat h(\omega) \ne 0$. **Trễ nhóm** của bộ lọc $h$ tại $\omega$ là
$$ \tau(\omega) = \operatorname{Re} \frac{i\, \hat h'(\omega)}{\hat h(\omega)} = \operatorname{Re} \frac{\sum_n n\, h[n]\, e^{-in\omega}}{\hat h(\omega)} . $$ {#eq:ltis-group-delay}
:::

::: lean def:ltis-group-delay
:::

Điều kiện trên $h$ cho phép ta đạo hàm chuỗi theo từng số hạng, và điều đó cho dạng thứ hai. Ở gần $\omega$ ta có $\hat h = g\, e^{i\theta}$ với $g > 0$ và $\theta$ khả vi. Khi đó $\frac{i\hat h'}{\hat h} = \frac{i g'}{g} - \theta'$. Vậy $\tau = -\theta'$, và phần ảo bằng $0$ đúng khi $g'(\omega) = 0$.

::: proposition prop:ltis-group-delay (Bộ lọc làm trễ đường bao) {lean="none: the envelope bound needs a Taylor expansion of the frequency response and of a twice differentiable envelope inside the convolution sum, which has no short proof from Mathlib"}
Cho $\sum_n n^2 \lvert h[n] \rvert < \infty$, $\hat h(\omega_0) \ne 0$ và $\lvert \hat h \rvert'(\omega_0) = 0$. Cho $a \colon \mathbb{R} \to \mathbb{C}$ có đạo hàm liên tục đến cấp hai với $\lvert a'' \rvert \le M$, và cho $\varepsilon > 0$. Đầu vào $x[n] = a(\varepsilon n)\, e^{i\omega_0 n}$ cho một đầu ra $y$ với
$$ \Big\lvert y[n] - \hat h(\omega_0)\, e^{i\omega_0 n}\, a\big( \varepsilon (n - \tau(\omega_0)) \big) \Big\rvert \le \frac{\varepsilon^2 M}{2} \Big( \sum_k k^2 \lvert h[k] \rvert + \lvert \hat h(\omega_0) \rvert\, \tau(\omega_0)^2 \Big) $$ {#eq:ltis-envelope-error}
với mọi $n \in \mathbb{Z}$.
:::

::: proof
Đặt $t = \varepsilon n$ và $\tau = \tau(\omega_0)$. Đầu ra là $y[n] = e^{i\omega_0 n} \sum_k h[k]\, e^{-ik\omega_0}\, a(t - \varepsilon k)$. Theo công thức Taylor với phần dư dạng tích phân, $a(t - s) = a(t) - s\, a'(t) + R(s)$ với $\lvert R(s) \rvert \le \frac{M s^2}{2}$. Với $s = \varepsilon k$, tổng trở thành
$$ \hat h(\omega_0)\, a(t) - \varepsilon\, a'(t) \sum_k k\, h[k]\, e^{-ik\omega_0} + \sum_k h[k]\, e^{-ik\omega_0} R(\varepsilon k) . $$
Tổng cuối có giá trị tuyệt đối không quá $\frac{\varepsilon^2 M}{2} \sum_k k^2 \lvert h[k] \rvert$. Tổng ở giữa là $i \hat h'(\omega_0)$. Vì $\omega_0$ là một điểm dừng của độ lợi, thương $i\hat h'(\omega_0)/\hat h(\omega_0)$ là số thực, nên nó bằng $\tau$. Do đó hai số hạng đầu là $\hat h(\omega_0) \big( a(t) - \varepsilon \tau a'(t) \big)$. Theo công thức Taylor với $s = \varepsilon \tau$, biểu thức này khác $\hat h(\omega_0)\, a(t - \varepsilon\tau)$ không quá $\lvert \hat h(\omega_0) \rvert \frac{M \varepsilon^2 \tau^2}{2}$.
:::

::: example ex:ltis-recursion-delay (Độ trễ của bộ lọc đệ quy)
Cho $\hat h(\omega) = \frac{0.1}{1 - 0.9\, e^{-i\omega}}$. Khi đó $i\hat h'(\omega) = \frac{0.1 \cdot 0.9\, e^{-i\omega}}{(1 - 0.9\, e^{-i\omega})^2}$, và
$$ \tau(\omega) = \operatorname{Re} \frac{0.9\, e^{-i\omega}}{1 - 0.9\, e^{-i\omega}} = \frac{0.9 \cos \omega - 0.81}{1.81 - 1.8 \cos \omega} . $$
Tại $\omega = 0$ độ lợi có một điểm dừng, và $\tau(0) = \frac{0.09}{0.01} = 9$. Tại tần số $\frac{2\pi}{100}$ của @ex:ltis-smoothers, trễ nhóm đã giảm xuống $6.51$, trong khi độ trễ pha là $8.07$. Tại $\omega = \pi$, trễ nhóm là $-\frac{0.9}{1.9} \approx -0.47$.
:::

Để thấy độ trễ trên một sóng mang, nhân $h[n]$ với $e^{i\omega_0 n}$. Phép nhân này dời đáp ứng tần số đi $\omega_0$, nên tại $\omega_0$ bộ lọc mới có độ lợi $1$, pha $0$ và trễ nhóm $9$ (@fig:ltis-delay). Sai số lớn nhất của đường bao đã dời là $0.026$. Cận của @prop:ltis-group-delay, với $\varepsilon = \frac{1}{40}$, $M = 1$ và $\sum_k k^2 \lvert h[k] \rvert = 171$, là $\frac{171 + 81}{3200} \approx 0.079$.

::: figure fig:ltis-delay {fig=c6-ltis-delay width=1}
Một đường bao chậm trên một sóng mang, trước và sau một bộ lọc có trễ nhóm 9 tại tần số đó. Đầu vào là $x[n] = e^{-(n/40)^2/2}\, e^{i\omega_0 n}$ với $\omega_0 = \frac{2\pi}{10}$, và bộ lọc là bộ lọc đệ quy $y[n] = 0.9\, e^{i\omega_0} y[n-1] + 0.1\, x[n]$. Các khung cho thấy phần thực. Đường bao dời đi 9 mẫu, còn sóng mang bên trong không dời.
:::

## Các bộ lọc làm trễ mọi âm như nhau

Cho $h$ là một bộ lọc FIR thực với các hệ số $h[0], \dots, h[M]$ và $h[n] = h[M - n]$. Ghép hệ số thứ $n$ với hệ số thứ $M - n$:
$$ \hat h(\omega) = e^{-i\omega M/2} A(\omega), \qquad A(\omega) = \sum_{n=0}^M h[n] \cos\big( \omega (n - \tfrac{M}{2}) \big) . $$ {#eq:ltis-linear-phase}
Hàm $A$ là thực. Tại những chỗ $A(\omega) \ne 0$, pha là $-\frac{\omega M}{2}$, hoặc số này cộng $\pi$. Vậy trễ nhóm bằng đúng $\frac{M}{2}$ mẫu. Một bộ lọc như vậy có [pha tuyến tính]{.idx}.

::: check chk:ltis-delay
1. Một bộ lọc có độ lợi $0.5$ tại một tần số nào đó. Đó là bao nhiêu đêxiben? Độ lợi ứng với $-40$ dB là bao nhiêu?
2. Độ trễ pha và trễ nhóm của $y[n] = x[n-3]$ là bao nhiêu?
:::
