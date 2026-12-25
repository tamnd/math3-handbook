---
title: "Tóm tắt"
source: content/A7-commutative-algebra/01-prime-spectrum/summary.md
source_hash: "02d8504b"
translator: agent
reviewed_by: ""
---

- Phổ nguyên tố $\operatorname{Spec} A$ là tập các iđêan nguyên tố của $A$ (@def:prsp-spectrum). Một phần tử $f$ có một giá trị tại mỗi điểm $\mathfrak{p}$, đó là lớp của nó trong $A/\mathfrak{p}$.
- Căn lũy linh là giao của mọi iđêan nguyên tố (@thm:prsp-nilradical), nên $f$ triệt tiêu tại mọi điểm đúng khi nó lũy linh. Căn của $I$ là giao của các iđêan nguyên tố chứa $I$ (@cor:prsp-radical-primes).
- Các tập $V(I)$ là các tập đóng của tôpô Zariski (@def:prsp-zariski). Các tập mở cơ bản $D(f)$ tạo thành một cơ sở. Phổ là tựa compact (@prop:prsp-quasi-compact), và một đồng cấu vành cho một ánh xạ liên tục theo chiều ngược lại (@prop:prsp-functorial).
- Các ánh xạ $V$ và $I$ là các song ánh ngược nhau giữa các iđêan căn và các tập đóng (@thm:prsp-correspondence). Bao đóng của một điểm $\mathfrak{p}$ là $V(\mathfrak{p})$, nên các điểm đóng là các iđêan tối đại.
- Các phần tử lũy đẳng của $A$ ứng với các tập vừa mở vừa đóng của $\operatorname{Spec} A$ (@prop:prsp-idempotents).
- Các tập đóng bất khả quy là các tập $V(\mathfrak{p})$, mỗi tập có điểm tổng quát duy nhất $\mathfrak{p}$ (@thm:prsp-irreducible). Các thành phần bất khả quy là các tập $V(\mathfrak{p})$ với các iđêan nguyên tố tối tiểu $\mathfrak{p}$ (@cor:prsp-minimal-components).
- Phổ của một vành Noether là một không gian Noether (@prop:prsp-noetherian-space). Một không gian Noether có hữu hạn thành phần bất khả quy (@thm:prsp-components), nên một vành Noether có hữu hạn iđêan nguyên tố tối tiểu.
- Chiều Krull là cận trên đúng của độ dài các xích iđêan nguyên tố (@def:prsp-krull-dimension). Một trường có số chiều $0$, $\mathbb{Z}$ và $k[x]$ có số chiều $1$, và $\mathbb{Z}[x]$ có số chiều $2$ (@prop:prsp-dim-zx). Ngoài ra $\operatorname{ht}(\mathfrak{p}) + \dim A/\mathfrak{p} \le \dim A$ (@prop:prsp-height-dim).
- Một phổ là tựa compact và $T_0$, và nó là $T_1$ đúng khi mọi iđêan nguyên tố đều tối đại. Định lý Hochster mô tả các không gian là phổ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Spec} A$ | phổ nguyên tố của một vành $A$ | @sec:prsp-opening |
| $\operatorname{nil}(A)$ | căn lũy linh của $A$ | @sec:prsp-radical |
| $\operatorname{rad}(I)$ | căn của một iđêan $I$ | @sec:prsp-radical |
| $V(I)$ | các iđêan nguyên tố chứa $I$, một tập đóng | @sec:prsp-zariski |
| $D(f)$ | các iđêan nguyên tố không chứa $f$, một tập mở cơ bản | @sec:prsp-zariski |
| $I(Y)$ | giao của các iđêan nguyên tố trong một tập $Y$ | @sec:prsp-correspondence |
| $\overline{Y}$ | bao đóng của một tập điểm $Y$ | @sec:prsp-correspondence |
| $\dim A$ | chiều Krull của $A$ | @sec:prsp-dimension |
| $\operatorname{ht}(\mathfrak{p})$ | độ cao của một iđêan nguyên tố | @sec:prsp-dimension |
