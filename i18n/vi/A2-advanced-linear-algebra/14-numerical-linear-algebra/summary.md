---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/summary.md
source_hash: "d76b4e5e"
translator: agent
reviewed_by: ""
---

- Mỗi phép toán thực trong số học dấu phẩy động là chính xác sai khác một sai số tương đối không quá $u = \varepsilon_{\mathrm{mach}} / 2$ (@def:nla-machine-epsilon, @eq:nla-model). Tích của $n$ thừa số như vậy cho hằng số $\gamma_n = nu / (1 - nu)$ (@lem:nla-gamma), và một tích vô hướng có sai số $\gamma_n \sum \lvert x_i y_i \rvert$ (@prop:nla-dot).
- Một thuật toán là ổn định ngược nếu đáp số của nó là đáp số chính xác ứng với dữ liệu nằm trong một khoảng cách tương đối nhỏ quanh dữ liệu thật (@def:nla-backward-stable). Khi đó sai số tiến không quá khoảng $\kappa$ lần sai số ngược (@eq:nla-rule).
- QR Householder là ổn định ngược (@prop:nla-householder-stable). Phép khử với chọn trụ một phần là ổn định ngược sai khác hệ số tăng trưởng $\rho_n \le 2^{n - 1}$, vốn nhỏ trong thực tế (@prop:nla-growth).
- Mọi ma trận vuông đều đồng dạng trực giao với một ma trận Hessenberg trên (@thm:nla-hessenberg), và một bước QR có dịch giữ nguyên dạng này và các trị riêng (@thm:nla-qr-step).
- Thuật toán QR đồng thời là phương pháp lũy thừa và phép lặp nghịch đảo. Với phép dịch Wilkinson, phần tử cuối trên đường chéo phụ dưới tiến về 0 nhanh, và khoảng hai bước cho mỗi trị riêng là đủ (@alg:nla-qr).
- Phương pháp Arnoldi dựng một cơ sở trực chuẩn của không gian con Krylov $\mathcal{K}_k(A, b)$ và ma trận Hessenberg $H_k = Q_k^{\mathsf T} A Q_k$ (@def:nla-krylov-subspace, @prop:nla-arnoldi). Với $A$ đối xứng, nó trở thành hệ thức truy hồi ba số hạng Lanczos (@eq:nla-lanczos), mà các giá trị Ritz của nó tìm ra các trị riêng ở hai đầu trước tiên.
- Phương pháp gradient liên hợp cực tiểu hóa chuẩn $A$ của sai số trên $\mathcal{K}_k(A, b)$ (@thm:nla-cg-optimal), và sai số giảm ít nhất nhanh như $\bigl((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)\bigr)^k$ (@eq:nla-cg-bound).
- Một mẫu ngẫu nhiên gồm $\ell \ge \operatorname{rank} A$ vectơ sinh ra không gian ảnh của $A$ với xác suất 1 (@prop:nla-range-exact). Với một vài mẫu thêm, sai số gần $\sigma_{k + 1}$ (@eq:nla-halko), và các bước lũy thừa làm nó gần hơn nữa.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varepsilon_{\mathrm{mach}}$ | epsilon máy, khoảng cách từ 1 tới số dấu phẩy động kế tiếp | @sec:nla-floating-point |
| $\mathcal{K}_{k}(A, b)$ | không gian con Krylov sinh bởi $b, Ab, \dots, A^{k - 1} b$ | @sec:nla-krylov |
