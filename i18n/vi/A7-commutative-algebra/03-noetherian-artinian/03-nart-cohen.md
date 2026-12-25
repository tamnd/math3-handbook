---
title: "Định lý Cohen"
source: content/A7-commutative-algebra/03-noetherian-artinian/03-nart-cohen.md
source_hash: "f23ee8b7"
translator: agent
reviewed_by: ""
---

Để chứng minh một vành là Noether, ta phải tìm hữu hạn phần tử sinh cho mọi iđêan. Cohen chứng minh rằng chỉ cần xét các iđêan nguyên tố [@cohen1950]. Ý tưởng là xét một iđêan lớn nhất có thể trong số các iđêan xấu, và chứng minh rằng nó phải là nguyên tố.

::: theorem thm:nart-cohen (Định lý Cohen)
Một vành $A$ là Noether đúng khi mọi iđêan nguyên tố của $A$ đều hữu hạn sinh.
:::

::: proof
Một chiều đúng theo định nghĩa. Với chiều kia, giả sử $A$ không Noether, tức là tập $\Sigma$ các iđêan không hữu hạn sinh khác rỗng. Ta tìm một iđêan nguyên tố trong $\Sigma$ qua hai bước; chi tiết là @exr:nart-cohen.

Thứ nhất, $\Sigma$ có một phần tử tối đại. Cho $(I_j)$ là một xích trong $\Sigma$ và $I = \bigcup_j I_j$. Nếu $I$ có các phần tử sinh $c_1, \dots, c_m$, thì tất cả chúng nằm trong cùng một $I_j$, và khi đó $I_j = I$ sẽ hữu hạn sinh. Vậy $I \in \Sigma$, và bổ đề Zorn cho một phần tử tối đại $P$ của $\Sigma$.

Thứ hai, $P$ là nguyên tố. Nó là iđêan thực sự, vì $A = (1)$ hữu hạn sinh nên không nằm trong $\Sigma$. Giả sử $a, b \notin P$ và $ab \in P$. Iđêan $P + (a)$ lớn hơn $P$, nên nó có hữu hạn phần tử sinh, chẳng hạn $p_1, \dots, p_n \in P$ và $a$. Iđêan $(P : a) = \{ x \in A : xa \in P \}$ chứa $P$ và $b$, nên nó cũng có hữu hạn phần tử sinh. Khi đó
$$ P = (p_1, \dots, p_n) + a \, (P : a) , $$ {#eq:nart-cohen}
và vế phải có hữu hạn phần tử sinh, mâu thuẫn.
:::

::: lean thm:nart-cohen
:::

@fig:nart-cohen minh họa bước thứ nhất trong $k[x_1, x_2, \dots]$. Iđêan $J_1$ của các biến có chỉ số chẵn không hữu hạn sinh, và việc thêm lần lượt từng biến có chỉ số lẻ cho một xích tăng gồm các iđêan như vậy. Hợp của xích là $\mathfrak{m} = (x_1, x_2, \dots)$, iđêan này cũng không có tập phần tử sinh hữu hạn nào. Ở đây $\mathfrak{m}$ là tối đại trong số mọi iđêan thực sự, và nó là một iđêan nguyên tố không hữu hạn sinh, đúng như định lý dự báo.

::: figure fig:nart-cohen {fig=a7-nart-cohen width=0.95}
Một xích tăng gồm các iđêan không hữu hạn sinh của $k[x_1, x_2, \dots]$. Một chấm đặc nghĩa là biến tương ứng nằm trong iđêan của hàng chứa chấm đó. Hàng $J_1$ chứa các biến có chỉ số chẵn, và mỗi hàng sau thêm một biến có chỉ số lẻ. Hợp $\mathfrak{m}$ của xích chứa mọi biến.
:::

Hai bước ấy cũng áp dụng được cho iđêan chính. Hợp của một xích gồm các iđêan không chính thì không chính, theo lập luận trên với $m = 1$. Ở bước thứ hai cần sửa lại một chút.

::: proposition prop:nart-principal-primes (Iđêan nguyên tố chính)
Nếu mọi iđêan nguyên tố của $A$ đều là iđêan chính, thì mọi iđêan của $A$ đều là iđêan chính.
:::

::: proof
Giả sử ngược lại, và cho $P$ là tối đại trong số các iđêan không chính, theo bổ đề Zorn như trên. Khi đó $P \neq A$. Ta chứng minh $P$ là nguyên tố, điều này mâu thuẫn với giả thiết. Giả sử $a, b \notin P$ và $ab \in P$. Iđêan $P + (a)$ lớn hơn $P$, nên $P + (a) = (c)$. Đặt $J = (P : c)$. Viết $c = p + ra$ với $p \in P$; khi đó $bc = bp + rab \in P$, nên $J$ chứa $P$ và $b$. Vậy $J$ lớn hơn $P$ và $J = (d)$. Ta khẳng định $P = cJ$. Ở đây $cJ \subseteq P$ theo định nghĩa của $J$. Nếu $x \in P \subseteq (c)$, thì $x = yc$ với $yc \in P$, nên $y \in J$ và $x \in cJ$. Vậy $P = (cd)$ là iđêan chính, mâu thuẫn. Do đó $P$ là nguyên tố.
:::

::: lean prop:nart-principal-primes
:::

Vậy một miền nguyên trong đó mọi iđêan nguyên tố đều chính là một miền iđêan chính. Trong $k[x, y]$, phép thử thất bại tại iđêan nguyên tố $(x, y)$. Nếu $(x, y) = (f)$, thì $f$ chia hết $x$ và $y$, nên $f$ là phần tử khả nghịch, trong khi $(x, y)$ là iđêan thực sự.

::: check chk:nart-cohen
1. Trong chứng minh của @thm:nart-cohen, vì sao $(P : a)$ chứa $P$?
2. Chứng minh rằng iđêan $J_1 = (x_2, x_4, x_6, \dots)$ của $k[x_1, x_2, \dots]$ không hữu hạn sinh.
3. Tìm một iđêan nguyên tố của $\mathbb{Z}[x]$ không phải là iđêan chính.
:::
