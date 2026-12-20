---
title: Điều kiện dây chuyền tăng
source: content/A4-rings/11-noetherian-rings/01-noeth-acc.md
source_hash: "6e5e9d2e"
translator: agent
reviewed_by: ""
---

Trong chương này, các vành đều giao hoán và có $1$. Một môđun là một môđun trên một vành như vậy, như ở Chương 8.

## Ba điều kiện

Cho $M$ là một $R$-môđun. Một *dây chuyền tăng* các môđun con là một dãy $N_1 \subseteq N_2 \subseteq N_3 \subseteq \cdots$ các môđun con của $M$. Dây chuyền *dừng* khi có một $n$ với $N_m = N_n$ với mọi $m \geq n$. Với vành $R$ xem như môđun trên chính nó, các môđun con là các iđêan, nên một dây chuyền tăng các môđun con của $R$ là một dây chuyền tăng các iđêan.

::: definition def:noeth-acc (Điều kiện dây chuyền tăng)
Một $R$-môđun $M$ thỏa **điều kiện dây chuyền tăng** khi mọi dây chuyền tăng các môđun con của $M$ đều dừng. Một vành $R$ thỏa điều kiện này khi $R$ thỏa nó với tư cách một $R$-môđun, tức là khi mọi dây chuyền tăng các iđêan của $R$ đều dừng.
:::

::: lean def:noeth-acc
:::

Chương 4 đã chứng minh điều kiện này cho các miền iđêan chính (@lem:ufd-ascending-principal). Chứng minh lấy hợp của dây chuyền và dùng phần tử sinh của nó. Cùng ý tưởng đó dùng được mỗi khi mọi môđun con đều hữu hạn sinh, và chiều ngược lại cũng đúng. Dạng thứ ba của điều kiện nói về các phần tử tối đại: một phần tử $N$ của một tập $\mathcal{S}$ các môđun con là *tối đại* trong $\mathcal{S}$ khi không phần tử nào của $\mathcal{S}$ chứa thực sự $N$.

::: theorem thm:noeth-equivalent (Ba dạng của điều kiện dây chuyền)
Với một $R$-môđun $M$, các điều sau là tương đương.

1. $M$ thỏa điều kiện dây chuyền tăng.
2. Mọi tập khác rỗng các môđun con của $M$ đều có một phần tử tối đại.
3. Mọi môđun con của $M$ đều hữu hạn sinh.
:::

::: proof
1 suy ra 2. Cho $\mathcal{S}$ là một tập khác rỗng các môđun con không có phần tử tối đại. Chọn $N_1 \in \mathcal{S}$. Vì $N_1$ không tối đại, có một $N_2 \in \mathcal{S}$ chứa thực sự $N_1$. Vì $N_2$ không tối đại, có một $N_3 \in \mathcal{S}$ chứa thực sự $N_2$, và cứ thế. Ta được một dây chuyền $N_1 \subsetneq N_2 \subsetneq N_3 \subsetneq \cdots$ không bao giờ dừng.

2 suy ra 3. Cho $N$ là một môđun con, và cho $\mathcal{S}$ là tập các môđun con hữu hạn sinh của $N$. Nó chứa $0$, nên khác rỗng. Cho $N_0$ là một phần tử tối đại. Nếu $N_0 \neq N$, chọn $m \in N$ nằm ngoài $N_0$. Khi đó $N_0 + Rm$ hữu hạn sinh, nằm trong $N$ và chứa thực sự $N_0$. Điều này mâu thuẫn với cách chọn $N_0$. Vậy $N = N_0$ hữu hạn sinh.

3 suy ra 1. Cho $N_1 \subseteq N_2 \subseteq \cdots$ là một dây chuyền, và cho $N$ là hợp của nó. Nó là một môđun con: hai phần tử của $N$ nằm trong các $N_k$ và $N_l$ nào đó, nên cả hai nằm trong $N_{\max(k, l)}$, và tổng cùng các bội của chúng cũng vậy. Theo 3, $N$ được sinh bởi hữu hạn phần tử $m_1, \dots, m_r$. Mỗi $m_i$ nằm trong một $N_{k_i}$ nào đó. Cho $n$ là số lớn nhất trong các $k_i$. Khi đó mọi $m_i$ nằm trong $N_n$, nên $N \subseteq N_n \subseteq N_m \subseteq N$ với $m \geq n$, và dây chuyền dừng tại $n$.
:::

::: lean thm:noeth-equivalent
:::

Bước đầu chọn $N_2, N_3, \dots$ lần lượt từng cái một, một dãy vô hạn các lựa chọn. Bước này dùng tiên đề chọn phụ thuộc của F3, mà sách thừa nhận. Bước thứ ba là chứng minh của @lem:ufd-ascending-principal với $r$ phần tử sinh thay cho một.

::: definition def:noeth-noetherian-module (Môđun Noether)
Một $R$-môđun là một **môđun Noether** khi nó thỏa ba điều kiện của @thm:noeth-equivalent.
:::

::: lean def:noeth-noetherian-module
:::

::: definition def:noeth-noetherian-ring (Vành Noether)
Một vành $R$ là một **vành Noether** khi nó là một môđun Noether trên chính nó. Một cách tương đương, mọi dây chuyền tăng các iđêan của $R$ đều dừng, hoặc mọi tập khác rỗng các iđêan đều có một phần tử tối đại, hoặc mọi iđêan của $R$ đều hữu hạn sinh.
:::

::: lean def:noeth-noetherian-ring
:::

Dạng thứ ba là dạng ta kiểm tra thường xuyên nhất. Dạng thứ hai là dạng ta dùng thường xuyên nhất trong các chứng minh. Nó thay thế cho một phép quy nạp: để chứng minh mọi iđêan có một tính chất, lấy một iđêan tối đại trong số các iđêan không có tính chất đó, và đi đến một mâu thuẫn. Lập luận này được gọi là *quy nạp Noether*.

## Các ví dụ đầu tiên

::: proposition prop:noeth-pid (Miền iđêan chính là vành Noether)
Mọi trường và mọi miền iđêan chính là vành Noether. Các vành $\mathbb{Z}$, $F[x]$ với một trường $F$, các số nguyên Gauss $\mathbb{Z}[i]$, và các vành $\mathbb{Z}/n$ cũng vậy.
:::

::: proof
Trong một miền iđêan chính, mọi iđêan có một phần tử sinh, nên dạng 3 đúng. Một trường chỉ có các iđêan $0$ và $(1)$, và nó là một miền iđêan chính. $\mathbb{Z}$, $F[x]$ và $\mathbb{Z}[i]$ là các miền Euclid (Chương 4), nên chúng là các miền iđêan chính (@thm:ufd-euclidean-pid). Vành $\mathbb{Z}/n$ chỉ có hữu hạn iđêan, nên mọi dây chuyền đều dừng.
:::

::: lean prop:noeth-pid
:::

Vành $\mathbb{Z}/n$ không phải là một miền khi $n$ không nguyên tố, nhưng nó vẫn là vành Noether. Mọi vành hữu hạn đều là vành Noether, theo cùng lập luận đó.

::: example ex:noeth-infinitely-many (Vô hạn biến)
Cho $R = \mathbb{Z}[x_1, x_2, x_3, \dots]$ là vành các đa thức theo đếm được biến. Mỗi phần tử là một đa thức theo hữu hạn biến trong số đó. Dây chuyền
$$ (x_1) \subseteq (x_1, x_2) \subseteq (x_1, x_2, x_3) \subseteq \cdots $$
không bao giờ dừng. Thật vậy, đồng cấu $R \to R$ gửi $x_1, \dots, x_n$ về $0$ và giữ nguyên các biến còn lại triệt tiêu $(x_1, \dots, x_n)$ và không triệt tiêu $x_{n+1}$. Vậy $x_{n+1} \notin (x_1, \dots, x_n)$, và mỗi bước đều thực sự. Vành $R$ không phải là vành Noether, và hợp của dây chuyền, iđêan $(x_1, x_2, \dots)$, không hữu hạn sinh. @fig:noeth-chain đặt dây chuyền này cạnh một dây chuyền của $\mathbb{Z}$ có dừng.
:::

::: figure fig:noeth-chain {fig=a4-noeth-chain width=0.85}
Hai dây chuyền tăng các iđêan. Bên trái: trong $\mathbb{Z}$, mỗi bước thêm một phần tử sinh, $(12) \subseteq (12, 18) = (6) \subseteq (6, 15) = (3) \subseteq (3, 10) = (1)$, và dây chuyền dừng tại $(1)$. Bên phải: trong $\mathbb{Z}[x_1, x_2, \dots]$, mỗi bước thêm một biến mới, và dây chuyền không bao giờ dừng.
:::

::: pitfall pit:noeth-subring (Một vành con của một vành Noether)
Một vành con của một vành Noether không nhất thiết là vành Noether. Vành $\mathbb{Z}[x_1, x_2, \dots]$ của @ex:noeth-infinitely-many là một miền, nên nó nằm trong trường các thương của nó (Chương 3). Một trường là vành Noether, còn vành con này thì không. Mục tiếp theo cho thấy vành thương cư xử tốt hơn vành con.
:::

Các vành không Noether cũng xuất hiện trong giải tích. Trong vành các hàm liên tục $\mathbb{R} \to \mathbb{R}$, cho $I_n$ là tập các hàm triệt tiêu trên $[n, \infty)$. Các $I_n$ là iđêan, và $I_1 \subsetneq I_2 \subsetneq \cdots$, vì một hàm triệt tiêu trên $[n + 1, \infty)$ nhưng không triệt tiêu tại $n$ nằm trong $I_{n+1}$ mà không nằm trong $I_n$. Vậy vành này không phải là vành Noether.

::: check chk:noeth-acc
1. Tìm một dây chuyền tăng các iđêan của $\mathbb{Z}$ có bốn bước thực sự, bắt đầu từ $(90)$. Vì sao không dây chuyền nào từ $(90)$ có nhiều hơn bốn bước thực sự?
2. Những vành nào sau đây là vành Noether: $\mathbb{Q}$, $\mathbb{Z}/12$, $\mathbb{Z}[x_1, x_2, \dots]$, $\mathbb{R}[x]$?
3. Trong @thm:noeth-equivalent, lấy $M = \mathbb{Z}$ và $\mathcal{S}$ là tập các iđêan $(n)$ với $n \geq 2$. Tìm các phần tử tối đại của $\mathcal{S}$.
:::
