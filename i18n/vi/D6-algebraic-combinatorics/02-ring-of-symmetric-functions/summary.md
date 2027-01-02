---
title: "Tóm tắt"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/summary.md
source_hash: "013e0e94"
translator: agent
reviewed_by: ""
---

- Các đa thức đối xứng theo $n$ biến tạo thành một vành $\Lambda_n$ có $\mathbb{Z}$-cơ sở $m_\lambda$, $\ell(\lambda) \le n$ (@prop:symf-monomial-basis). Vành $\Lambda$ các hàm đối xứng dùng được cho mọi $n$ cùng một lúc. Ánh xạ $\pi_n \colon \Lambda \to \Lambda_n$ là đơn ánh trên mỗi bậc $d \le n$ (@prop:symf-truncation).
- Các ma trận có phần tử $0$ và $1$ cho $e_\lambda = \sum_\mu M_{\lambda\mu} m_\mu$, một khai triển tam giác theo thứ tự trội (@prop:symf-zero-one). Vậy $\Lambda = \mathbb{Z}[e_1, e_2, \dots]$, với các phần tử sinh tự do (@thm:symf-fundamental).
- Đẳng thức $\sum_i (-1)^i e_i h_{n-i} = 0$ có một chứng minh bằng một phép đối hợp đổi dấu. Phép đối hợp $\omega$ đổi chỗ $e_n$ và $h_n$ (@thm:symf-omega), và $\Lambda = \mathbb{Z}[h_1, h_2, \dots]$ (@cor:symf-complete-generators).
- Các hằng đẳng thức Newton nối $p_k$ với $e_k$ và $h_k$ trên $\mathbb{Z}$ (@thm:symf-newton). Trên $\mathbb{Q}$, các $p_k$ là các phần tử sinh tự do, và $h_n = \sum_{\lambda \vdash n} p_\lambda / z_\lambda$ là chỉ số chu trình của $S_n$ (@prop:symf-power-expansions). Với một số nguyên tố $q$, $f^q - f(x_1^q, x_2^q, \dots) \in q\Lambda$ (@prop:symf-prime).
- Phép đặc biệt hóa chính cho các hệ số nhị thức Gauss và các giới hạn của chúng (@prop:symf-specializations). Phép đặc biệt hóa mũ đọc ra hệ số của $x_1 \cdots x_n$ (@prop:symf-exponential).
- Phép plethysm $f[g]$ là một phép thế khi $g$ là tổng của các đơn thức, và nó giữ $\Lambda$ ổn định (@prop:symf-plethysm).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Lambda_n$ | vành các đa thức đối xứng theo $x_1, \dots, x_n$ trên $\mathbb{Z}$ | @sec:symf-polynomials |
| $m_\lambda$ | hàm đối xứng đơn thức của $\lambda$ | @sec:symf-polynomials |
| $\Lambda$ | vành các hàm đối xứng | @sec:symf-ring |
| $\Lambda^n$ | phần bậc $n$ của $\Lambda$ | @sec:symf-ring |
| $\Lambda_{\mathbb{Q}}$ | các hàm đối xứng có hệ số trong $\mathbb{Q}$ | @sec:symf-ring |
| $\pi_n$ | ánh xạ $\Lambda \to \Lambda_n$ đặt $x_i = 0$ với $i > n$ | @sec:symf-ring |
| $e_\lambda$ | hàm đối xứng sơ cấp $e_{\lambda_1} e_{\lambda_2} \cdots$ | @sec:symf-elementary |
| $M_{\lambda\mu}$ | số ma trận $0$-$1$ có tổng theo hàng $\lambda$ và tổng theo cột $\mu$ | @sec:symf-elementary |
| $h_\lambda$ | hàm đối xứng thuần nhất đầy đủ $h_{\lambda_1} h_{\lambda_2} \cdots$ | @sec:symf-complete |
| $\omega$ | phép đối hợp của $\Lambda$ với $\omega(e_n) = h_n$ | @sec:symf-complete |
| $p_\lambda$ | tổng lũy thừa $p_{\lambda_1} p_{\lambda_2} \cdots$ | @sec:symf-power-sums |
| $z_\lambda$ | số $\prod_i i^{m_i} m_i!$ | @sec:symf-power-sums |
| $\varepsilon_\lambda$ | dấu $(-1)^{\lvert \lambda \rvert - \ell(\lambda)}$ | @sec:symf-power-sums |
| $\operatorname{ex}$ | phép đặc biệt hóa mũ $\Lambda_{\mathbb{Q}} \to \mathbb{Q}[t]$ | @sec:symf-specializations |
| $f[g]$ | phép plethysm của $f$ và $g$ | @sec:symf-plethysm |
