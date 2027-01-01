---
title: "Tóm tắt"
source: content/D6-algebraic-combinatorics/04-schur-functions/summary.md
source_hash: "53b8dcf1"
translator: agent
reviewed_by: ""
---

- Hàm Schur lệch $s_{\lambda/\mu}$ là tổng của các $x^T$ trên các bảng Young có hình dạng $\lambda/\mu$ (@def:schf-schur). Nó đối xứng (@prop:schf-symmetric), và các $s_\lambda$ với $\lambda \vdash d$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda^d$ (@prop:schf-basis).
- Các đa thức phản đối xứng theo $n$ biến là $a_\delta \Lambda_n$ (@prop:schf-alternants), và các quy tắc Pieri đúng cho các định thức luân phiên (@lem:schf-alternant-pieri).
- Với $\ell(\lambda) \le n$, $s_\lambda(x_1, \dots, x_n) = a_{\lambda+\delta}/a_\delta$, và nó bằng $0$ khi $\ell(\lambda) > n$ (@thm:schf-bialternant). Do đó $s_\delta = \prod_{i<j} (x_i + x_j)$.
- Đẳng thức Cauchy đúng (@thm:schf-cauchy), nên các $s_\lambda$ với $\lambda \vdash d$ là cơ sở trực chuẩn của $\Lambda^d$ (@cor:schf-orthonormal).
- Các quy tắc Pieri khai triển $s_\mu h_k$ và $s_\mu e_k$ theo các dải (@thm:schf-pieri). Ngoài ra $\omega(s_\lambda) = s_{\lambda'}$ (@thm:schf-omega) và $s_{\lambda/\mu} = s_\mu^\perp s_\lambda$ (@thm:schf-skew-adjoint).
- Các công thức Jacobi-Trudi viết $s_{\lambda/\mu}$ thành một định thức theo các $h_k$ hoặc theo các $e_k$ (@thm:schf-jacobi-trudi), và từ đó suy ra $f^{\lambda/\mu}$ (@cor:schf-aitken).
- Công thức móc và nội dung cho giá trị của $s_\lambda(1, q, \dots, q^{n-1})$ (@thm:schf-hook-content, @cor:schf-stable-hook).
- Các phân hoạch phẳng trong một hộp tương ứng với các bảng Young có hình dạng chữ nhật, và điều này cho các công thức của MacMahon (@thm:schf-macmahon-box, @cor:schf-macmahon).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_\lambda$, $s_{\lambda/\mu}$ | hàm Schur và hàm Schur lệch | @sec:schf-tableaux |
| $K_{\lambda/\mu, \alpha}$ | số các bảng Young có hình dạng $\lambda/\mu$ và trọng số $\alpha$ | @sec:schf-tableaux |
| $\nu^\vee$ | phần bù $(N - \nu_m, \dots, N - \nu_1)$ của $\nu$ trong hộp có $m$ hàng độ dài $N$ | @sec:schf-tableaux |
| $a_\alpha$ | định thức luân phiên $\det(x_i^{\alpha_j})$ theo $n$ biến | @sec:schf-alternants |
| $\delta$ | bậc thang $(n - 1, \dots, 1, 0)$ | @sec:schf-alternants |
| $R_n$ | vành các chuỗi lũy thừa hình thức theo $x_1, \dots, x_n, y_1, \dots, y_n$ | @sec:schf-bialternant |
| $\tilde{s}_\lambda$ | thương $a_{\lambda+\delta}/a_\delta$, trước khi ta biết nó bằng $s_\lambda$ | @sec:schf-bialternant |
| $h(c)$ | độ dài móc của ô $c$ | @sec:schf-hook-content |
| $\operatorname{ct}(c)$ | số nội dung $j - i$ của ô $c = (i, j)$ | @sec:schf-hook-content |
| $n(\lambda)$ | tổng $\sum_i (i - 1) \lambda_i$ | @sec:schf-hook-content |
