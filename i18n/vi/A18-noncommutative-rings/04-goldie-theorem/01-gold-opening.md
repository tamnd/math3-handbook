---
title: "Ma trận trên các số nguyên bên trong ma trận trên các số hữu tỉ"
source: content/A18-noncommutative-rings/04-goldie-theorem/01-gold-opening.md
source_hash: "65d0ca1c"
translator: agent
reviewed_by: ""
---

Vành $M_2(\mathbb{Z})$ không Artin, nhưng nó nằm trong vành đơn Artin $M_2(\mathbb{Q})$, và mỗi ma trận trên $\mathbb{Q}$ là một thương có tử số là một ma trận trên $\mathbb{Z}$. Chương này hỏi những vành nào cư xử theo cách đó.

## Quy ước của chương này

Như trong cả cuốn sách, một vành có phần tử đơn vị $1$, một đồng cấu vành giữ nguyên phần tử đó, và “môđun” nghĩa là môđun trái. Một iđêan trái của $R$ là một môđun con của $R$ khi xem $R$ là môđun trái trên chính nó: một nhóm con cộng $L$ với $RL \subseteq L$. Một iđêan phải là một nhóm con cộng $L$ với $LR \subseteq L$, và một iđêan là một iđêan hai phía. Một tính chất có phía mang phía của nó trong tên. Vậy “$R$ là Goldie trái” là một tính chất của $R$ khi xem $R$ là môđun trái trên chính nó.

Với một tập con $X$ của một vành $R$, ta viết
$$ \begin{aligned} \ell(X) &= \{ r \in R : rx = 0 \text{ với mọi } x \in X \} , \\ r(X) &= \{ r \in R : xr = 0 \text{ với mọi } x \in X \} , \end{aligned} $$ {#eq:gold-annihilators}
và $\ell(a) = \ell(\{a\})$, $r(a) = r(\{a\})$ với $a \in R$. Nếu $rx = 0$ với mọi $x \in X$, thì $(sr)x = s(rx) = 0$, nên $\ell(X)$ là một iđêan trái. Tương tự, $r(X)$ là một iđêan phải. Một phần tử $c \in R$ là *chính quy* khi $\ell(c) = 0$ và $r(c) = 0$, tức là khi $c$ không là ước của không ở phía nào. Tích của hai phần tử chính quy là chính quy: nếu $x c d = 0$, thì $x c = 0$, rồi $x = 0$, và phía bên phải cũng vậy.

Môđun không có vài vai trò đặc biệt. Môđun con duy nhất của nó là $0$, và môđun con này được xem là cốt yếu trong nó (@def:gold-essential). Môđun không không phải là môđun đều (@def:gold-uniform), và chiều đều của nó bằng $0$. Vành không là nửa nguyên tố, nhưng vành các thương của nó là vành không, và cuốn sách này không gọi vành không là nửa đơn. Vì vậy, từ @sec:gold-regular trở đi, các định lý giả thiết $R \neq 0$.

## Các ma trận chính quy khả nghịch trên các số hữu tỉ

Cho $R = M_2(\mathbb{Z})$ và $Q = M_2(\mathbb{Q})$. Với một ma trận $A$ có các hàng $(a, b)$ và $(c, d)$, gọi $\operatorname{adj} A$ là ma trận có các hàng $(d, -b)$ và $(-c, a)$. Khi đó
$$ (\operatorname{adj} A) A = A (\operatorname{adj} A) = (\det A) I . $$ {#eq:gold-adjugate}

Ta khẳng định rằng $A \in R$ chính quy khi và chỉ khi $\det A \neq 0$. Nếu $\det A \neq 0$, thì $A$ có nghịch đảo $(\det A)^{-1} \operatorname{adj} A$ trong $Q$. Vậy $XA = 0$ cho $X = X A A^{-1} = 0$, và $AX = 0$ cho $X = 0$. Nếu $\det A = 0$ và $A \neq 0$, thì $\operatorname{adj} A$ là một ma trận khác không trên $\mathbb{Z}$ với $(\operatorname{adj} A) A = 0$, theo @eq:gold-adjugate, nên $\ell(A) \neq 0$. Nếu $A = 0$, thì $\ell(A) = R \neq 0$.

Bây giờ cho $B \in Q$, và cho $n \geq 1$ là một mẫu số chung của bốn phần tử của nó. Khi đó $nB \in R$, và
$$ B = (nI)^{-1} (nB) . $$
Vậy phép nhúng $R \to Q$ có ba tính chất của @def:oreq-left-fractions đối với tập $C$ các phần tử chính quy của $R$. Mỗi phần tử chính quy là một phần tử khả nghịch của $Q$, mỗi phần tử của $Q$ là một thương trái, và hạt nhân bằng $0$. Theo @thm:oreq-localization, $C$ là một tập mẫu số trái, và $Q$ là vành các thương trái của nó. Vành $Q$ là vành đơn và Artin trái theo A6, @thm:artw-wedderburn. Nhưng $R$ không Artin trái: các iđêan trái $M_2(2^k \mathbb{Z})$ với $k = 0, 1, 2, \ldots$ tạo thành một dây chuyền giảm mãi không dừng. @fig:gold-opening đặt hai phép nhúng cạnh nhau.

## Một vành nhỏ hơn có cùng các thương

Gọi $\Lambda$ là tập các ma trận trong $R$ có phần tử ở góc dưới bên trái là số chẵn. Phần tử ở góc dưới bên trái của tích hai ma trận như vậy là $2c a' + d \cdot 2c'$, một số chẵn, nên $\Lambda$ là một vành con. Với $B \in Q$ và $nB \in R$, ma trận $2nB$ thuộc $\Lambda$, và $B = (2nI)^{-1} (2nB)$. Ma trận phụ hợp của một ma trận trong $\Lambda$ thuộc $\Lambda$, nên lập luận ở trên chỉ ra rằng các phần tử chính quy của $\Lambda$ cũng là các ma trận có $\det \neq 0$. Do đó $M_2(\mathbb{Q})$ cũng là vành các thương trái của $\Lambda$. Hai vành khác nhau có thể có cùng một vành các thương.

## Câu hỏi

Những vành $R$ nào có một vành các thương trái nửa đơn, với tập mọi phần tử chính quy làm mẫu số? Chương 2 đã trả lời câu hỏi này cho các miền, với đích là một vành chia: câu trả lời là điều kiện Ore. Một vành nửa đơn có ước của không, và vành $R$ cũng có thể có ước của không. Định lý Goldie (@thm:gold-goldie) cho câu trả lời: $R$ phải là nửa nguyên tố, và $R$ phải thỏa hai điều kiện hữu hạn.

::: check chk:gold-opening

1. Viết ma trận có các hàng $(1/2, 2/3)$ và $(0, 1/4)$ thành $n^{-1} B$ với $B \in M_2(\mathbb{Z})$ và $n \geq 1$ nhỏ nhất.
2. Ma trận có các hàng $(2, 4)$ và $(1, 2)$ có chính quy trong $M_2(\mathbb{Z})$ không? Hãy cho một phần tử khác không của linh hóa tử trái của nó, hoặc chứng minh rằng không có phần tử nào như vậy.
3. Trong $M_2(\mathbb{Z})$, tìm $\ell(E_{11})$ và $r(E_{11})$, với $E_{11}$ là ma trận có $1$ ở hàng $1$, cột $1$ và có $0$ ở các vị trí khác.
:::
