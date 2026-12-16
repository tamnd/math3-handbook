---
title: "Tóm tắt"
source: content/C1-numerical-analysis/09-eigenvalue-computation/summary.md
source_hash: "6b3f3b7a"
translator: agent
reviewed_by: ""
---

- Một giá trị riêng đơn có số điều kiện $\kappa(\lambda) = \lVert y \rVert \lVert x \rVert / \lvert y^{*} x \rvert$ (@def:evc-eigenvalue-condition), và một thay đổi $E$ dời nó một lượng $y^{*} E x / y^{*} x + O(\lVert E \rVert^{2})$ (@prop:evc-condition-first-order). Với các ma trận chuẩn tắc, $\kappa = 1$. Một khối Jordan cỡ $n$ biến một thay đổi $\varepsilon$ thành một dịch chuyển cỡ $\varepsilon^{1/n}$ (@prop:evc-jordan-perturbation).
- Phương pháp lũy thừa hội tụ đến vectơ riêng trội với tốc độ $\lvert \lambda_2 / \lambda_1 \rvert$ (@thm:evc-power-rate). Với một ma trận đối xứng, thương Rayleigh có sai số $(\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta$, nên nó hội tụ với tốc độ bằng bình phương tốc độ đó (@thm:evc-rayleigh-symmetric).
- Phép lặp nghịch đảo với phép dịch $\sigma$ hội tụ với tốc độ $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$ (@prop:evc-inverse-rate), và phép giải gần suy biến là vô hại. Phép lặp thương Rayleigh hội tụ bậc ba với các ma trận đối xứng (@thm:evc-rqi-cubic).
- Thuật toán QR là phép lặp đồng thời trên ma trận đơn vị: $A^{k} = \bar Q_k \bar R_k$ và $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$ (@thm:evc-qr-simultaneous). Trên dạng Hessenberg, với phép hạ bậc và phép dịch Wilkinson (@def:evc-wilkinson-shift), nó cần vài bước cho mỗi giá trị riêng, khoảng $10 n^{3}$ flop cho tất cả.
- Với một ma trận ba đường chéo đối xứng, số đếm Sturm $\nu(x)$, tức số phần tử trụ âm của $T - xI$, là số giá trị riêng nhỏ hơn $x$ (@thm:evc-sturm-count), và phép chia đôi tìm bất kỳ giá trị riêng nào với $O(n)$ flop cho mỗi bit. Phương pháp Jacobi giảm $\operatorname{off}(A)^{2}$ đi $2 a_{pq}^{2}$ sau mỗi phép quay (@prop:evc-jacobi-off).
- Các nghiệm của một đa thức là các giá trị riêng của ma trận đồng hành của nó (@prop:evc-companion), và các nút Gauss là các giá trị riêng của ma trận Jacobi của các đa thức trực giao.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa(\lambda)$ | số điều kiện của một giá trị riêng đơn | @sec:evc-conditioning |
| $R(x)$ | thương Rayleigh $x^{\mathsf T} A x / x^{\mathsf T} x$ | @sec:evc-power |
| $\operatorname{off}(A)$ | căn bậc hai của tổng bình phương các phần tử nằm ngoài đường chéo của một ma trận | @sec:evc-sturm |
| $\nu(x)$ | số đếm Sturm, tức số giá trị riêng nhỏ hơn $x$ | @sec:evc-sturm |
