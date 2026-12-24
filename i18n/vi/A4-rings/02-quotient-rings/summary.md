---
title: Tóm tắt
source: content/A4-rings/02-quotient-rings/summary.md
source_hash: "bfd084d7"
translator: agent
reviewed_by: ""
---

- Với một iđêan $I$ của $R$, các lớp kề $a + I$ tạo thành vành thương $R/I$, với $(a + I) + (b + I) = (a + b) + I$ và $(a + I)(b + I) = ab + I$ (@def:rquo-quotient-ring). Tích được xác định tốt khi và chỉ khi $I$ là một iđêan hai phía (@prop:rquo-well-defined). Ánh xạ thương $R \to R/I$ là toàn ánh với hạt nhân $I$, nên các iđêan chính là các hạt nhân.
- Định lý đẳng cấu thứ nhất: $R/\ker\varphi \cong \varphi(R)$ (@thm:rquo-first-isomorphism). Vậy $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, $F[x]/(x - a) \cong F$, $\mathbb{Z}[x]/(x^2 - 2) \cong \mathbb{Z}[\sqrt 2]$ và $\mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5$.
- Các iđêan của $R/I$ tương ứng với các iđêan của $R$ chứa $I$ (@thm:rquo-correspondence). Định lý thứ ba: $(R/I)/(J/I) \cong R/J$. Định lý thứ hai: $S/(S \cap I) \cong (S + I)/I$ với một vành con $S$.
- Trong một vành giao hoán, $P$ là nguyên tố khi và chỉ khi $R/P$ là một miền nguyên, và $M$ là tối đại khi và chỉ khi $R/M$ là một trường (@thm:rquo-prime-maximal). Iđêan tối đại là nguyên tố. Các iđêan nguyên tố của $\mathbb{Z}$ là $(0)$ và các $(p)$. Trong $\mathbb{Z}[x]$, $(x)$ là nguyên tố nhưng không tối đại, và $(2, x)$ là tối đại.
- Mọi iđêan thực sự đều nằm trong một iđêan tối đại, theo bổ đề Zorn (@prop:rquo-maximal-exists). Vành cần có $1$ để điều này đúng. Các iđêan tối đại của $C[0, 1]$ là các iđêan $M_c$ gồm các hàm triệt tiêu tại một điểm.
- Với $f$ bậc $n$ trên một trường $F$, thương $F[x]/(f)$ là một trường khi và chỉ khi $f$ bất khả quy. Khi đó nó chứa $F$, lớp $\alpha$ của $x$ là một nghiệm của $f$, và $1, \alpha, \dots, \alpha^{n-1}$ là một cơ sở (@thm:rquo-adjoin-root). Điều này cho $\mathbb{Q}(\sqrt 2)$, $\mathbb{F}_4$, $\mathbb{F}_8$ và $\mathbb{F}_9$. Nghịch đảo có được từ thuật toán Euclid mở rộng (@alg:rquo-quotient-field).
- Không gian thương, nhóm thương và vành thương là một phép dựng duy nhất, với cùng các định lý đẳng cấu. Với một toán tử $T$, $F[T] \cong F[x]/(m_T)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R/I$ | vành thương của một vành $R$ theo một iđêan $I$ | @sec:rquo-quotients |
| $a + I$ | lớp của $a$ trong $R/I$, lớp kề của iđêan $I$ chứa $a$ | @sec:rquo-quotients |
