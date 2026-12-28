---
title: "Tóm tắt"
source: content/N15-several-complex-variables/05-l2-estimates/summary.md
source_hash: "799bfa3a"
translator: agent
reviewed_by: ""
---

- Cho $T$ và $S$ là các toán tử đóng, xác định trù mật thỏa mãn $\operatorname{ran} T \subseteq \ker S$, và cho $S g = 0$. Một cận $\lvert (g, f) \rvert \le C \lVert T^* f \rVert$ với mọi $f \in \operatorname{dom} T^* \cap \ker S$ cho ta $u$ thỏa mãn $T u = g$ và $\lVert u \rVert \le C$ (@lem:dbar-functional).
- Trong trường hợp một biến, $\bar\partial u = f$ có một nghiệm thỏa mãn $\int \lvert u \rvert^2 e^{-\varphi} \le \int \lvert f \rvert^2 e^{-\varphi} / \varphi_{z \bar z}$ trên mỗi tập mở (@thm:dbar-one-variable).
- Nghiệm có chuẩn nhỏ nhất trực giao với hạt nhân của $\bar\partial$, và có chuẩn nhỏ nhất trong tất cả các nghiệm (@def:dbar-minimal).
- Với ba trọng thích hợp, các dạng trơn có giá compact trù mật đối với chuẩn đồ thị (@prop:dbar-density). Chứng minh dùng @lem:dbar-friedrichs.
- Dạng Levi của trọng xuất hiện trong đồng nhất thức cơ bản như một số hạng không chứa đạo hàm (@prop:dbar-identity, @cor:dbar-estimate).
- Định lý Hörmander: trên một tập mở giả lồi, mỗi dạng đóng $f$ kiểu $(0, 1)$ có một nghiệm thỏa mãn $\int \lvert u \rvert^2 e^{-\varphi} \le \int \lvert f \rvert_\varphi^2 e^{-\varphi}$ (@thm:dbar-hormander). Dạng Levi cũng có thể suy biến (@cor:dbar-degenerate).
- Cho $\Omega$ là một tập mở giả lồi. Nếu $\varphi - c \lvert z \rvert^2$ là đa điều hòa dưới thì các dạng đóng kiểu $(0, q)$ có nghiệm với hằng số $\frac{1}{qc}$ (@thm:dbar-higher). Các dạng đóng trong $L^2_{\mathrm{loc}}$ có nghiệm trong $L^2_{\mathrm{loc}}$ (@cor:dbar-local).
- Với mọi trọng đa điều hòa dưới trên một tập mở giả lồi, có một đánh giá với thừa số bổ sung $(1 + \lvert z \rvert^2)^{-2}$ (@thm:dbar-singular).
- Một phân bố $u$ thỏa mãn $\bar\partial u = 0$ là một hàm chỉnh hình (@lem:dbar-weyl). Đối với một dạng đóng, trơn, kiểu $(0, 1)$, mỗi nghiệm trong $L^2_{\mathrm{loc}}$ đều trơn (@thm:dbar-smooth).
- Nếu $e^{-\varphi}$ không khả tích ở gần $a$ thì một tích phân có trọng hữu hạn buộc $u(a) = 0$ đối với $u$ liên tục (@lem:dbar-vanish).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(g, f)$ | tích trong của các hàm hoặc các dạng, tuyến tính theo $f$ | @sec:dbar-operators |
| $\operatorname{dom} T$, $T^*$ | miền xác định của một toán tử, và toán tử liên hợp của toán tử đó | @sec:dbar-operators |
| $\delta$, $\delta_j$ | các toán tử $e^{\varphi} \partial e^{-\varphi}$ và $e^{\varphi} \partial_j e^{-\varphi}$ | @sec:dbar-one-variable |
| $L^2_{(0,q)}(\Omega, \varphi)$ | các dạng kiểu $(0, q)$ có chuẩn có trọng hữu hạn | @sec:dbar-weights |
| $\lVert f \rVert_\varphi$ | chuẩn có trọng của một dạng | @sec:dbar-weights |
| $\varphi_1$, $\varphi_2$, $\varphi_3$ | các trọng của ba không gian | @sec:dbar-weights |
| $\eta_\nu$, $\psi$ | các hàm cắt, và một hàm thỏa mãn $\lvert \bar\partial \eta_\nu \rvert^2 \le e^{\psi}$ | @sec:dbar-density |
| $\lvert f \rvert_\varphi^2$ | bình phương của $f$ tính với nghịch đảo của ma trận Levi | @sec:dbar-theorem |
| $\Omega_a$ | tập mức dưới $\{ p < a \}$ của hàm vét cạn | @sec:dbar-theorem |
