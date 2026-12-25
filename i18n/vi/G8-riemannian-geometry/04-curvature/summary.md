---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/04-curvature/summary.md
source_hash: "95553702"
translator: agent
reviewed_by: ""
---

- Các đạo hàm cấp hai của $g$ tại một điểm để lại $\frac{1}{12} n^2(n^2-1)$ số mà không tọa độ nào khử được. Đó là các thành phần của $R$ (@prop:rcur-dimension), với các tính đối xứng của @prop:rcur-symmetries.
- Ta có $R = 0$ khi và chỉ khi $M$ đẳng cự địa phương với $\mathbb{R}^n$ (@thm:rcur-flat).
- Các độ cong thiết diện xác định $R$ (@prop:rcur-sectional-determines). Các không gian $S^n$, $\mathbb{R}^n$ và $\mathbb{H}^n$ có $K = 1$, $0$ và $-1$ (@ex:rcur-models).
- Độ cong Ricci $\operatorname{Ric}$ và độ cong vô hướng $\operatorname{scal}$ là các vết của $R$, và $\operatorname{div} \operatorname{Ric} = \frac{1}{2} d \operatorname{scal}$ (@thm:rcur-bianchi). Với $n \ge 3$, nếu độ cong chỉ phụ thuộc vào điểm thì nó là hằng (@thm:rcur-schur). Ta có $R = P \odot g + W$ (@prop:rcur-decomposition).
- Trong tọa độ chuẩn tắc, $g_{ij} = \delta_{ij} - \frac{1}{3} R_{iklj} x^k x^l + O(|x|^3)$ (@thm:rcur-normal-expansion). Các hình cầu nhỏ có tỉ số thể tích $1 - \frac{\operatorname{scal}}{6(n+2)} r^2 + O(r^4)$ (@cor:rcur-small-balls).
- Phương trình Gauss là $K_M = K_N + \langle \mathrm{II}(u, u), \mathrm{II}(v, v) \rangle - |\mathrm{II}(u, v)|^2$ (@thm:rcur-gauss-codazzi). Số $K(\sigma)$ là độ cong Gauss của $\exp_p(\sigma)$ tại $p$ (@cor:rcur-riemann-meaning).
- Công thức $\Omega = d\omega + \omega \wedge \omega$ tính $K$ trong một khung (@thm:rcur-cartan-second), chẳng hạn với $dr^2 + f^2 g_N$ (@prop:rcur-warped). Với $e^{2u} g$, xem @prop:rcur-conformal.
- Các mêtric song bất biến có $K = \frac{1}{4} |[X, Y]|^2$ (@prop:rcur-biinvariant). Một phép ngập Riemann không làm giảm độ cong của các mặt phẳng ngang (@thm:rcur-oneill). Không gian $\mathbb{C}P^n$ có $K$ từ $1$ đến $4$ (@cor:rcur-cpn).
- Ta có $\int_M K \, dA = 2\pi \chi(M)$ với mỗi mêtric trên một mặt compact (@thm:rcur-gauss-bonnet).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(X, Y, Z, W)$ | tensor độ cong, xem như một dạng $4$-tuyến tính | @sec:rcur-tensor |
| $R_{ijkl}$ | các thành phần của nó trong một bản đồ | @sec:rcur-tensor |
| $K(\sigma)$ | độ cong thiết diện của mặt phẳng $\sigma$ | @sec:rcur-sectional |
| $\operatorname{Ric}$ | độ cong Ricci | @sec:rcur-ricci |
| $\operatorname{scal}$ | độ cong vô hướng | @sec:rcur-ricci |
| $h \odot k$ | dạng @eq:rcur-odot từ hai dạng đối xứng | @sec:rcur-ricci |
| $W$ | tensor độ cong Weyl | @sec:rcur-ricci |
| $\mathrm{II}(X, Y)$ | dạng cơ bản thứ hai | @sec:rcur-submanifolds |
| $\vec{H}$ | vectơ độ cong trung bình | @sec:rcur-submanifolds |
