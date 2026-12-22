---
title: Cây khung
source: content/D1-discrete-mathematics/11-trees/03-spanning-trees.md
source_hash: "154b7fa4"
translator: agent
reviewed_by: ""
---

Mỗi đồ thị liên thông có bên trong nó một cây đi tới mọi đỉnh của nó. Mục này chứng minh điều đó theo hai cách, và chỉ ra cách đổi một cây như vậy thành một cây khác.

::: definition def:spanning-tree (Cây khung)
Một **cây khung** của một đồ thị $G$ là một đồ thị con của $G$ là một cây và chứa mọi đỉnh của $G$.
:::

::: lean def:spanning-tree
:::

::: theorem thm:spanning-tree-exists (Sự tồn tại của cây khung)
Một đồ thị có một cây khung khi và chỉ khi nó liên thông.
:::

::: proof
Một cây khung liên thông và chứa mọi đỉnh, nên một hành trình giữa hai đỉnh trong cây là một hành trình trong $G$. Vậy một đồ thị có cây khung thì liên thông.

Cho $G$ liên thông. Chừng nào đồ thị còn có một chu trình, ta bỏ một cạnh của một chu trình. Cạnh bị bỏ không phải là cầu (@prop:conn-bridge-cycle), nên đồ thị vẫn liên thông. Quá trình này dừng, vì chỉ có $m$ cạnh, và nó kết thúc với một đồ thị liên thông trên mọi đỉnh và không có chu trình.
:::

::: lean thm:spanning-tree-exists
:::

Một chứng minh thứ hai dựng cây trực tiếp. Chạy tìm kiếm theo chiều rộng từ một đỉnh $s$ (@alg:bfs). Mỗi đỉnh $v \ne s$ nhận một đỉnh cha, và $n - 1$ cạnh từ các đỉnh tới đỉnh cha của chúng tạo thành một đồ thị con $T$. Đi theo các đỉnh cha từ $v$ sẽ dẫn về $s$, vì mỗi bước làm khoảng cách giảm 1. Vậy $T$ liên thông, có $n$ đỉnh và $n - 1$ cạnh, và nó là một cây theo @thm:tree-characterizations. Tìm kiếm theo chiều sâu cũng cho một cây khung theo cùng cách. @fig:spanning-tree cho thấy hai cây này có thể khác nhau.

::: figure fig:spanning-tree {fig=d1-spanning-tree width=0.75}
Hai cây khung của hình lập phương $Q_3$, được tô màu, với các cạnh còn lại màu xám. Bên trái: cây của tìm kiếm theo chiều rộng từ $s$. Bên phải: cây của tìm kiếm theo chiều sâu từ $s$, là một đường đi qua cả tám đỉnh.
:::

Với một đồ thị không liên thông, cùng lập luận đó cho một [rừng khung]{.idx}: một cây khung trong mỗi thành phần liên thông. Phép tìm kiếm của `Components` trong `examples/D1/bfs` tìm ra một rừng như vậy.

## Đổi cạnh

Nói chung một đồ thị có nhiều cây khung. Sự kiện tiếp theo chỉ ra cách đi từ cây này sang cây khác, mỗi lần một cạnh, và đó là công cụ cho mục sau.

::: proposition prop:tree-exchange (Đổi cạnh)
Cho $T$ là một cây khung của $G$, và cho $e = uv$ là một cạnh của $G$ không nằm trong $T$. Khi đó $T + e$ có đúng một chu trình, tạo bởi $e$ và đường đi từ $u$ tới $v$ trong $T$. Với mỗi cạnh $f$ trên chu trình này, $T + e - f$ là một cây khung của $G$.
:::

::: proof
Một chu trình của $T + e$ phải dùng $e$, vì $T$ không có chu trình. Phần còn lại của chu trình là một đường đi từ $v$ tới $u$ trong $T$, và theo @thm:tree-characterizations chỉ có một đường đi như vậy. Cho $f$ là một cạnh của chu trình này. Khi đó $f$ không phải là cầu của $T + e$ (@prop:conn-bridge-cycle), nên $T + e - f$ liên thông. Nó có $n$ đỉnh và $n - 1$ cạnh, nên nó là một cây.
:::

::: lean prop:tree-exchange
:::

## Có bao nhiêu cây khung?

Số cây khung của $G$ được ký hiệu là $\tau(G)$. Một cây có một cây khung, là chính nó. Trong $C_n$ các cây khung là $C_n$ bỏ đi một cạnh, nên $\tau(C_n) = n$. @sec:cayley-formula chứng minh rằng $\tau(K_n) = n^{n-2}$.

::: example ex:tree-count-small (Cây khung của một đồ thị nhỏ)
Cho $G$ là $K_4$ bỏ đi một cạnh $xy$. Một cây khung có 3 trong 5 cạnh, và có $\binom{5}{3} = 10$ tập 3 cạnh. Một tập không là cây khung đúng khi nó chứa một tam giác. $G$ có hai tam giác, và mỗi tam giác là một tập 3 cạnh. Vậy $\tau(G) = 10 - 2 = 8$.
:::

::: check chk:tree-spanning
1. $K_{1,n}$ có bao nhiêu cây khung? Còn đồ thị gồm hai tam giác có một đỉnh chung thì sao?
2. Một đồ thị liên thông có 10 đỉnh và 14 cạnh. Phải bỏ bao nhiêu cạnh để nhận được một cây khung?
3. Trong @fig:spanning-tree, hãy tìm một cạnh $e$ nằm ngoài cây bên trái và chu trình mà nó khép lại. Những cạnh $f$ nào có thể rời đi để đổi lại?
:::
