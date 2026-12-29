---
title: "Tóm tắt"
source: content/D9-boolean-functions/01-fourier-expansion/summary.md
source_hash: "4c4088ae"
translator: agent
reviewed_by: ""
---

- Hình lập phương $\{-1, 1\}^n$ mang xác suất đều và tích trong $\langle f, g \rangle = \mathbb{E}[fg]$. Với các hàm Boole $f$ và $g$, $\langle f, g \rangle = 1 - 2 \Pr[f \ne g]$ (@prop:wcub-distance).
- $2^n$ đặc trưng $\chi_S(x) = \prod_{i \in S} x_i$ là một cơ sở trực chuẩn, với $\chi_S \chi_T = \chi_{S \triangle T}$. Vậy mỗi $f$ là một đa thức đa tuyến tính duy nhất $\sum_S \hat{f}(S) \chi_S$ với $\hat{f}(S) = \mathbb{E}[f \chi_S]$ (@thm:wcub-expansion).
- Plancherel và Parseval: $\langle f, g \rangle = \sum_S \hat{f}(S) \hat{g}(S)$, nên $\mathbb{E}[f] = \hat{f}(\emptyset)$ và $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$ (@thm:wcub-parseval, @prop:wcub-mean-variance). Với hàm Boole $f$, các bình phương $\hat{f}(S)^2$ là một phân phối xác suất, và $W^k[f]$ là xác suất của kích thước $k$ (@def:wcub-weight).
- Một tích chập nhân các hệ số với nhau, một trung bình theo $I$ giữ lại các tập không giao với $I$, và một hạn chế $f_z$ có các hệ số $\sum_{T} \hat{f}(S \cup T) \chi_T(z)$ (@prop:wcub-convolution, @prop:wcub-averaging, @prop:wcub-restriction).
- Một hàm độc tài và một hàm chẵn lẻ có một hệ số khác không. Tích trong modulo 2 là hàm bent (@prop:wcub-bent). Hàm đa số có các hệ số bằng không ở các mức chẵn, có một công thức tường minh ở các mức lẻ, và có hơn $63$ phần trăm trọng lượng ở mức 1 (@prop:wcub-majority, @sec:wcub-catalogue).
- Biến đổi nhanh tính tất cả $2^n$ hệ số bằng $n 2^n$ phép toán (@prop:wcub-fast-transform). Một hàm $f \ne 0$ có $|\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| \ge 2^n$, với dấu bằng cho các hình lập phương con và các không gian con (@thm:wcub-uncertainty, @sec:wcub-group).
- Theo các bit, hình lập phương là nhóm $\mathbb{F}_2^n$, và các đặc trưng là các đồng cấu từ nó đến $\{-1, 1\}$ (@prop:wcub-homomorphisms). Trung bình của $f$ trên một không gian con $H$ là tổng của $\hat{f}$ trên $H^{\perp}$ (@prop:wcub-poisson).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\{-1, 1\}^n$ | hình lập phương Boole có số chiều $n$ với xác suất đều | @sec:wcub-cube |
| $x^{\oplus i}$ | điểm $x$ với dấu của tọa độ $x_i$ đã đổi | @sec:wcub-cube |
| $x^{i \to b}$ | điểm $x$ với tọa độ $x_i$ được thay bằng $b$ | @sec:wcub-cube |
| $\mu(A)$ | độ đo $\lvert A \rvert / 2^n$ của một tập các điểm của hình lập phương | @sec:wcub-cube |
| $\chi_S$ | đặc trưng của hình lập phương Boole, tích các tọa độ $x_i$ với $i \in S$ | @sec:wcub-expansion |
| $\hat{f}(S)$ | hệ số Fourier $\mathbb{E}[f \chi_S]$ của một hàm trên hình lập phương | @sec:wcub-expansion |
| $W^k[f]$ | trọng lượng Fourier của $f$ ở mức $k$, tổng của $\hat{f}(S)^2$ theo $\lvert S \rvert = k$ | @sec:wcub-parseval |
| $W^{\le k}[f]$ | trọng lượng Fourier của $f$ ở các mức không quá $k$ | @sec:wcub-parseval |
| $f^{=k}$ | phần có bậc đúng bằng $k$ trong khai triển của $f$ | @sec:wcub-parseval |
| $f^{\le k}$ | phần có bậc không quá $k$ trong khai triển của $f$ | @sec:wcub-parseval |
| $\mathbb{E}_I f$ | trung bình của $f$ theo các tọa độ trong $I$, một hàm của các tọa độ khác | @sec:wcub-restrictions |
| $f_z$ | hạn chế của $f$ với các tọa độ ngoài $J$ được cố định bằng $z$ | @sec:wcub-restrictions |
| $\mathrm{Maj}_n$ | hàm đa số của $n$ dấu, với $n$ lẻ | @sec:wcub-cube |
| $\mathrm{IP}_{2k}$ | tích trong modulo 2 trên $2k$ bit, theo các dấu | @sec:wcub-catalogue |
