---
title: "Tóm tắt"
source: content/C1-numerical-analysis/07-direct-methods/summary.md
source_hash: "8b1d5783"
translator: agent
reviewed_by: ""
---

- Phép khử tính $PA = LU$ với $\frac{2}{3} n^{3}$ flop, và mỗi lần giải với các nhân tử tốn $2n^{2}$ (@prop:dls-flops). Phép thế xuôi và thế ngược (@def:dls-forward-substitution) ổn định ngược theo từng phần tử, với $\lvert \Delta L \rvert \le \gamma_n \lvert L \rvert$ (@thm:dls-triangular-backward). Đừng bao giờ lập $A^{-1}$ để giải một hệ.
- Chọn trụ một phần làm mọi nhân tử có độ lớn không quá 1. Hệ số tăng trưởng trụ $\rho_n$ (@def:dls-growth-factor) vẫn có thể bằng $2^{n - 1}$ (@prop:dls-growth-bound), nhưng với các ma trận ngẫu nhiên nó tăng khoảng như $\sqrt{n}$. Chọn trụ toàn phần có trường hợp xấu nhất nhỏ hơn nhiều và hiếm khi cần đến.
- Định lý Wilkinson: nghiệm được tính thỏa mãn $(A + \Delta A)\hat{x} = b$ với $\lvert \Delta A \rvert \le \gamma_{3n} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert$ (@thm:dls-wilkinson), và theo chuẩn $\lVert \Delta A \rVert_\infty \le \gamma_{3n} n^{2} \rho_n \lVert A \rVert_\infty$ (@cor:dls-normwise). Khi đó sai số thuận vào khoảng $\kappa(A)$ lần sai số ngược. Một phần dư nhỏ không chứng tỏ một sai số nhỏ.
- Tinh chỉnh lặp (@def:dls-refinement) hội tụ khi $\kappa(A)$ nhân với sai số ngược nhỏ hơn $\frac{1}{2}$, đến một giới hạn được quyết định bởi độ chính xác của phần dư (@thm:dls-refinement). Với phần dư trong độ chính xác gấp đôi, nó cho nghiệm đúng đến độ chính xác làm việc.
- Cholesky không cần chọn trụ và có sai số ngược bị chặn bởi $\gamma_{n + 1} \sqrt{a_{ii} a_{jj}}$ sai khác một thừa số gần 1 (@thm:dls-cholesky-stable). LU giữ nguyên băng của một ma trận băng (@def:dls-band, @prop:dls-band-lu), và một ma trận chéo trội ngặt không cần chọn trụ và có $\rho_n \le 2$ (@def:dls-diagonally-dominant, @thm:dls-diagonal-dominance). Thuật toán Thomas giải một hệ ba đường chéo với $8n - 7$ flop (@prop:dls-thomas).
- Một ma trận thưa được lưu theo các phần tử khác không của nó, chẳng hạn theo hàng nén. Phép khử tạo ra phần tử lấp đầy (@def:dls-fill-in): trên đồ thị của ma trận, khử một đỉnh sẽ nối mọi đỉnh kề của nó với nhau (@prop:dls-graph-elimination). Thứ tự của các ẩn quyết định phần lấp đầy, và thứ tự bậc nhỏ nhất làm giảm nó.
- Hệ phương trình chuẩn bình phương số điều kiện (@prop:dls-normal-equations-condition) và có thể thất bại với các ma trận hạng đầy đủ. QR Householder ổn định ngược và cho sai số khoảng $\kappa_2(A) u$ khi phần dư nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho_{n}$ | hệ số tăng trưởng trụ của phép khử trên một ma trận cấp $n$ | @sec:dls-pivoting |
| $\gamma_{n}$ | hằng số $nu/(1 - nu)$ chặn một tích của $n$ thừa số làm tròn | @sec:dls-lu |
| $\kappa(A)$ | số điều kiện của một ma trận khả nghịch | @sec:dls-backward |
