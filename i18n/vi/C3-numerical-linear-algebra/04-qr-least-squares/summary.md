---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/04-qr-least-squares/summary.md
source_hash: "9e84d47e"
translator: agent
reviewed_by: ""
---

- Gram-Schmidt cổ điển, Gram-Schmidt cải biên, Gram-Schmidt cổ điển chạy hai lần và QR Householder mất tính trực giao lần lượt theo $u \kappa^{2}$, $u \kappa$, $u$ và $u$ (@fig:qrl-orthogonality).
- QR Householder chọn dấu của $\alpha$ ngược với $x_1$, có $1 \le \beta \le 2$, và tốn $2 m n^{2} - \tfrac23 n^{3}$ flop. Dạng WY gọn $I - Y T Y^{\mathsf T}$ áp dụng một khối các phép phản xạ bằng các tích ma trận (@eq:qrl-beta, @prop:qrl-householder-cost, @def:qrl-wy, @prop:qrl-wy).
- Một phép quay Givens làm một phần tử bằng 0, và @alg:qrl-givens tính $c$ và $s$ mà không bị tràn số. Các phép quay phân tích một ma trận Hessenberg với $O(n^{2})$ flop, và $R Q$ lại là ma trận Hessenberg (@def:qrl-givens, @prop:qrl-givens-safe, @eq:qrl-hessenberg-qr).
- QR Householder ổn định ngược: $A + \Delta A = Q [\hat{R}; 0]$ với $Q$ trực giao chính xác và $\lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2$ (@thm:qrl-householder-stable).
- Gram-Schmidt cải biên trên $A$ là QR Householder trên $A$ được độn thêm $n$ hàng số 0, cả trong dấu phẩy động. $\hat{R}$ của nó ổn định ngược, và $\hat{Q}$ của nó mất tính trực giao theo $u \kappa$ (@thm:qrl-mgs-householder, @thm:qrl-mgs-orthogonality).
- Nghiệm bình phương tối thiểu có số điều kiện $2 \kappa / \cos \theta + \kappa^{2} \tan \theta$, trong đó $\theta$ là góc giữa $b$ và miền giá trị của $A$. QR ổn định ngược, còn hệ phương trình chuẩn cho sai số cỡ $u \kappa^{2}$ ngay cả khi $\theta = 0$ (@thm:qrl-ls-perturbation, @thm:qrl-ls-backward-stable, @fig:qrl-ls-sensitivity).
- Hệ mở rộng $K_\alpha$ đối xứng không xác định, với các giá trị riêng $\alpha$ và $\alpha/2 \pm \sqrt{\alpha^{2}/4 + \sigma_i^{2}}$. Với $\alpha$ gần $\sigma_n$, số điều kiện của nó có cỡ $\kappa$ (@def:qrl-augmented-system, @prop:qrl-augmented).
- Chọn trụ theo cột cho $\lvert r_{11} \rvert \ge \lvert r_{22} \rvert \ge \dots$ và làm lộ hạng của hầu hết các ma trận. Trên ma trận Kahan, nó không đổi chỗ cột nào, và $\lvert r_{nn} \rvert$ vượt $\sigma_n$ một thừa số $2.0 \cdot 10^{6}$ với $n = 50$. QR làm lộ hạng mạnh chặn thừa số này bởi một đa thức theo $n$ (@def:qrl-column-pivoting, @def:qrl-kahan-matrix, @prop:qrl-kahan, @fig:qrl-kahan).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha$ | ảnh $\alpha e_1$ của $x$ qua phép phản xạ Householder, $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$ | @sec:qrl-householder |
| $\beta$ | số $2/(v^{\mathsf T} v)$ được lưu cùng vectơ Householder $v$ | @sec:qrl-householder |
| $Y$, $T$ | ma trận các vectơ Householder và ma trận tam giác trên của dạng WY gọn | @sec:qrl-householder |
| $c$, $s$ | cosin và sin của một phép quay Givens | @sec:qrl-givens |
| $\tilde{\gamma}_k$ | hằng số $c k u/(1 - c k u)$ với một hằng số nguyên nhỏ $c$ | @sec:qrl-stability |
| $\theta$ | góc giữa $b$ và miền giá trị của $A$ trong một bài toán bình phương tối thiểu | @sec:qrl-ls-condition |
| $K_\alpha$ | ma trận mở rộng với các khối $\alpha I$, $A$, $A^{\mathsf T}$ và 0 | @sec:qrl-ls-condition |
| $\Pi$ | phép hoán vị các cột trong QR với chọn trụ theo cột | @sec:qrl-pivoting |
| $K_n(\theta)$ | ma trận Kahan cấp $n$ | @sec:qrl-pivoting |
