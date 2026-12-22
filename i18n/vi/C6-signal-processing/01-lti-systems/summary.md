---
title: "Tóm tắt"
source: content/C6-signal-processing/01-lti-systems/summary.md
source_hash: "e3237e0f"
translator: agent
reviewed_by: ""
---

- Một hệ tuyến tính bất biến theo thời gian là một ánh xạ tuyến tính trên các tín hiệu giao hoán với phép dời $S$ (@def:ltis-signal, @def:ltis-lti). Đáp ứng xung của nó là $h = T\delta$ (@def:ltis-impulse-response).
- Với $1 \le p < \infty$, mọi hệ LTI bị chặn trên $\ell^p$ là tích chập với $h$. Trên $\ell^\infty$ điều này sai: một giới hạn Banach cho một hệ có đáp ứng xung bằng $0$ mà giữ nguyên các hằng số (@thm:ltis-convolution, @prop:ltis-banach-limit).
- Tích chập với $h \in \ell^1$ đưa $\ell^p$ vào $\ell^p$ với $\lVert h * x \rVert_p \le \lVert h \rVert_1 \lVert x \rVert_p$. Ở ngoài $\ell^1$, tính kết hợp có thể sai (@def:ltis-convolution, @prop:ltis-convolution-rules). Các bộ lọc hữu hạn và đệ quy được tính bằng @alg:ltis-filter (@def:ltis-causal).
- Một bộ lọc ổn định khi và chỉ khi $h \in \ell^1$, và mức khuếch đại lớn nhất của nó đối với một tín hiệu bị chặn là $\lVert h \rVert_1$ (@def:ltis-stable, @thm:ltis-stability).
- Các âm là vectơ riêng: $h * e_\omega = \hat h(\omega)\, e_\omega$. Các hệ LTI bị chặn trên $\ell^2$ là các phép nhân $\hat x$ với các hàm $m \in L^\infty$, có chuẩn $\lVert m \rVert_\infty$. Bộ lọc Hilbert là một trong số đó và không ổn định (@def:ltis-frequency-response, @prop:ltis-eigenvectors, @thm:ltis-multiplier, @prop:ltis-hilbert-filter).
- Độ lợi là $\lvert \hat h \rvert$, theo đêxiben là $20 \log_{10} \lvert \hat h \rvert$. Trễ nhóm $\tau = -\theta'$ là độ trễ của một đường bao chậm tại một tần số là điểm dừng của độ lợi (@def:ltis-group-delay, @prop:ltis-group-delay).
- Nhiễu trắng với phương sai $\sigma^2$ ra khỏi một bộ lọc với phương sai $\sigma^2 \lVert h \rVert_2^2$. Bộ lọc $\overline{s[-n]}$ cho tỉ số tốt nhất giữa công suất tín hiệu và nhiễu, $\lVert s \rVert_2^2/\sigma^2$, và nó tính tương quan với $s$ (@def:ltis-correlation, @prop:ltis-autocorrelation, @def:ltis-white-noise, @thm:ltis-matched-filter, @alg:ltis-matched).
- Mạch điện $RC\,v' + v = u$ có đáp ứng tần số $\frac{1}{1 + 2\pi i RC \xi}$. Với một đầu vào không đổi giữa các mẫu, nó đúng bằng một hệ thức truy hồi với thừa số $e^{-T/RC}$ (@prop:ltis-rc, @prop:ltis-rc-sampled).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x[n]$ | mẫu của tín hiệu $x$ tại thời điểm $n \in \mathbb{Z}$ | @sec:ltis-opening |
| $S$ | phép dời, $(Sx)[n] = x[n-1]$ | @sec:ltis-opening |
| $\ell^p$, $\lVert x \rVert_p$ | các tín hiệu $x$ có tổng các $\lvert x[n] \rvert^p$ hữu hạn, và chuẩn | @sec:ltis-opening |
| $e_\omega$ | âm $e_\omega[n] = e^{i\omega n}$ | @sec:ltis-opening |
| $\delta$ | xung đơn vị, $\delta[0] = 1$ và $\delta[n] = 0$ tại mọi thời điểm khác | @sec:ltis-impulse |
| $h$ | đáp ứng xung của một hệ | @sec:ltis-impulse |
| $x * h$ | tích chập của dãy, $\sum_k x[k]\, h[n-k]$ | @sec:ltis-convolution |
| $\hat x(\omega)$ | biến đổi $\sum_n x[n]\, e^{-in\omega}$ | @sec:ltis-frequency |
| $T_m$ | hệ trên $\ell^2$ nhân $\hat x$ với $m$ | @sec:ltis-frequency |
| $\theta(\omega)$ | pha của một bộ lọc, góc của $\hat h(\omega)$ | @sec:ltis-delay |
| $\tau(\omega)$ | trễ nhóm của một bộ lọc, tính theo mẫu | @sec:ltis-delay |
| $r_{xy}$, $r_x$ | tương quan chéo $\sum_n x[n+k]\, \overline{y[n]}$, và tự tương quan $r_{xx}$ | @sec:ltis-matched |
| $\tilde s$ | tín hiệu đảo ngược $\tilde s[n] = \overline{s[-n]}$ | @sec:ltis-matched |
