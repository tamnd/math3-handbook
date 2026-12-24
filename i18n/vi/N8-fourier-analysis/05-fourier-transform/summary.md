---
title: "Tóm tắt"
source: content/N8-fourier-analysis/05-fourier-transform/summary.md
source_hash: "441f6b12"
translator: agent
reviewed_by: ""
---

- Biến đổi Fourier $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$ của $f \in L^1(\mathbb{R}^n)$ (@def:ftr-fourier-transform) là giới hạn của các hệ số Fourier của $f$ với chu kỳ ngày càng dài. Hàm hộp, $e^{-|x|}$, hàm Gauss và mật độ Cauchy có các biến đổi $\frac{\sin \pi\xi}{\pi\xi}$, $\frac{2}{1 + 4\pi^2\xi^2}$, $e^{-\pi\xi^2}$ và $e^{-2\pi|\xi|}$ (@ex:ftr-four).
- Biến đổi bị chặn bởi $\lVert f \rVert_1$, liên tục đều, và dần tới $0$ ở vô cực (@thm:ftr-riemann-lebesgue). Nó biến phép tịnh tiến thành phép điều biến và phép co giãn theo $\delta$ thành phép co giãn theo $\frac1\delta$ (@prop:ftr-rules), và nó giữ các hàm xuyên tâm vẫn là xuyên tâm (@prop:ftr-radial).
- Phép biến đổi biến tích chập thành tích (@thm:ftr-convolution), đạo hàm thành phép nhân với $2\pi i \xi_j$, và phép nhân với $x_j$ thành đạo hàm (@prop:ftr-derivative). Độ trơn của $f$ trở thành sự giảm của $\hat f$.
- Hàm Gauss $e^{-\pi|x|^2}$ là biến đổi của chính nó, và $e^{-\pi\delta|x|^2}$ có biến đổi $\delta^{-n/2} e^{-\pi|\xi|^2/\delta}$ (@thm:ftr-gaussian).
- Không gian Schwartz $\mathcal{S}(\mathbb{R}^n)$ của các hàm giảm nhanh (@def:ftr-schwartz) được phép biến đổi ánh xạ liên tục vào chính nó (@thm:ftr-schwartz-invariant), và nó trù mật trong $L^1$ (@prop:ftr-schwartz-dense).
- Công thức nhân $\int \hat f g = \int f \hat g$ (@thm:ftr-multiplication) và các nhân Gauss cho công thức nghịch đảo Fourier $f(x) = \int \hat f(\xi) e^{2\pi i x\cdot\xi} \, d\xi$ trên $\mathcal{S}(\mathbb{R}^n)$, và hầu khắp nơi khi $f, \hat f \in L^1$ (@def:ftr-inverse, @thm:ftr-inversion). Vậy $\hat f$ xác định $f$ (@cor:ftr-injective).
- Phép nghịch đảo biến hàng của $e^{-|x|}$ thành hàng Cauchy, khôi phục hàm hộp tại mọi điểm dưới dạng một tích phân suy rộng (@prop:ftr-dirichlet-integral), và cho $\int (\frac{\sin \pi\xi}{\pi\xi})^2 \, d\xi = 1$ (@eq:ftr-sinc-square). Trong $\mathbb{R}^n$, $e^{-|x|}$ có biến đổi @eq:ftr-exp-rn và hình cầu có biến đổi Bessel @eq:ftr-ball.
- Công thức hình thang tính các biến đổi và biến đổi ngược (@alg:ftr-quadrature, @alg:ftr-inverse, @alg:ftr-table); với $e^{-|x|}$ và bước $h$, sai số của nó gần với $\frac{h^2}{6}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat f(\xi)$ | biến đổi Fourier của $f$ trong $L^1(\mathbb{R}^n)$, tích phân của $f(x) e^{-2\pi i x \cdot \xi} \, dx$ | @sec:ftr-examples |
| $\mathcal{S}(\mathbb{R}^n)$ | không gian Schwartz của các hàm trơn giảm nhanh trên $\mathbb{R}^n$ | @sec:ftr-schwartz |
| $\check{f}$ | biến đổi Fourier ngược của $f$, tích phân của $f(\xi) e^{2\pi i x \cdot \xi} \, d\xi$ | @sec:ftr-inversion |
