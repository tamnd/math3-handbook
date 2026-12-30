---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/summary.md
source_hash: "af66e59c"
translator: agent
reviewed_by: ""
---

- Một iđêan nguyên tố của một vành $R$ là một iđêan $P \neq R$ sao cho $IJ \subseteq P$ chỉ xảy ra khi $I \subseteq P$ hoặc $J \subseteq P$. Một cách tương đương, $aRb \subseteq P$ kéo theo $a \in P$ hoặc $b \in P$ (@prop:prsr-elements). Với các vành giao hoán, đây là định nghĩa cũ.
- Các miền, các vành đơn và các vành $M_n(R)$ với $R$ nguyên tố là các vành nguyên tố (@prop:prsr-first-examples). Các iđêan nguyên tố của $M_n(\mathbb{Z})$ là $0$ và các $M_n(p\mathbb{Z})$, và vành tam giác với hệ số trong $\mathbb{Z}$ có hai bản sao của các iđêan nguyên tố của $\mathbb{Z}$.
- Một m-hệ là một tập $S$ sao cho $aRb$ giao với $S$ với mọi $a, b \in S$. Một iđêan tránh một m-hệ khác rỗng thì nằm trong một iđêan nguyên tố tránh m-hệ đó (@lem:prsr-avoid).
- Căn nguyên tố $\operatorname{Nil}_*(R)$ là giao của các iđêan nguyên tố. Nó là nil, nó là iđêan nhỏ nhất có vành thương nửa nguyên tố, và $R$ là nửa nguyên tố khi và chỉ khi $R$ không có iđêan lũy linh khác không nào (@thm:prsr-prime-radical, @prop:prsr-semiprime).
- Một vành Noether trái có hữu hạn iđêan nguyên tố tối tiểu, một tích nào đó của chúng bằng $0$, và căn nguyên tố của nó lũy linh (@thm:prsr-minimal-primes).
- Levitzki: trong một vành Noether trái, mọi iđêan một phía nil đều lũy linh (@thm:prsr-levitzki). Chứng minh của Utumi lấy $b \neq 0$ có $\ell(b)$ tối đại trong một iđêan phải nil và chỉ ra rằng $bRb = 0$ (@lem:prsr-utumi).
- $\operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R)$. Với các vành Artin trái, ba căn này bằng nhau (@prop:prsr-artinian). Vành các từ của @ex:prsr-ruler và vành $\mathbb{Z}_{(p)}$ làm cho hai bước là bao hàm thực sự.
- $\operatorname{Nil}_*(M_n(R)) = M_n(\operatorname{Nil}_*(R))$ và $\operatorname{Nil}_*(R[t]) = \operatorname{Nil}_*(R)[t]$, và $R[t]$ là nguyên tố khi $R$ là nguyên tố (@prop:prsr-matrices, @prop:prsr-polynomials).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Nil}_*(R)$ | căn nguyên tố, giao của các iđêan nguyên tố của $R$ | @sec:prsr-prime-radical |
| $\ell(X)$ | linh hóa tử trái của một tập con $X$ của $R$, tập các $r$ có $rx = 0$ với mọi $x \in X$ | @sec:prsr-levitzki |
| $\operatorname{Nil}^*(R)$ | căn nil trên, tổng của các iđêan nil của $R$ | @sec:prsr-artinian |
