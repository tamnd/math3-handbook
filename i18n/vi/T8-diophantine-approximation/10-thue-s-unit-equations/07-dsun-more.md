---
title: "Nhiều số hạng hơn"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/07-dsun-more.md
source_hash: "4b137d44"
translator: agent
reviewed_by: ""
---

Với $n \geq 3$, phương trình $x_1 + \dots + x_n = 1$ có thể có vô hạn nghiệm vì một lý do tầm thường: $x + (-x) + 1 = 1$ với mọi phần tử $S$-khả nghịch $x$. Vậy ta loại các tổng có một phần bằng không.

::: definition def:dsun-nondegenerate (Nghiệm không suy biến)
Một nghiệm $(x_1, \dots, x_n)$ của $a_1x_1 + \dots + a_nx_n = 1$ trong các phần tử $S$-khả nghịch là một **nghiệm không suy biến** (nondegenerate solution) nếu $\sum_{i\in I}a_ix_i \neq 0$ với mọi tập khác rỗng $I \subseteq \{1, \dots, n\}$.
:::

::: theorem thm:dsun-many (Tổng các phần tử S-khả nghịch) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Giả sử @thm:dsub-p-adic. Cho $K$ là một trường số, $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $\mathcal{O}_K$, $n \geq 1$ và $a_1, \dots, a_n \in K^\times$. Khi đó $a_1x_1 + \dots + a_nx_n = 1$ chỉ có hữu hạn nghiệm không suy biến trong các phần tử $S$-khả nghịch của $K$.
:::

Kế hoạch chứng minh: tại mỗi chỗ, ta thay số hạng lớn nhất bằng tổng, tức là $1$. Điều này làm một tích các dạng tuyến tính trở nên nhỏ, và định lý không gian con cho một hệ thức tuyến tính, nhờ đó bớt đi một biến.

::: proof
Ta dùng quy nạp theo $n$, đồng thời cho mọi $S$ và mọi $a_i$. Với $n = 1$ có nhiều nhất một nghiệm. Cho $n \geq 2$. Ta có thể mở rộng $S$ cho đến khi mọi $a_i$ là phần tử $S$-khả nghịch, rồi thay $a_ix_i$ bằng $x_i$. Vậy giả sử mọi $a_i = 1$.

*Một hệ thức.* Cho $x = (x_1, \dots, x_n)$ là một nghiệm. Với mỗi $v \in M_S$, chọn một chỉ số $i(v)$ với $\lvert x_{i(v)}\rvert_v = \max_i\lvert x_i\rvert_v$. Có hữu hạn hàm $v \mapsto i(v)$, nên ta cố định một hàm. Lấy các dạng $L_{iv} = X_i$ với $i \neq i(v)$ và $L_{i(v)v} = X_1 + \dots + X_n$. Chúng độc lập tuyến tính với mỗi $v$, và dạng cuối có giá trị $1$ tại $x$. Theo công thức tích, $\prod_{v\in M_S}\lvert x_i\rvert_v = 1$ với mỗi $i$, và do đó
$$ \prod_{v\in M_S}\prod_{i=1}^n\lvert L_{iv}(x)\rvert_v = \prod_{v\in M_S}\frac{1}{\max_i\lvert x_i\rvert_v} = H(x)^{-1} , $$
vì $\lvert x_i\rvert_v = 1$ ngoài $M_S$. Một cận cho $H(x)$ chặn các độ cao của mọi $x_i/x_1$, nên theo @thm:dbak-northcott nó để lại hữu hạn điểm $(x_1 : \dots : x_n)$, và khi đó tổng $1$ xác định $x$. Do đó $H(x) > 1$ với mọi nghiệm, trừ hữu hạn nghiệm. Với các nghiệm này, $H(x)^{-1} < H(x)^{-1/2}$, và @thm:dsub-p-adic với $n \geq 2$ và $\delta = \frac12$ áp dụng được. Vậy mọi nghiệm, trừ hữu hạn nghiệm, nằm trong hữu hạn không gian con thực sự của $K^n$.

*Một biến nhận hữu hạn giá trị.* Xét các nghiệm với một hệ thức cố định $\sum_{i\in J}c_ix_i = 0$, mọi $c_i \neq 0$ và $J \neq \emptyset$. Chọn $k \in J$ và khử $x_k$. Điều này cho $\sum_{i\neq k}b_ix_i = 1$ với các $b_i \in K$ cố định. Với mỗi nghiệm, bỏ khỏi tổng này các số hạng có $b_i = 0$, rồi bỏ một tập lớn nhất các số hạng có tổng $0$. Phần còn lại là một nghiệm không suy biến của một phương trình có tập chỉ số $I \neq \emptyset$ và có nhiều nhất $n - 1$ số hạng. Có hữu hạn tập $I$, và theo quy nạp có hữu hạn giá trị của $(x_i)_{i\in I}$. Vậy với mỗi nghiệm trong số này, một tọa độ $x_j$ nào đó nằm trong một tập hữu hạn $\Phi$.

*Kết thúc.* Cố định $j$ và giá trị $x_j = \varphi \in \Phi$. Tổng các số hạng khác là $1 - \varphi$, và nó khác $0$ vì nghiệm không suy biến. Vậy $\sum_{i\neq j}\frac{1}{1-\varphi}x_i = 1$ là một nghiệm không suy biến với $n - 1$ số hạng, và theo quy nạp chỉ có hữu hạn nghiệm như vậy.
:::

Định lý này không hữu hiệu với $n \geq 3$, vì định lý không gian con không hữu hiệu. Số các nghiệm không suy biến có một cận chỉ phụ thuộc vào $n$ và hạng của nhóm [@evertseschlickeweischmidt2002].

*Các tổng riêng bằng không.* Mọi nghiệm của $x_1 + \dots + x_n = 1$ tách thành một phần không suy biến có tổng $1$ và các khối tối tiểu có tổng $0$. Trong một khối, thương của các số hạng nhận hữu hạn giá trị, cũng theo định lý này. Vậy các nghiệm nằm trong hữu hạn họ, mỗi họ có một phần tử $S$-khả nghịch tự do cho mỗi khối.

## Số không của các dãy truy hồi

::: corollary cor:dsun-recurrence (Số không của một dãy truy hồi tuyến tính) {lean="none: rests on the p-adic subspace theorem, which is not in Mathlib"}
Giả sử @thm:dsub-p-adic. Cho $u_m = c_1\alpha_1^m + \dots + c_k\alpha_k^m$ với $m \geq 0$, trong đó $k \geq 1$, các $c_i$ là số đại số khác không, và các $\alpha_i$ là số đại số khác không sao cho không thương $\alpha_i/\alpha_j$ nào với $i \neq j$ là một căn của đơn vị. Khi đó $u_m = 0$ chỉ với hữu hạn $m$.
:::

::: proof
Với $k = 1$, số $u_m = c_1\alpha_1^m$ không bao giờ là $0$. Cho $k \geq 2$, và cho $K$ chứa mọi $c_i$ và $\alpha_i$. Chọn $S$ sao cho tất cả chúng là phần tử $S$-khả nghịch. Nếu $u_m = 0$ thì $\sum_{i<k}(-c_i/c_k)(\alpha_i/\alpha_k)^m = 1$. Bỏ đi một tập lớn nhất các số hạng có tổng $0$. Theo @thm:dsun-many, các lũy thừa $(\alpha_i/\alpha_k)^m$ của các số hạng còn lại nhận hữu hạn giá trị. Có ít nhất một số hạng còn lại, và vì $\alpha_i/\alpha_k$ không phải là một căn của đơn vị, mỗi giá trị xuất hiện với nhiều nhất một $m$.
:::

Một dãy truy hồi $u_{m+k} = s_1u_{m+k-1} + \dots + s_ku_m$ với $s_k \neq 0$, có đa thức đặc trưng chỉ gồm các nghiệm đơn, có dạng này sau khi ta bỏ các nghiệm có $c_i = 0$ (@prop:eig-recurrence). Với $u_{m+2} = u_{m+1} - 2u_m$, $u_0 = 0$ và $u_1 = 1$, có hữu hạn số không, vì thương $\frac{1 + \sqrt{-7}}{1 - \sqrt{-7}} = \frac{-3 + \sqrt{-7}}{4}$ của các nghiệm không phải là một số nguyên đại số. Giả thiết về các thương là cần thiết: $1^m + (-1)^m$ là $0$ với mọi $m$ lẻ. Theo định lý Skolem-Mahler-Lech, các số không của một dãy truy hồi tuyến tính luôn tạo thành một tập hữu hạn cùng với hữu hạn cấp số cộng. Skolem chứng minh điều này trên $\mathbb{Q}$ bằng các chuỗi $p$-adic [@skolem1934].

::: check chk:dsun-more
1. Bộ số $(2, -1, 3, -3)$ có phải là một nghiệm không suy biến của $x_1 + x_2 + x_3 + x_4 = 1$ không?
2. Với $n = 3$, chứng minh của @thm:dsun-many dùng những dạng tọa độ nào tại một chỗ $v$ có $i(v) = 1$?
3. Các số Fibonacci có $\alpha_1/\alpha_2 = -\frac{3 + \sqrt5}{2}$. Vì sao đây không phải là một căn của đơn vị?
:::
