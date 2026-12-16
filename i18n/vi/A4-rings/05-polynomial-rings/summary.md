---
title: Tóm tắt
source: content/A4-rings/05-polynomial-rings/summary.md
source_hash: "fb145ee3"
translator: agent
reviewed_by: ""
---

- Vành đa thức $R[x]$ trên một vành giao hoán $R$ là vành các dãy hệ số hữu hạn, với phép nhân bằng tích chập (@def:pring-polynomial-ring). Trên một miền nguyên, $\deg fg = \deg f + \deg g$, $R[x]$ là một miền nguyên, và các phần tử khả nghịch của nó là các phần tử khả nghịch của $R$ (@prop:pring-degree, @prop:pring-units). Một đồng cấu đi ra từ $R[x]$ được xác định bởi các giá trị của nó trên $R$ và tại $x$ (@prop:pring-universal).
- Phép chia có dư dùng được trên mọi vành giao hoán khi số chia là monic (@thm:pring-division). Số dư của $f$ khi chia cho $x - a$ là $f(a)$. Trên một miền nguyên một đa thức khác không bậc $n$ có nhiều nhất $n$ nghiệm (@thm:pring-roots), nhưng $x^2 - 1$ có bốn nghiệm trong $\mathbb{Z}/8$. Trên $\mathbb{F}_p$, $x^p - x$ là tích của mọi $x - a$.
- $R[x, y] = R[x][y]$, và $R[x_1, \dots, x_n]$ được dựng theo cùng cách. Trong $F[x, y]$ iđêan $(x, y)$ không phải iđêan chính, và trong $\mathbb{Z}[x]$ iđêan $(2, x)$ không phải iđêan chính.
- Trên một UFD $R$ với trường các thương $K$, nội dung của $f$ là một ước chung lớn nhất của các hệ số của nó, và $f$ là nguyên bản khi nội dung của nó khả nghịch (@def:pring-content, @def:pring-primitive). Mọi $f$ khác không trong $R[x]$ bằng nội dung của nó nhân với một đa thức nguyên bản, và mọi $h$ khác không trong $K[x]$ bằng một phần tử của $K$ nhân với một đa thức nguyên bản, duy nhất sai khác các phần tử khả nghịch của $R$.
- Bổ đề Gauss: tích của các đa thức nguyên bản là nguyên bản (@thm:pring-gauss-lemma). Chứng minh rút gọn modulo một phần tử nguyên tố $p$, ở đó $(R/(p))[x]$ là một miền nguyên. Vậy $\operatorname{cont}(fg) \sim \operatorname{cont}(f) \operatorname{cont}(g)$, và một đa thức nguyên bản bất khả quy trên $R$ khi và chỉ khi nó bất khả quy trên $K$ (@prop:pring-irreducible-over-fraction-field).
- Nếu $R$ là một UFD, thì $R[x]$ cũng vậy (@thm:pring-ufd). Các phần tử bất khả quy của nó là các hằng số bất khả quy của $R$ và các đa thức nguyên bản bất khả quy trên $K$. Vậy $\mathbb{Z}[x]$, $\mathbb{Z}[x_1, \dots, x_n]$ và $F[x_1, \dots, x_n]$ là các UFD, và $\mathbb{Z}[x]$ và $F[x, y]$ là các UFD không phải PID (@cor:pring-z-ufd).
- Một nghiệm tối giản $a/b$ của $f \in R[x]$ có $a \mid a_0$ và $b \mid a_n$, và các nghiệm trong $K$ của một $f$ monic thuộc $R$ (@cor:pring-rational-roots). Trên $\mathbb{Z}$ điều này cho một phép tìm kiếm hữu hạn mọi nghiệm hữu tỉ (@alg:pring-rational-roots).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R[x]$ | các đa thức theo $x$ với hệ số trong một vành giao hoán $R$ | @sec:pring-polynomials |
| $\deg(f)$ | bậc của một đa thức khác không $f$ | @sec:pring-polynomials |
| $\overline{f}$ | rút gọn của $f$ modulo một số nguyên tố, từng hệ số một | @sec:pring-polynomials |
| $R[x, y]$, $R[x_1, \dots, x_n]$ | các đa thức nhiều biến với hệ số trong $R$ | @sec:pring-several |
| $\operatorname{cont}(f)$ | nội dung của $f$, một ước chung lớn nhất của các hệ số của nó | @sec:pring-content |
