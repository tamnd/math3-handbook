---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/summary.md
source_hash: "0104b4b3"
translator: agent
reviewed_by: ""
---

- Các âm của một mặt trống tròn là các không điểm $j_{n,k}$ của các hàm $J_n$, và các không điểm của $J_1$ là các vòng tối trong ảnh của một ngôi sao. Với $x$ lớn, chuỗi lũy thừa không giúp ích gì (@sec:bsfn-opening).
- Hàm $J_\nu(z)$ là hàm nguyên theo $\nu$ với mỗi $z$ trong mặt phẳng có vết cắt. Ta có $W(J_\nu, J_{-\nu}) = -\frac{2 \sin \nu\pi}{\pi z}$ (@prop:bsfn-wronskian). Hàm $Y_\nu$ là nghiệm thứ hai với mọi $\nu$, và $W(J_\nu, Y_\nu) = \frac{2}{\pi z}$ (@thm:bsfn-second-solution).
- Tích phân Poisson (@thm:bsfn-poisson-integral) cho thấy $z^{-\nu} J_\nu$ là biến đổi Fourier của $(1 - t^2)^{\nu - 1/2}$ trên $[-1, 1]$, sai khác một thừa số. Tích phân Schläfli (@thm:bsfn-schlafli-integral) đúng với mọi $\nu$ và $\operatorname{Re} z > 0$. Với cấp nguyên, đó là tích phân Bessel.
- Biến đổi Fourier của một hàm xuyên tâm trong $\mathbb{R}^d$ là một tích phân trên nửa đường thẳng với $J_{d/2-1}$ (@thm:bsfn-radial-fourier).
- Hàm $H_\nu^{(1)} = J_\nu + iY_\nu$ là $\sqrt{\frac{2}{\pi z}} \, e^{i\omega}$ nhân với một tích phân tiến tới 1 (@thm:bsfn-hankel-integral). Khai triển $\sum i^k a_k(\nu) z^{-k}$ của nó đúng với $|\operatorname{Arg} z| \le \pi - \delta$ (@thm:bsfn-hankel-expansion). Với $\nu$ thực và $x > 0$, sai số sau $\ell \ge \max(1, |\nu| - \frac12)$ số hạng không vượt quá $|a_\ell(\nu)| x^{-\ell}$ (@prop:bsfn-hankel-bound).
- Với $\nu > -1$, mọi không điểm của $z^{-\nu} J_\nu$ là thực và đơn (@thm:bsfn-zeros). Các không điểm của $J_\nu$ và của $J_{\nu+1}$ xen kẽ nhau (@prop:bsfn-interlacing). Không điểm thứ $k$ là $\beta - \frac{4\nu^2 - 1}{8\beta} + O(k^{-3})$ với $\beta = (k + \frac\nu2 - \frac14)\pi$ (@thm:bsfn-mcmahon), và tăng theo $\nu > 0$ (@prop:bsfn-zero-derivative).
- Hàm $J_\nu$ là một tích trên các không điểm của nó (@thm:bsfn-product), và $\sum_k j_{\nu,k}^{-2} = \frac{1}{4(\nu + 1)}$ (@cor:bsfn-rayleigh).
- Ta có $K_\nu(z) = \int_0^\infty e^{-z \cosh t} \cosh \nu t \, dt$ với $\operatorname{Re} z > 0$ (@thm:bsfn-macdonald-integral). Với $x$ lớn, $K_\nu(x)$ giảm như $\sqrt{\frac{\pi}{2x}} \, e^{-x}$ và $I_\nu(x)$ tăng như $\frac{e^x}{\sqrt{2\pi x}}$ (@cor:bsfn-modified-expansion). Hàm Airy là $\mathrm{Ai}(x) = \frac1\pi \sqrt{\frac x3} \, K_{1/3}(\frac23 x^{3/2})$ với $x > 0$ (@prop:bsfn-airy).
- Với $\nu > -1$, các hàm $J_\nu(j_{\nu,k} r)$ trực giao trong $L^2((0, 1), r \, dr)$ (@prop:bsfn-orthogonality) và đầy đủ (@thm:bsfn-complete).
- Giá trị của $J_0$ tại một khoảng cách là một tổng các tích $J_n(a) J_n(b) e^{in\theta}$ (@thm:bsfn-addition). Một sóng phẳng là tổng của các sóng cầu $(2n + 1) \, i^n j_n(r) P_n(\cos \theta)$ (@thm:bsfn-plane-wave).
- Để tính $J_n(x)$, có chuỗi, truy hồi lùi và khai triển Hankel. Một phép thử các số hạng giúp chọn trước một trong ba cách ấy (@sec:bsfn-computing). Đừng đi tiến quá $n \approx x$ (@pit:bsfn-upward).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $j_{\nu,k}$ | không điểm dương thứ $k$ của $J_\nu$, với $\nu > -1$ thực | @sec:bsfn-opening |
| $J_\nu(z)$ | hàm Bessel loại một với $\nu$ và $z$ phức | @sec:bsfn-second-solution |
| $G_\nu(w)$ | hàm nguyên với $J_\nu(z) = (z/2)^\nu \, G_\nu(z^2)$ | @sec:bsfn-second-solution |
| $W(f, g)$ | định thức Wronski $f g' - f' g$ | @sec:bsfn-second-solution |
| $Y_\nu(z)$ | hàm Bessel loại hai | @sec:bsfn-second-solution |
| $H_m$ | số điều hòa $1 + \frac12 + \dots + \frac1m$ | @sec:bsfn-second-solution |
| $\sigma_d$ | diện tích của mặt cầu đơn vị trong $\mathbb{R}^d$ | @sec:bsfn-integrals |
| $H_\nu^{(1)}$, $H_\nu^{(2)}$ | các hàm Hankel | @sec:bsfn-hankel |
| $\omega$ | số $z - \frac{\nu\pi}{2} - \frac\pi4$ | @sec:bsfn-hankel |
| $a_k(\nu)$ | các hệ số của khai triển Hankel | @sec:bsfn-hankel |
| $R_\ell(z)$ | sai số của khai triển Hankel sau $\ell$ số hạng | @sec:bsfn-hankel |
| $P_\ell$, $Q_\ell$ | các tổng của các số hạng có $k$ chẵn và có $k$ lẻ trong các khai triển của $J_\nu$ và $Y_\nu$ | @sec:bsfn-hankel |
| $\beta_{\nu,k}$ | xấp xỉ đầu tiên $(k + \frac\nu2 - \frac14)\pi$ của $j_{\nu,k}$ | @sec:bsfn-zeros |
| $I_\nu$, $K_\nu$ | các hàm Bessel biến dạng | @sec:bsfn-modified |
| $c_k$ | các hệ số của một chuỗi Fourier-Bessel | @sec:bsfn-fourier-bessel |
| $j_n(z)$ | hàm Bessel cầu, với một chỉ số | @sec:bsfn-addition |
| $S_N$ | tổng cho thừa số trong thuật toán Miller | @sec:bsfn-computing |
