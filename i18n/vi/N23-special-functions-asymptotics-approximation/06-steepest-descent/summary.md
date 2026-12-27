---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/summary.md
source_hash: "bdc47bf3"
translator: agent
reviewed_by: ""
---

- Một tích phân $\int g \, e^{xf}$ với $x$ lớn tập trung ở gần một vài điểm: các điểm cực đại khi số mũ là thực, các điểm dừng và các đầu mút khi số mũ là thuần ảo, và các điểm yên ngựa khi số mũ chỉnh hình (@sec:sdpt-opening).
- Phương pháp Laplace tại một đầu mút: nếu $\varphi(t) - \varphi(a) \sim \sum p_n (t - a)^{n+\mu}$ và $g(t) \sim \sum q_n (t - a)^{n+\alpha-1}$ thì tích phân của $g \, e^{-x\varphi}$ có một khai triển theo các lũy thừa $x^{-(n+\alpha)/\mu}$ (@thm:sdpt-laplace). Chứng minh lấy $\varphi$ làm biến và dùng bổ đề Watson.
- Tại một điểm cực tiểu $c$ bên trong khoảng, giá trị là $e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x\varphi''(c)}} \, \big( g(c) + \frac Ax + O(x^{-2}) \big)$ với một số $A$ tường minh (@cor:sdpt-interior). Trong $\mathbb{R}^d$, thừa số là $\frac{(2\pi/x)^{d/2}}{\sqrt{\det H}}$ (@thm:sdpt-laplace-many).
- Nếu $\varphi' \ne 0$ thì phép tích phân từng phần cho các số hạng của hai đầu mút, có cỡ $\frac1x$ (@prop:sdpt-endpoints). Một điểm dừng $c$ cho $g(c) \, e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x|\varphi''(c)|}}$ và một khai triển đầy đủ (@thm:sdpt-stationary). Tại một đầu mút, số hạng chính bằng một nửa số hạng này (@cor:sdpt-half).
- Tại một điểm yên ngựa $z_0$ với $f''(z_0) \ne 0$, tập mức của $\operatorname{Re} f$ gồm hai đường cong cắt nhau vuông góc. Giữa hai đường cong này có hai thung lũng và hai đồi, và đường dốc nhất đi qua các thung lũng (@prop:sdpt-saddle-shape).
- Phương pháp đường dốc nhất: nếu đường đi từ thung lũng này sang thung lũng kia qua $z_0$ và $\operatorname{Re} f$ thấp hơn trên phần còn lại thì tích phân là $e^{xf(z_0)} \sqrt{\frac{2\pi}{-xf''(z_0)}} \, \big( g(z_0) + O(\frac1x) \big)$ (@thm:sdpt-saddle). Hướng của đường cho dấu của căn.
- Với $\zeta = \frac23 x^{3/2}$, ta có $\mathrm{Ai}(x) \sim \frac{e^{-\zeta}}{2\sqrt\pi \, x^{1/4}}$ và $\mathrm{Bi}(x) \sim \frac{e^\zeta}{\sqrt\pi \, x^{1/4}}$ cùng với các khai triển đầy đủ. Trên nửa trục âm, các hàm này dao động với pha $\zeta - \frac\pi4$ (@thm:sdpt-airy).
- Với $\alpha > 0$ cố định, hàm Bessel $J_n(n / \cosh\alpha)$ nhỏ theo hàm mũ (@thm:sdpt-debye). Tại $\alpha = 0$, hai điểm yên ngựa nhập vào nhau, và $J_n(n)$ có cỡ $n^{-1/3}$ (@prop:sdpt-cauchy-bessel).
- Một khai triển có thể không dùng được khi một tham số dời điểm yên ngựa đến một đầu mút. Một khai triển đều với $\operatorname{erfc}$ đúng đồng thời với mọi vị trí (@thm:sdpt-uniform-erfc). Nếu hai điểm yên ngựa nhập vào nhau thì các hàm Airy làm việc này (@rem:sdpt-cfu).
- Quy tắc hình thang hội tụ nhanh trên một đường dốc nhất (@sec:sdpt-computing). Một điểm yên ngựa chỉ được tính nếu đường buộc phải đi qua điểm đó (@pit:sdpt-not-crossed).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_n$ | tích phân của $(1 - t^2)^n$ trên $[-1, 1]$ | @sec:sdpt-opening |
| $\varphi$ | số mũ thực hoặc pha, trong $e^{-x\varphi}$ hoặc $e^{ix\varphi}$ | @sec:sdpt-opening |
| $c_n$ | các hệ số của khai triển Laplace | @sec:sdpt-laplace |
| $\varphi_k$ | đạo hàm $\varphi^{(k)}(c)$ tại điểm cực tiểu | @sec:sdpt-laplace |
| $A$ | hệ số của số hạng hiệu chỉnh đầu tiên tại một điểm cực tiểu bên trong khoảng | @sec:sdpt-laplace |
| $H$ | ma trận Hesse của $\varphi$ tại điểm cực tiểu | @sec:sdpt-laplace-use |
| $\sigma$ | dấu của $\varphi''$ tại điểm dừng | @sec:sdpt-stationary |
| $z_0$ | một điểm yên ngựa của một hàm chỉnh hình | @sec:sdpt-paths |
| $\omega$ | hướng đơn vị của đường tại một điểm yên ngựa | @sec:sdpt-paths |
| $\zeta$ | biến $\frac23 x^{3/2}$ của các hàm Airy | @sec:sdpt-airy |
| $u_k$ | các hệ số trong các khai triển của $\mathrm{Ai}$ và $\mathrm{Bi}$ | @sec:sdpt-airy |
| $C$ | đường lấy tích phân cho $\mathrm{Ai}$ | @sec:sdpt-airy |
| $D_\pm$ | hai đường lấy tích phân cho $\mathrm{Bi}$ | @sec:sdpt-airy |
| $h$ | bước của quy tắc hình thang | @sec:sdpt-computing |
| $N$ | số các giá trị trong quy tắc hình thang | @sec:sdpt-computing |
