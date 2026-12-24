---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/summary.md
source_hash: "4a6dae68"
translator: agent
reviewed_by: ""
---

- Với $p$ lẻ, số $x^p + y^p$ là tích của $p$ nhân tử $x + \zeta^i y$ (@eq:cyfd-factor).
- Vành các số nguyên của $\mathbb{Q}(\zeta_n)$ là $\mathbb{Z}[\zeta_n]$ với mọi $n$ (@thm:cyfd-integers). @eq:cyfd-discriminant cho biệt thức, và với $n \not\equiv 2 \pmod 4$, các số nguyên tố phân nhánh là các số nguyên tố chia hết $n$ (@cor:cyfd-ramified).
- Với $n = p^am$ và $p \nmid m$, số nguyên tố $p$ có $e = \varphi(p^a)$, và $f$ là cấp của $p$ modulo $m$ (@prop:cyfd-splitting). Trong một trường con, ta tính trong một nhóm thương (@prop:cyfd-subfield).
- Mọi đơn vị của $\mathbb{Z}[\zeta_p]$ là một lũy thừa của $\zeta_p$ nhân một đơn vị thực (@lem:cyfd-kummer-units).
- Số nguyên tố $p$ là chính quy nếu nhóm lớp của $\mathbb{Q}(\zeta_p)$ không có phần tử nào cấp $p$ (@def:cyfd-regular). Khi đó một iđêan có lũy thừa bậc $p$ là iđêan chính thì nó là iđêan chính (@lem:cyfd-regular).
- $\mathbb{Z}[\zeta_3]$ và $\mathbb{Z}[\zeta_5]$ là các miền Euclid (@prop:cyfd-euclidean). $\mathbb{Z}[\zeta_{23}]$ không có tính phân tích duy nhất (@prop:cyfd-twenty-three).
- Nếu $p$ chính quy thì $x^p + y^p = z^p$ không có nghiệm nào với $p \nmid xyz$ (@thm:cyfd-first-case).
- Phương trình $x^3 + y^3 = uz^3$ với một đơn vị $u$ không có nghiệm nào trong $\mathbb{Z}[\zeta_3]$ với $xyz \neq 0$ (@thm:cyfd-three).
- Phát biểu mà không chứng minh: $p$ chính quy khi và chỉ khi nó không chia hết tử số nào của $B_2, \dots, B_{p-3}$ (@thm:cyfd-criterion). Với $p$ chính quy, trường hợp thứ hai cũng đúng (@thm:cyfd-regular-flt).
- Với $p \equiv 1 \pmod 3$, đường cong $x^3 + y^3 = 1$ có $p - 2 + A$ điểm trên $\mathbb{F}_p$, trong đó $4p = A^2 + 27B^2$ và $A \equiv 1 \pmod 3$ (@thm:cyfd-cubic-count).
- Định lý Stickelberger cho các tích là iđêan chính của các iđêan liên hợp với mọi $p$ (@thm:cyfd-stickelberger, được phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\zeta_n$, $\zeta$ | căn của đơn vị $e^{2\pi i/n}$, và $\zeta_p$ với số nguyên tố lẻ $p$ của phần đang đọc | @sec:cyfd-opening |
| $\lambda$ | phần tử nguyên tố $1 - \zeta$ trên $p$ | @sec:cyfd-integers |
| $\sigma_a$ | tự đẳng cấu $\zeta_n \mapsto \zeta_n^a$ | @sec:cyfd-splitting |
| $\omega$ | căn của đơn vị $\zeta_3$ | @sec:cyfd-exponent-three |
| $B_k$ | số Bernoulli có chỉ số $k$ | @sec:cyfd-criterion |
| $\chi_0$ | đặc trưng tầm thường của $\mathbb{F}_p^\times$ | @sec:cyfd-jacobi |
| $g(\chi)$ | tổng Gauss của một đặc trưng $\chi$ | @sec:cyfd-jacobi |
| $J(\chi, \psi)$ | tổng Jacobi của $\chi$ và $\psi$ | @sec:cyfd-jacobi |
| $C_i$ | các lớp cấp $1$ hoặc $p$ mà trên đó $\sigma_a$ là phép nhân với $a^i$ | @sec:cyfd-after |
