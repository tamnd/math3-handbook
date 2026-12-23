---
title: "Tóm tắt"
source: content/T3-analytic-number-theory/08-siegel-walfisz/summary.md
source_hash: "59757b4b"
translator: agent
reviewed_by: ""
---

- Với $q \le e^{\sqrt{\log x}}$, hàm $\psi(x; q, a)$ bằng phần chia $\frac{x}{\varphi(q)}$ của nó, trừ đi số hạng của nhiều nhất một không điểm ngoại lệ, cộng với $O(x e^{-\kappa \sqrt{\log x}})$ (@thm:ansg-exceptional). Mọi hằng số ở đây đều tính được.
- Tích của bốn hàm L có các hệ số $b(n) \ge 0$ (@lem:ansg-four-factors). Một tích như vậy không thể nhỏ ở bên trái của $1$ nếu thặng dư của nó nhỏ (@lem:ansg-disc).
- Với mỗi $\varepsilon > 0$, ta có $L(1, \chi) \ge C(\varepsilon) q^{-\varepsilon}$ (@thm:ansg-siegel). Vậy các không điểm thực thỏa mãn $\beta \le 1 - C(\varepsilon) q^{-\varepsilon}$ (@cor:ansg-zero).
- Với $\varepsilon < \frac12$, chứng minh không cho một con số $C(\varepsilon)$ nào (@def:ansg-ineffective). Nếu chấp nhận một ngoại lệ có thể có, ta có một cận tường minh (@thm:ansg-tatuzawa).
- Với $q \le (\log x)^A$, mọi lớp được các phần bằng nhau với sai số $O_A(x e^{-\kappa \sqrt{\log x}})$ (@thm:ansg-siegel-walfisz). Các tổng của $\mu(n) \chi(n)$ có cùng cận đó (@cor:ansg-mobius).
- Số lớp $h(D)$ tăng nhanh hơn $|D|^{\frac12 - \varepsilon}$ (@cor:ansg-class-number), nhưng chỉ @thm:ansg-goldfeld-gross-zagier là hữu hiệu.
- Mọi $n$ lớn là tổng của một số nguyên tố và một số không có ước chính phương (@thm:ansg-prime-squarefree). Mỗi lớp nguyên tố cùng nhau với $q$ chứa một số nguyên tố không vượt quá $K(\varepsilon) \exp(q^\varepsilon)$ (@cor:ansg-least-prime).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa$ | hằng số trong số mũ của các số hạng sai số | @sec:ansg-exceptional-term |
| $\beta_1$, $\chi_1$ | một không điểm ngoại lệ và đặc trưng của nó | @sec:ansg-exceptional-term |
| $F(s)$, $b(n)$ | tích của bốn chuỗi và các hệ số của nó | @sec:ansg-siegel |
| $\lambda$ | thặng dư của một tích như vậy tại 1 | @sec:ansg-siegel |
| $C(\varepsilon)$ | hằng số của định lý Siegel, không hữu hiệu | @sec:ansg-siegel |
| $h(D)$ | số lớp | @sec:ansg-class-number |
| $R(n)$, $S(n)$ | số cách biểu diễn và thừa số của nó | @sec:ansg-applications |
