---
title: "Tóm tắt"
source: content/D9-boolean-functions/09-invariance-principle/summary.md
source_hash: "54ec1226"
translator: agent
reviewed_by: ""
---

- Toán tử nhiễu Gauss $U_\rho f(z) = \mathbb{E}[f(\rho z + \sqrt{1 - \rho^2} \, W)]$ đối xứng, là một phép co trên mỗi $L^p(\gamma_n)$ và là một nửa nhóm. Với $\lvert \rho \rvert < 1$, toán tử này làm trơn mọi $f \in L^1(\gamma_n)$ (@prop:gsip-noise).
- Các đa thức Hermite $h_\alpha$ tạo thành một cơ sở trực chuẩn của $L^2(\gamma_n)$ (@thm:gsip-hermite-basis), và $U_\rho h_\alpha = \rho^{\lvert \alpha \rvert} h_\alpha$ (@prop:gsip-eigen).
- Bất đẳng thức siêu co $\lVert U_\rho f \rVert_q \le \lVert f \rVert_p$ với $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$ suy ra từ hình lập phương nhờ định lý giới hạn trung tâm (@thm:gsip-hypercontractive).
- Với các tổng, phương pháp thay thế cho $\lvert \mathbb{E}[\psi(S)] - \mathbb{E}[\psi(Z)] \rvert \le 0.433 M \beta$ và một cận $1.99 \beta^{1/4}$ cho các hàm phân phối (@prop:gsip-sums).
- Nguyên lý bất biến: với một đa thức đa tuyến tính $F$ có bậc không quá $k$ và các tọa độ thỏa mãn @eq:gsip-moments, sai số không vượt quá $\frac{M}{12} 9^k \sum_t \operatorname{Inf}_t[F]^2$ (@thm:gsip-invariance).
- Với các hàm thử Lipschitz, sai số không vượt quá $1.49 L \delta^{1/4}$, và ở bậc $1$, sai số của các hàm phân phối không vượt quá $2.88 (\sum_i a_i^4)^{1/5}$ (@cor:gsip-lipschitz).
- Nếu $f$ có giá trị trong $[a, b]$ và có các độ ảnh hưởng bậc thấp đều nhỏ, thì $T_{1 - \gamma} f$ trên các đầu vào Gauss ở cách $[a, b]$ không quá $\sqrt{5} \, \varepsilon^{\gamma/6}$ trong $L^2$ (@prop:gsip-bounded).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\gamma_n$ | độ đo Gauss chuẩn tắc trên $\mathbb{R}^n$ | @sec:gsip-space |
| $\Phi'$ | mật độ chuẩn tắc | @sec:gsip-space |
| $U_\rho$ | toán tử nhiễu Gauss | @sec:gsip-space |
| $H_j$, $h_j$, $h_\alpha$ | các đa thức Hermite, $h_j = H_j/\sqrt{j!}$ và $h_\alpha = \prod_i h_{\alpha_i}(z_i)$ | @sec:gsip-hermite |
| $\hat{f}(\alpha)$ | hệ số Hermite $\langle f, h_\alpha \rangle$ | @sec:gsip-hermite |
| $\operatorname{Stab}_\rho[f]$ | $\mathbb{E}[f(G) f(G')]$ với một cặp tương quan với hệ số $\rho$ | @sec:gsip-hermite |
| $\operatorname{Inf}_t[F]$ | $\sum_{S \ni t} c_S^2$ với một đa thức đa tuyến tính $F$ | @sec:gsip-invariance |
| $\delta$ | $9^k \sum_t \operatorname{Inf}_t[F]^2$ | @sec:gsip-tests |
| $\psi_\eta$, $c_4$ | dạng trơn của $\psi$ sau phép làm trơn Gauss, và $\mathbb{E} \lvert Z^3 - 3Z \rvert$ | @sec:gsip-tests |
| $\zeta$, $\zeta_\eta$ | bình phương khoảng cách tới $[a, b]$ và dạng trơn của nó | @sec:gsip-bounded |
