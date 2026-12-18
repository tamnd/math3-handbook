---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/09-classical-iteration/summary.md
source_hash: "ebaf04b8"
translator: agent
reviewed_by: ""
---

- Một ma trận Z là một ma trận M (@def:cit-m-matrix) đúng khi $A^{-1} \ge 0$, và đúng khi $Ax > 0$ với một $x > 0$ nào đó (@thm:cit-m-matrix). Ma trận 5 điểm là một ma trận như vậy, với nghịch đảo dương (@prop:cit-five-point-m).
- Một phép tách chính quy (@def:cit-regular-splitting) hội tụ đúng khi $A^{-1} \ge 0$, với $\rho(G) = \tau/(1 + \tau)$ (@thm:cit-regular-splitting). Một $N$ nhỏ hơn cho một bán kính nhỏ hơn (@prop:cit-comparison).
- Với một ma trận Z có đường chéo dương, Jacobi hội tụ đúng khi Gauss-Seidel hội tụ, và Gauss-Seidel ít nhất nhanh bằng Jacobi (@thm:cit-stein-rosenberg).
- Với một ma trận sắp thứ tự nhất quán (@def:cit-consistently-ordered), các trị riêng của SOR và của Jacobi thỏa $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ (@thm:cit-young). Vậy $\rho(G_{GS}) = \rho_J^{2}$, và $\omega_{\mathrm{opt}} = 2/(1 + \sqrt{1 - \rho_J^{2}})$ cho $\rho = \omega_{\mathrm{opt}} - 1$ (@thm:cit-best-omega). Thứ tự đỏ đen là thứ tự nhất quán với mọi ma trận có tính chất A và đường chéo khác không (@prop:cit-red-black).
- Phép lặp Richardson với bước tốt nhất có tốc độ $(\kappa - 1)/(\kappa + 1)$ (@prop:cit-richardson-optimal). Phép lặp Chebyshev (@def:cit-chebyshev-iteration) dùng đa thức Chebyshev đã dời và có tốc độ $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ (@thm:cit-chebyshev-semi).
- SSOR là một phép tách đối xứng với các trị riêng của $M^{-1} A$ trong $(0, 1]$ (@prop:cit-ssor-split), nên tăng tốc Chebyshev áp dụng được. Các phương pháp theo dòng có khoảng cách gấp đôi các phương pháp điểm. Các phương pháp cổ điển để lại một sai số trơn, và phương pháp đa lưới loại bỏ nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_J$ | ma trận lặp Jacobi $D^{-1}(L + U)$ với $A = D - L - U$ | @sec:cit-opening |
| $G_{GS}$ | ma trận lặp Gauss-Seidel $(D - L)^{-1} U$ | @sec:cit-opening |
| $G_\omega$ | ma trận lặp SOR với tham số $\omega$ | @sec:cit-opening |
| $\rho_J$ | bán kính phổ của $G_J$ | @sec:cit-opening |
| $B \ge C$, $x > 0$ | thứ tự theo từng phần tử của ma trận và vectơ | @sec:cit-m-matrices |
| $J(\alpha)$ | ma trận $\alpha D^{-1} L + \alpha^{-1} D^{-1} U$ | @sec:cit-young |
| $\omega_{\mathrm{opt}}$ | tham số SOR tốt nhất | @sec:cit-young |
