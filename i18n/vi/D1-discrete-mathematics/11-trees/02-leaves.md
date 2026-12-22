---
title: Lá và quy nạp trên cây
source: content/D1-discrete-mathematics/11-trees/02-leaves.md
source_hash: "77876a12"
translator: agent
reviewed_by: ""
---

Một cây có nhiều đỉnh thì có những đỉnh ở đầu mút, nơi không có gì đi tiếp. Những lá này là chỗ bám cho các chứng minh quy nạp: bỏ một lá đi, và phần còn lại là một cây nhỏ hơn.

## Lá

::: definition def:leaf (Lá)
Một **lá** của một đồ thị là một đỉnh có bậc 1. Một đỉnh của cây không phải là lá được gọi là một [đỉnh trong]{.idx}.
:::

::: lean def:leaf
:::

::: proposition prop:tree-two-leaves (Hai lá)
Mỗi cây có $n \ge 2$ đỉnh có ít nhất hai lá.
:::

::: proof
Cho $(v_0, v_1, \dots, v_k)$ là một đường đi dài nhất trong cây $T$. Vì $T$ liên thông và có một cạnh nên $k \ge 1$. Giả sử $v_k$ có một đỉnh kề $w \ne v_{k-1}$. Nếu $w$ nằm trên đường đi, chẳng hạn $w = v_i$ với $i < k - 1$, thì $(v_i, v_{i+1}, \dots, v_k, v_i)$ là một chu trình, mà một cây thì không có chu trình. Nếu $w$ không nằm trên đường đi thì $(v_0, \dots, v_k, w)$ là một đường đi dài hơn. Cả hai trường hợp đều không thể xảy ra, nên $\deg v_k = 1$. Tương tự, $\deg v_0 = 1$, và $v_0 \ne v_k$.
:::

::: lean prop:tree-two-leaves
:::

Một chứng minh thứ hai dùng phép đếm. Theo @thm:handshake và $m = n - 1$, tổng các bậc bằng $2n - 2$. Mỗi bậc ít nhất là 1, vì $T$ liên thông và $n \ge 2$. Nếu nhiều nhất một bậc bằng 1 thì tổng sẽ ít nhất là $1 + 2(n - 1) = 2n - 1$. Cùng phép đếm đó cho ta nhiều hơn: với $\ell$ lá,
$$ \sum_{v} (\deg v - 2) = 2(n - 1) - 2n = -2 , $$ {#eq:tree-leaf-sum}
và mỗi lá đóng góp $-1$ vào tổng. Vậy số lá là
$$ \ell = 2 + \sum_{\deg v \ge 3} (\deg v - 2) . $$
Một cây có đúng hai lá khi nó không có đỉnh nào có bậc từ 3 trở lên, tức là khi nó là một đường đi. @fig:tree-leaves cho thấy một cây có 7 lá và một đường đi dài nhất.

::: figure fig:tree-leaves {fig=d1-tree-leaves width=0.6}
Một cây có 12 đỉnh. 7 lá được vẽ rỗng. Các bậc 3, 3, 4 và 3 của bốn đỉnh có bậc ít nhất 3 cho $2 + 1 + 1 + 2 + 1 = 7$. Một đường đi dài nhất, có độ dài 5, được tô màu, và hai đầu mút của nó là lá.
:::

## Quy nạp trên cây

::: proposition prop:tree-remove-leaf (Bỏ một lá)
Cho $T$ là một cây có $n \ge 2$ đỉnh và cho $v$ là một lá. Khi đó $T - v$ là một cây có $n - 1$ đỉnh. Ngược lại, nếu $T'$ là một cây và $w$ là một đỉnh mới được nối với một đỉnh của $T'$ thì đồ thị nhận được là một cây.
:::

::: proof
$T - v$ không có chu trình, vì $T$ không có chu trình. Cho $x$, $y$ là các đỉnh của $T - v$. Đường đi từ $x$ tới $y$ trong $T$ không đi qua $v$, vì một đỉnh ở giữa của một đường đi có hai đỉnh kề trên đường đi đó, còn $v$ chỉ có một. Vậy đường đi nằm trong $T - v$, và $T - v$ liên thông. Với chiều ngược lại, đồ thị mới liên thông, và nó có $n' + 1$ đỉnh và $n'$ cạnh khi $T'$ có $n'$ đỉnh, nên nó là một cây theo @thm:tree-characterizations.
:::

::: lean prop:tree-remove-leaf
:::

Vậy mỗi cây được dựng từ một đỉnh bằng cách thêm từng lá một, và một mệnh đề về mọi cây có thể được chứng minh bằng quy nạp theo $n$. Bước quy nạp lấy một cây $T$ có $n + 1$ đỉnh, bỏ một lá $v$, áp dụng giả thiết quy nạp cho cây $T - v$, rồi đặt $v$ trở lại.

::: example ex:tree-two-colours (Một cây là đồ thị hai phía)
Ta chứng minh bằng quy nạp theo $n$ rằng có thể tô các đỉnh của một cây $T$ bằng hai màu đen và trắng sao cho mỗi cạnh nối hai màu khác nhau. Với $n = 1$ không có gì phải làm. Với $n \ge 2$, cho $v$ là một lá có đỉnh kề $u$. Tô màu $T - v$ theo giả thiết quy nạp, và cho $v$ màu mà $u$ không có. Cạnh mới duy nhất là $uv$, và nó nối hai màu khác nhau.
:::

::: pitfall pit:tree-build-up (Bỏ đi, đừng thêm vào)
Một bước quy nạp bắt đầu từ một cây có $n$ đỉnh và thêm một lá chỉ chứng minh mệnh đề cho những cây mà bước này dựng được. Ở đây đó là mọi cây, theo @prop:tree-remove-leaf, nhưng với các lớp đồ thị khác thì cùng cách làm này thất bại. Một bước an toàn bắt đầu từ một đối tượng tùy ý có cỡ $n + 1$ và làm nó nhỏ đi.
:::

::: check chk:tree-leaves
1. Một cây có 3 đỉnh bậc 3, 2 đỉnh bậc 4, và mọi đỉnh khác đều là lá. Cây đó có bao nhiêu lá, và bao nhiêu đỉnh?
2. Một cây có $n \ge 3$ đỉnh có nhiều nhất bao nhiêu lá? Những cây nào đạt số đó?
3. Chứng minh rằng với $n \ge 3$, tâm của hình sao $K_{1,n-1}$ là đỉnh duy nhất không phải là lá.
:::
