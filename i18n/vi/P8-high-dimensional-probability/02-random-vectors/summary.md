---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/02-random-vectors/summary.md
source_hash: "1c1e7c8e"
translator: agent
reviewed_by: ""
---

- Độ dài của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$ có kỳ vọng gần $\sqrt n$ và phương sai nhỏ hơn $1$, tiến tới $\frac12$ (@ex:rvd-gaussian-length).
- Với các tọa độ độc lập có $\mathbb{E}[X_i^2] = 1$ và chuẩn không quá $K$, $\big\lVert \lvert X \rvert - \sqrt n \big\rVert_{\psi_2} \le C K^2$ (@thm:rvd-norm).
- $X$ đẳng hướng nếu $\mathbb{E}[X X^{\mathsf T}] = I_n$ (@def:rvd-isotropic). Khi đó $\mathbb{E} \langle X, x \rangle^2 = \lvert x \rvert^2$, $\mathbb{E} \lvert X \rvert^2 = n$, và $\mathbb{E} \langle X, Y \rangle^2 = n$ với một vectơ đẳng hướng $Y$ độc lập với $X$ (@prop:rvd-isotropic).
- Hướng của $g$ có phân phối đều trên mặt cầu và độc lập với độ dài (@lem:rvd-direction). Mặt cầu, hình lập phương, phân phối Gauss, một cơ sở nhân với một hằng số và các họ có $\sum u_i u_i^{\mathsf T} = A I_n$ cho các phân phối đẳng hướng (@prop:rvd-gallery).
- Chuẩn $\lVert X \rVert_{\psi_2}$ là cận trên đúng của chuẩn của các hình chiếu (@def:rvd-sub-gaussian). Chuẩn này bị chặn bởi một số không phụ thuộc vào $n$ khi các tọa độ độc lập (@prop:rvd-product) và với mặt cầu (@thm:rvd-sphere). Với một vectơ ngẫu nhiên của cơ sở, chuẩn là $\sqrt{n/\log(n+1)}$.
- Khi số tọa độ được giữ cố định, các tọa độ đó của $\sqrt n \, \theta$ hội tụ theo phân phối đến một vectơ Gauss chuẩn tắc (@thm:rvd-maxwell), và sai số với $k$ tọa độ có cỡ $k/n$ (@rem:rvd-diaconis-freedman).
- Có $e^{n \varepsilon^2/4}$ vectơ đơn vị trong $\mathbb{R}^n$ sao cho tích của hai vectơ khác nhau bất kỳ có giá trị tuyệt đối nhỏ hơn $\varepsilon$ (@prop:rvd-almost-orthogonal).
- Tích của các dấu của $\langle g, u \rangle$ và $\langle g, v \rangle$ có kỳ vọng $\frac2\pi \arcsin \langle u, v \rangle$ (@lem:rvd-sign-identity). Từ đó ta được bất đẳng thức Grothendieck với hằng số của Krivine (@thm:rvd-grothendieck) và nhân tử $0.8786$ cho lát cắt lớn nhất (@prop:rvd-rounding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g$ | một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$ | @sec:rvd-opening |
| $\Sigma$ | ma trận $\mathbb{E}[X X^{\mathsf T}]$ của các mômen cấp hai | @sec:rvd-isotropic |
| $\sigma_{n-1}$ | độ đo xác suất đều trên $S^{n-1}$ | @sec:rvd-gallery |
| $\theta$ | một điểm ngẫu nhiên có phân phối $\sigma_{n-1}$ | @sec:rvd-gallery |
| $\lVert X \rVert_{\psi_2}$ | chuẩn dưới Gauss của một vectơ ngẫu nhiên | @sec:rvd-sub-gaussian |
| $c_n$ | giá trị lớn nhất của mật độ của $\sqrt n \, \theta_1$ với $n \ge 3$ | @sec:rvd-maxwell |
| $\varphi_k$ | mật độ của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$ | @sec:rvd-maxwell |
| $x^{\otimes q}$ | vectơ gồm mọi tích của $q$ tọa độ của $x$ | @sec:rvd-grothendieck |
