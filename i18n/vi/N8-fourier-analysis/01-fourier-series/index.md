---
title: "Chuỗi Fourier của các hàm tuần hoàn"
source: content/N8-fourier-analysis/01-fourier-series/index.md
source_hash: "4af799db"
translator: agent
reviewed_by: ""
---

Một hàm có bước nhảy có thể là một tổng các hàm sin không? Sóng vuông bằng $-1$ trên $(-\pi, 0)$ và bằng $1$ trên $(0, \pi)$, và nó lặp lại với chu kỳ $2\pi$. Mỗi hàm sin đều trơn, vậy mà các tổng
$$ S_N(\theta) = \frac{4}{\pi} \Big( \sin \theta + \frac{\sin 3\theta}{3} + \dots + \frac{\sin N\theta}{N} \Big) \qquad (N \text{ odd}) $$
tiến gần hơn tới các bậc thang khi $N$ tăng, như @fig:fser-opening cho thấy.

::: figure fig:fser-opening {fig=n8-fser-opening width=0.95}
Trái: sóng vuông trên $[-\pi, \pi]$ (màu đen) và các tổng riêng $S_1$, $S_3$ và $S_5$ của chuỗi Fourier của nó. Mỗi tổng bằng $0$ tại bước nhảy $\theta = 0$. Phải: sóng răng cưa $\theta$ trên $(-\pi, \pi)$ và tổng riêng $S_5$ của chuỗi của nó, tổng này rơi trở lại $0$ tại $\pm \pi$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính các hệ số Fourier của sóng vuông, sóng tam giác, sóng răng cưa và nhân Poisson, và dùng các quy tắc cho phép tịnh tiến, phép điều biến, phép liên hợp và phép phản xạ;
- đọc độ trơn của một hàm từ tốc độ giảm của các hệ số của nó, và chặn các hệ số của một hàm có biến phân bị chặn;
- chứng minh bổ đề Riemann-Lebesgue bằng tính trù mật, và dùng nó để chứng minh rằng các hệ số của một hàm khả tích dần tới $0$;
- lấy tích chập các hàm trên đường tròn, và dùng quy tắc tích cho các hệ số của một tích chập;
- chứng minh rằng các hệ số xác định một hàm khả tích, và rằng các hệ số khả tổng cho một chuỗi hội tụ đều;
- tính tổng các chuỗi như $\sum 1/k^2$ trên các $k$ lẻ và $\sum \cos(k x)/k^2$ từ chuỗi của các hàm đơn giản.

## Kiến thức cần có

Từ A1, bạn cần các hệ số Fourier của một hàm đối với một hệ trực chuẩn, và từ A2 là biến đổi Fourier rời rạc (@alg:cip-dft). Từ N1, bạn cần tích phân từng phần (@thm:integration-by-parts) và tiêu chuẩn M (@thm:weierstrass-m-test). Từ N3, bạn cần sự hội tụ đều (@thm:nsp-uniform-limit), dạng lượng giác của định lý Weierstrass (@cor:sw-trigonometric) và các hàm có biến phân bị chặn (@def:bv-bounded-variation, @thm:bv-jordan). Từ N6, bạn cần các không gian $L^p$ và tính trù mật của các hàm bậc thang (@thm:lsp-dense), tính liên tục của phép tịnh tiến (@prop:lsp-translation), tích chập trên $\mathbb{R}^n$ (@def:fub-convolution) và định lý Tonelli (@thm:fub-tonelli). Từ N7, bạn cần bất đẳng thức Bessel và đẳng thức Parseval (@prop:hilb-bessel, @thm:hilb-parseval) và tính đầy đủ của hệ lượng giác (@thm:hilb-trig-complete).

Trong tập này, một hàm trên đường tròn là một hàm của $\theta$ với chu kỳ $2\pi$, và các hệ số mang thừa số $\frac{1}{2\pi}$:
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-i n \theta} \, d\theta . $$
Chương 5 dùng cách chuẩn hóa thông dụng còn lại trên $\mathbb{R}^n$, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, và liên hệ nó với cách chuẩn hóa này.
