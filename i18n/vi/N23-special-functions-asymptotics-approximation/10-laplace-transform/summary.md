---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/summary.md
source_hash: "ca116413"
translator: agent
reviewed_by: ""
---

- Biến đổi của một hàm $f$ khả tích địa phương là một giới hạn của các tích phân trên $[0, T]$. Nếu hội tụ tại $s_0$, biến đổi hội tụ với $\operatorname{Re} s > \operatorname{Re} s_0$, đều trong các hình quạt, và $F$ chỉnh hình ở đó (@thm:lopc-abscissa). Hoành độ hội tụ có thể nhỏ hơn hoành độ hội tụ tuyệt đối (@ex:lopc-abscissa).
- Nếu $F$ hội tụ tại $s_0$ và $F(s_0 + n\ell) = 0$ với một $\ell > 0$ và mọi $n \ge 1$, thì $f = 0$ hầu khắp nơi (@thm:lopc-lerch). Vậy một biến đổi xác định hàm của nó (@cor:lopc-unique).
- Một tích chập trở thành một tích (@thm:lopc-convolution). Giới hạn của $f$ tại $\infty$ cho giới hạn của $sF(s)$ tại 0, và giới hạn của $f$ tại 0 cho giới hạn của $sF(s)$ tại $\infty$ (@prop:lopc-limits). Chiều ngược lại là sai nếu không có điều kiện.
- Tích phân của $\frac{1}{2\pi i} e^{st} F(s)$ trên một đường thẳng đứng cho trung bình cộng của $f(t+)$ và $f(t-)$, nếu $f$ có biến phân bị chặn ở gần $t$ (@thm:lopc-bromwich). Nếu $F$ nhỏ trên các nửa đường tròn lớn, các thặng dư của $e^{st} F(s)$ cho $f$ (@prop:lopc-residues). Một vết cắt cho một tích phân quanh vết cắt ấy (@ex:lopc-bessel-loop).
- Biểu thức $\frac{(-1)^n}{n!} \big( \frac nt \big)^{n+1} F^{(n)}\big( \frac nt \big)$ tiến tới $f(t)$ ở những chỗ $f$ liên tục. Sai số là khoảng $\frac1n \big( t f'(t) + \frac{t^2}{2} f''(t) \big)$ (@thm:lopc-post-widder).
- Các hàm có $(-1)^n F^{(n)} \ge 0$ trên $(0, \infty)$ với mọi $n$ là các biến đổi của những độ đo dương trên $[0, \infty)$ có biến đổi hữu hạn với mọi $s > 0$ (@thm:lopc-bernstein).
- Các khai triển theo lũy thừa của $\frac1s$ và thành phân thức đơn giản biến các quy tắc của Heaviside thành những phát biểu về $F$ (@prop:lopc-heaviside). Tích phân cấp $\alpha$ có thừa số $s^{-\alpha}$, và $I^\alpha I^\beta = I^{\alpha + \beta}$ (@prop:lopc-fractional). Phương trình Abel có đúng một nghiệm, với một công thức tường minh (@thm:lopc-abel-equation).
- Hàm $\frac1s e^{-x\sqrt s}$ là biến đổi của $\operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$, nhiệt độ trên một nửa đường thẳng với một đầu nóng (@prop:lopc-heat).
- Nếu điểm kỳ dị đầu tiên của $F$ là tại 0 và $F(s) \sim \sum a_n s^{\lambda_n - 1}$ ở đó, thì $f(t) \sim \sum \frac{a_n}{\Gamma(1 - \lambda_n)} t^{-\lambda_n}$ khi $t$ lớn, dưới các điều kiện của @thm:lopc-large-time. Trước hết hãy tìm các điểm kỳ dị khác (@pit:lopc-other-singularities).
- Để tính số, ta uốn đường thẳng về bên trái và dùng quy tắc hình thang (@ex:lopc-talbot). Mọi điểm kỳ dị của $F$ phải ở phía bên trái đường lấy tích phân (@pit:lopc-talbot-poles).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{L}$ | biến đổi Laplace của một hàm $f$ trên $[0, \infty)$, với các giá trị $F(s)$ | @sec:lopc-opening |
| $\sigma_c$, $\sigma_a$ | hoành độ hội tụ và hoành độ hội tụ tuyệt đối | @sec:lopc-opening |
| $S_\delta$ | hình quạt $\lvert\operatorname{Arg}(s - s_0)\rvert \le \frac\pi2 - \delta$ với đỉnh $s_0$ | @sec:lopc-opening |
| $\Phi(t)$ | tích phân của $e^{-s_0 u} f(u)$ trên $[0, t]$ | @sec:lopc-opening |
| $\rho(t)$ | tích phân của $e^{-s_0 u} f(u)$ trên $[t, \infty)$ | @sec:lopc-opening |
| $f * g$ | tích chập trên $[0, \infty)$ | @sec:lopc-rules |
| $L_n f(t)$ | xấp xỉ của $f(t)$ theo Post và Widder | @sec:lopc-post-widder |
| $k_n(v)$ | mật độ gamma trong công thức Post-Widder | @sec:lopc-post-widder |
| $\mu$ | độ đo trong định lý Bernstein | @sec:lopc-monotone |
| $p$ | ký hiệu của Heaviside cho $\frac{d}{dt}$ | @sec:lopc-operational |
| $I^\alpha f$ | tích phân cấp $\alpha > 0$ từ 0 | @sec:lopc-operational |
| $\operatorname{erfc}$ | hàm sai số bù | @sec:lopc-heat |
| $H_{r,\eta}$ | vòng quanh nửa trục âm | @sec:lopc-heat |
| $N$ | số nút của quy tắc Talbot | @sec:lopc-talbot |
| $s(\theta_k)$ | các nút của quy tắc Talbot trên đường lấy tích phân | @sec:lopc-talbot |
