---
title: "Một đồng nhất thức của các ma trận 2 × 2"
source: content/A18-noncommutative-rings/08-polynomial-identities/01-plyi-opening.md
source_hash: "182b1fd5"
translator: agent
reviewed_by: ""
---

Các ma trận không giao hoán, nhưng các ma trận $2 \times 2$ tuân theo một luật với ba chữ cái. Ta tìm luật này bằng một phép tính với vết và định thức.

## Một phép tính

Lấy hai ma trận của @fig:plyi-opening,
$$ a = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix} , \qquad b = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Các tích là
$$ ab = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix} , \qquad ba = \begin{pmatrix} 3 & 4 \\ 1 & 2 \end{pmatrix} , \qquad c = ab - ba = \begin{pmatrix} -1 & -3 \\ 3 & 1 \end{pmatrix} . $$
Ma trận $c$ có vết $0$ và định thức $(-1) \cdot 1 - (-3) \cdot 3 = 8$. Bình phương của $c$ là
$$ c^2 = \begin{pmatrix} 1 - 9 & 3 - 3 \\ -3 + 3 & -9 + 1 \end{pmatrix} = -8 I . $$
Vậy $c^2$ là một ma trận vô hướng, và $c^2$ giao hoán với mọi ma trận $2 \times 2$. Đây không phải là một sự tình cờ.

## Mọi hoán tử đều có bình phương vô hướng

Cho $C$ là một vành giao hoán và cho
$$ c = \begin{pmatrix} p & q \\ r & s \end{pmatrix} \in M_2(C) . $$
Khi đó
$$ c^2 = \begin{pmatrix} p^2 + qr & q(p + s) \\ r(p + s) & s^2 + qr \end{pmatrix} , $$
và
$$ (p + s) c = \begin{pmatrix} p^2 + ps & q(p + s) \\ r(p + s) & ps + s^2 \end{pmatrix} . $$
Hiệu của hai ma trận này là $(qr - ps) I$, nên
$$ c^2 - \operatorname{Tr}(c) \, c + \det(c) \, I = 0 . $$ {#eq:plyi-two-by-two}
Đây là định lý Cayley-Hamilton với $n = 2$ (A6, @thm:talg-cayley-hamilton). Với $a, b \in M_2(C)$, vết của $ab$ và vết của $ba$ bằng nhau, vì cả hai đều bằng $\sum_{i,j} a_{ij} b_{ji}$. Vậy $c = ab - ba$ có vết $0$, và @eq:plyi-two-by-two cho $c^2 = -\det(c) \, I$. Một ma trận vô hướng giao hoán với mọi ma trận, nên
$$ (ab - ba)^2 e - e (ab - ba)^2 = 0 \qquad (a, b, e \in M_2(C)) . $$ {#eq:plyi-wagner}

Vế trái là một đa thức với hệ số nguyên theo ba chữ cái không giao hoán. @eq:plyi-wagner nói rằng giá trị của đa thức này bằng $0$ với mọi cách chọn ba ma trận. Một đa thức như vậy là một đồng nhất thức đa thức của $M_2(C)$.

## Các câu hỏi

Mọi vành giao hoán cũng thỏa @eq:plyi-wagner, vì trong vành đó $ab - ba = 0$. Đa thức của @eq:plyi-wagner có bậc $5$. @sec:plyi-amitsur-levitzki tìm một đồng nhất thức bậc $4$ của $M_2(C)$, và @sec:plyi-lower-bound chỉ ra rằng $M_2(k)$ không có đồng nhất thức bậc $3$ nào trên một trường $k$. Đồng nhất thức @eq:plyi-wagner không đúng cho các ma trận $3 \times 3$ (@chk:plyi-opening). Vậy kích thước của một vành ma trận chi phối bậc của các đồng nhất thức của vành đó.

Điều này dẫn đến ba câu hỏi. Những đại số nào thỏa một đồng nhất thức đa thức? Một đồng nhất thức hạn chế cấu trúc của một vành như thế nào? Khi mọi phần tử thỏa một phương trình đa thức trên trường, thì một đồng nhất thức có buộc đại số phải có chiều hữu hạn không? Các câu trả lời là định lý Kaplansky trong @sec:plyi-kaplansky, và các định lý Shirshov và Kurosh trong @sec:plyi-shirshov và @sec:plyi-kurosh.

Như trong A6, ta viết $E_{ij}$ cho ma trận đơn vị cơ sở có $1$ ở vị trí $(i, j)$ và $0$ ở các vị trí khác. Quy tắc $E_{ij} E_{lm} = \delta_{jl} E_{im}$ cho mọi tích của các ma trận này.

::: check chk:plyi-opening

1. Tính $c = ab - ba$ và $c^2$ với $a = E_{12}$ và $b = E_{21}$ trong $M_2(\mathbb{Q})$.
2. Trong $M_3(\mathbb{Q})$, lấy $a = E_{12}$, $b = E_{21}$ và $e = E_{13}$. Chỉ ra rằng @eq:plyi-wagner không đúng.
3. Cho $a \in M_2(C)$ có vết $0$. Chỉ ra rằng $a^2$ là một ma trận vô hướng.
:::
