---
title: Thương của không gian vectơ và của nhóm
source: content/A4-rings/02-quotient-rings/07-rquo-linear.md
source_hash: "bef1bed3"
translator: agent
reviewed_by: ""
---

## Thương của không gian vectơ và của nhóm {#sec:rquo-linear-link link=A2}

Mục này nối chương với các thương của A2 và A3, và phần còn lại của cuốn sách không phụ thuộc vào nó. A2, Chương 2 dựng [[quotient-space|không gian thương]] $V/W$ của một không gian vectơ theo một không gian con. A3, Chương 3 dựng nhóm thương $G/N$ của một nhóm theo một nhóm con chuẩn tắc. Chương này dựng [[quotient-ring|vành thương]] $R/I$ của một vành theo một iđêan. Cả ba là cùng một phép dựng.

Trong mỗi trường hợp các lớp là các lớp kề của một nhóm con, và cấu trúc thêm vào truyền xuống các lớp nhờ một tính chất của nhóm con. Với nhóm đó là tính chuẩn tắc (@prop:hom-quotient-group), với không gian vectơ đó là tính đóng với phép nhân vô hướng (@prop:quo-well-defined), và với vành đó là tính hấp thụ của iđêan (@prop:rquo-well-defined).

Khi đó các định lý khớp với nhau từng cái một. Mỗi chứng minh trong chương này áp dụng định lý cho nhóm vào $(R, +)$ và thêm một dòng về tích, cũng như mỗi chứng minh trong A2 thêm một dòng về vô hướng.

| A3, Chương 3 | A2, Chương 2 | Chương này |
| --- | --- | --- |
| @prop:hom-universal | @thm:quo-universal | @prop:rquo-universal |
| @thm:hom-first-isomorphism | @thm:quo-first-isomorphism | @thm:rquo-first-isomorphism |
| @thm:hom-second-isomorphism | @thm:quo-second-isomorphism | @prop:rquo-second-isomorphism |
| @thm:hom-third-isomorphism | @thm:quo-third-isomorphism | @prop:rquo-third-isomorphism |
| @thm:hom-correspondence | @thm:quo-correspondence | @thm:rquo-correspondence |

Các đối tượng con khác nhau ở một điểm. Trong một không gian vectơ mỗi không gian con là một hạt nhân. Trong một nhóm chỉ các nhóm con chuẩn tắc là hạt nhân. Trong một vành các hạt nhân là các iđêan, và một iđêan gần như không bao giờ là một vành con: một vành con chứa $1$, và một iđêan chứa $1$ là toàn bộ vành.

## Vành sinh bởi một toán tử

Cho $T$ là một toán tử tuyến tính trên một không gian vectơ hữu hạn chiều $V$ trên $F$. Phép lấy giá trị tại $T$, $p \mapsto p(T)$, là một đồng cấu vành từ $F[x]$ vào vành các toán tử trên $V$ (các [[polynomial-of-operator|đa thức của toán tử]] của A2). Ảnh của nó là vành $F[T]$ gồm mọi đa thức theo $T$. Hạt nhân của nó là tập các đa thức triệt tiêu $T$, tức là iđêan $(m_T)$ gồm các bội của đa thức tối tiểu, theo @thm:minp-minimal-polynomial. Vậy @thm:rquo-first-isomorphism cho
$$ F[T] \cong F[x]/(m_T) . $$
Theo @prop:rquo-irreducible-maximal, vành $F[T]$ là một trường khi và chỉ khi $m_T$ bất khả quy.

::: example ex:rquo-rotation (Một phép quay và một phép chiếu)
Cho $J$ là phép quay một phần tư vòng của $\mathbb{R}^2$. Khi đó $J^2 = -I$, và $m_J = x^2 + 1$. Vậy $\mathbb{R}[J] = \{aI + bJ\} \cong \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, và các ma trận $aI + bJ$ nhân với nhau như các số phức.

Cho $P$ là một phép chiếu của $\mathbb{R}^2$ lên một đường thẳng, nên $P^2 = P$ và $m_P = x^2 - x = x(x - 1)$. Đa thức này không bất khả quy, và $\mathbb{R}[P] \cong \mathbb{R}[x]/(x(x - 1))$ có ước của không: $P(P - I) = 0$ với $P \neq 0$ và $P \neq I$. Chương 7 chỉ ra rằng vành này là $\mathbb{R} \times \mathbb{R}$.
:::

::: check chk:rquo-linear
1. Cho $T$ là toán tử trên $\mathbb{Q}^2$ với $T(x, y) = (y, 2x)$. Tìm $m_T$, và xác định xem $\mathbb{Q}[T]$ có phải là một trường không.
2. Cho $T$ là một phép chiếu của $\mathbb{R}^3$ lên một mặt phẳng. $\mathbb{R}[T]$ có phải là một miền nguyên không?
:::
