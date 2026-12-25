---
title: Đỉnh cắt và khối
source: content/D3-graph-theory/01-graph-connectivity/02-kcon-blocks.md
source_hash: "fead2a42"
translator: agent
reviewed_by: ""
---

Các đỉnh mà bỏ đi thì đồ thị mất liên thông cắt đồ thị thành những mảnh liên thông tốt hơn, và các mảnh này ghép với nhau thành một cây. Một lần tìm kiếm theo chiều sâu tìm ra tất cả các đỉnh đó.

## Đỉnh cắt và khối

::: definition def:kcon-cut-vertex (Đỉnh cắt)
Một đỉnh $v$ của một đồ thị $G$ là một **đỉnh cắt** khi $G - v$ có nhiều thành phần liên thông hơn $G$.
:::

::: lean def:kcon-cut-vertex
:::

Đỉnh cắt là dạng đỉnh của một [[bridge|cầu]] (@def:bridge). Nếu $uv$ là một cầu và $\deg u \ge 2$, thì $u$ là một đỉnh cắt, nhưng hai tam giác chung một đỉnh thì có một đỉnh cắt mà không có cầu.

::: definition def:kcon-block (Khối)
Một **khối** của một đồ thị $G$ là một đồ thị con liên thông tối đại $B$ của $G$ mà bản thân nó không có đỉnh cắt. Tối đại nghĩa là không có đồ thị con liên thông nào lớn hơn của $G$ không có đỉnh cắt chứa $B$.
:::

::: lean def:kcon-block
:::

Một khối có ít nhất ba đỉnh là 2-liên thông, một khối có hai đỉnh là một cầu, và một khối có một đỉnh là một đỉnh cô lập. @fig:kcon-blocks cho thấy một đồ thị có năm khối.

::: figure fig:kcon-blocks {fig=d3-kcon-blocks width=0.9}
Một đồ thị có mười hai đỉnh và năm khối: tam giác $B_1$, khối 2-liên thông $B_2$ trên $c, d, e, f$, cầu $B_3 = eg$, chu trình độ dài 4 $B_4$ và tam giác $B_5$. Các đỉnh cắt $c$, $e$ và $g$ được vẽ rỗng.
:::

Mỗi cạnh nằm trong một khối, và mệnh đề sau cho thấy khối này là duy nhất.

::: proposition prop:kcon-blocks-meet (Hai khối gặp nhau tại nhiều nhất một đỉnh) {lean="none: Mathlib has no blocks of a graph; a block library over subgraphs is a long proof"}
Hai khối khác nhau $B_1$ và $B_2$ của $G$ có chung nhiều nhất một đỉnh. Nếu chúng có chung một đỉnh $v$, thì $v$ là một đỉnh cắt của $G$. Ngược lại, mỗi đỉnh cắt của $G$ nằm trong ít nhất hai khối.
:::

::: proof
Trước hết một nhận xét. Cho $H_1$ và $H_2$ là các đồ thị con liên thông không có đỉnh cắt. Nếu chúng có chung ít nhất hai đỉnh, thì $H_1 \cup H_2$ liên thông và không có đỉnh cắt. Thật vậy, với mỗi đỉnh $w$ các đồ thị $H_1 - w$ và $H_2 - w$ liên thông và có chung một đỉnh.

Nếu $B_1$ và $B_2$ có chung hai đỉnh, thì theo nhận xét trên $B_1 \cup B_2$ liên thông và không có đỉnh cắt. Do tính tối đại, $B_1 = B_1 \cup B_2 = B_2$, mâu thuẫn.

Bây giờ cho $B_1$ và $B_2$ có chung đỉnh $v$. Không khối nào chỉ gồm một đỉnh $v$, vì một đỉnh cô lập không nằm trong khối nào khác. Vậy $B_1 - v$ và $B_2 - v$ khác rỗng. Giả sử $G - v$ có một đường đi $P$ từ $B_1 - v$ đến $B_2 - v$. Khi đó $B_1 \cup B_2 \cup P$ không có đỉnh cắt: bỏ đi $v$ thì nó vẫn liên thông nhờ $P$, còn bỏ đi một đỉnh khác thì hai khối vẫn nối với nhau tại $v$, với các mảnh của $P$ gắn vào. Điều này mâu thuẫn với tính tối đại của $B_1$. Vậy không có đường đi như thế, và $v$ là một đỉnh cắt.

Với chiều ngược lại, cho $v$ là một đỉnh cắt, và cho $x$ và $y$ là các láng giềng của $v$ nằm trong hai thành phần liên thông khác nhau của $G - v$. Các cạnh $vx$ và $vy$ không cùng nằm trên một chu trình nào, vì phần còn lại của một chu trình như thế sẽ nối $x$ với $y$ trong $G - v$. Nếu chúng nằm trong cùng một khối $B$, thì $B$ có ít nhất ba đỉnh, nên nó là 2-liên thông, và $B - v$ sẽ nối $x$ với $y$. Vậy $vx$ và $vy$ nằm trong hai khối khác nhau, và cả hai khối đều chứa $v$.
:::

## Cây khối - đỉnh cắt

::: definition def:kcon-block-graph (Cây khối - đỉnh cắt)
**Cây khối - đỉnh cắt** của một đồ thị $G$ là đồ thị hai phía trên các khối và các đỉnh cắt của $G$, có một cạnh giữa một khối $B$ và một đỉnh cắt $c$ khi $c \in B$.
:::

::: lean def:kcon-block-graph
:::

::: theorem thm:kcon-block-tree (Các khối tạo thành một cây) {lean="none: Mathlib has no blocks and no block-cutvertex graph; the tree proof is long"}
Nếu $G$ liên thông, đồ thị khối - đỉnh cắt của nó là một [[tree|cây]].
:::

::: proof
Đồ thị này liên thông. Cho $B$ và $B'$ là các khối, với $x \in B$ và $y \in B'$, và lấy một đường đi từ $x$ đến $y$ trong $G$. Mỗi cạnh của nó nằm trong một khối. Tại chỗ đường đi chuyển từ một khối sang khối khác, hai khối có chung đỉnh chuyển tiếp. Đỉnh này là một đỉnh cắt theo @prop:kcon-blocks-meet, kề với cả hai khối. Vậy các khối dọc theo đường đi, cùng với các đỉnh cắt này, tạo thành một hành trình từ $B$ đến $B'$. Chứng minh rằng đồ thị không có chu trình là @exr:kcon-block-tree.
:::

@fig:kcon-block-tree cho thấy cây của đồ thị ở @fig:kcon-blocks. Một đỉnh cắt có bậc ít nhất 2 trong cây, theo @prop:kcon-blocks-meet, nên các lá của cây là các khối. Một [khối lá]{.idx} chứa đúng một đỉnh cắt. Một [[tree|cây]] có ít nhất hai đỉnh có ít nhất hai [[leaf|lá]] (@prop:tree-two-leaves). Vậy một đồ thị liên thông có một đỉnh cắt thì có ít nhất hai khối lá.

::: figure fig:kcon-block-tree {fig=d3-kcon-block-tree width=0.75}
Cây khối - đỉnh cắt của đồ thị ở @fig:kcon-blocks. Các khối là các hộp và các đỉnh cắt là các chấm. Các lá $B_1$, $B_4$ và $B_5$ là các khối lá.
:::

## Điểm thấp tìm ra các khối

D1 đã tìm các cầu bằng một lần [[depth-first-search|tìm kiếm theo chiều sâu]] (@alg:dfs), và cũng phép tìm kiếm đó tìm ra các khối. Cho phép tìm kiếm đánh số các đỉnh $1, 2, \dots$ theo thứ tự mà nó đến được chúng, và viết $\mathrm{pre}(v)$ cho số của $v$. Mỗi cạnh không nằm trong cây nối một đỉnh với một trong các tổ tiên của nó (@prop:conn-dfs-ancestor); ta gọi nó là một [cạnh ngược]{.idx} đi từ đầu thấp lên đầu cao. [Điểm thấp]{.idx} $\mathrm{low}(v)$ là số nhỏ nhất trong $\mathrm{pre}(v)$ và các số $\mathrm{pre}(w)$ của các đỉnh $w$ mà một cạnh ngược đến được từ một hậu duệ của $v$, trong đó $v$ được tính là hậu duệ của chính nó. Nó thỏa
$$ \mathrm{low}(u) = \min\bigl( \{\mathrm{pre}(u)\} \cup \{\mathrm{pre}(w) : uw \text{ là một cạnh ngược đi lên}\} \cup \{\mathrm{low}(v) : v \text{ là một con của } u\} \bigr) , $$ {#eq:kcon-low}
nên phép tìm kiếm tính được nó khi kết thúc lần thăm $u$.

::: proposition prop:kcon-lowpoint (Phép thử điểm thấp) {lean="none: a statement about a run of depth-first search, and Mathlib has no model of this algorithm"}
Chạy tìm kiếm theo chiều sâu trên một đồ thị liên thông từ gốc $r$. Khi đó:

1. gốc $r$ là một đỉnh cắt khi và chỉ khi nó có ít nhất hai con;
2. một đỉnh $u \ne r$ là một đỉnh cắt khi và chỉ khi nó có một con $v$ với $\mathrm{low}(v) \ge \mathrm{pre}(u)$.
:::

::: proof
Với một đỉnh $v$, gọi $T_v$ là tập các hậu duệ của $v$. Theo @prop:conn-dfs-ancestor, mỗi cạnh từ $T_v$ ra ngoài đi đến một tổ tiên của $v$: đó là cạnh cây đến đỉnh cha, hoặc một cạnh ngược.

1. Nếu $r$ có một con, $G - r$ chứa cây bỏ đi gốc, nên nó liên thông. Nếu $r$ có hai con $v$ và $v'$, một cạnh từ $T_v$ ra ngoài đi lên một tổ tiên của $v$, và tổ tiên duy nhất là $r$. Vậy $T_v$ là một thành phần liên thông của $G - r$, và $r$ là một đỉnh cắt.
2. Giả sử $u$ có một con $v$ với $\mathrm{low}(v) \ge \mathrm{pre}(u)$. Khi đó không cạnh ngược nào từ $T_v$ đi lên cao hơn $u$, nên mọi cạnh từ $T_v$ ra ngoài đều kết thúc tại $u$. Trong $G - u$ tập $T_v$ bị cắt rời khỏi gốc, và $u$ là một đỉnh cắt. Ngược lại, nếu $\mathrm{low}(v) < \mathrm{pre}(u)$ với mọi con $v$, mỗi $T_v$ có một cạnh ngược đến một tổ tiên thực sự của $u$. Vậy trong $G - u$ mỗi $T_v$ được nối với gốc, và phần còn lại cũng vậy nhờ cây.
:::

Để tìm chính các khối, phép tìm kiếm giữ một ngăn xếp các cạnh. Nó đẩy mỗi cạnh cây vào khi đi xuống cạnh đó và mỗi cạnh ngược khi lần đầu thấy nó. Khi lần thăm một con $v$ của $u$ kết thúc với $\mathrm{low}(v) \ge \mathrm{pre}(u)$, các cạnh nằm trên $uv$ trong ngăn xếp, cùng với $uv$, tạo thành một khối, và phép tìm kiếm lấy chúng ra. @fig:kcon-lowpoint cho thấy các số của đồ thị ở @fig:kcon-blocks.

::: algorithm alg:kcon-blocks (Các khối nhờ điểm thấp)
1. đặt $t = 1$ và gọi $\mathrm{visit}(r, \text{không có})$, trong đó $\mathrm{visit}(u, p)$ làm như sau:
2. $\quad$ đặt $\mathrm{pre}(u) = \mathrm{low}(u) = t$ và cộng 1 vào $t$
3. $\quad$ với mỗi láng giềng $v$ của $u$:
4. $\quad\quad$ nếu $v$ chưa được đánh số: đẩy $uv$ vào, gọi $\mathrm{visit}(v, u)$, và đặt $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{low}(v))$
5. $\quad\quad\quad$ nếu $\mathrm{low}(v) \ge \mathrm{pre}(u)$: lấy các cạnh ra cho đến $uv$; chúng tạo thành một khối
6. $\quad\quad$ ngược lại nếu $v \ne p$ và $\mathrm{pre}(v) < \mathrm{pre}(u)$: đẩy $uv$ vào và đặt $\mathrm{low}(u) = \min(\mathrm{low}(u), \mathrm{pre}(v))$
:::

```go file=examples/D3/connectivity/connectivity.go region=blocks
var visit func(u, p int)
visit = func(u, p int) {
    pre[u], low[u] = t, t
    t++
    children := 0
    for _, v := range g.Neighbors(u) {
        switch {
        case pre[v] == -1: // a tree edge from u down to v
            stack = append(stack, [2]int{u, v})
            children++
            visit(v, u)
            low[u] = min(low[u], low[v])
            if low[v] >= pre[u] { // nothing below v climbs above u: a block ends at u
                if p != -1 || children > 1 {
                    isCut[u] = true
                }
                blocks = append(blocks, pop(&stack, [2]int{u, v}))
            }
        case v != p && pre[v] < pre[u]: // a back edge from u up to v
            stack = append(stack, [2]int{u, v})
            low[u] = min(low[u], pre[v])
        }
    }
}
```

Hàm `Blocks` của `examples/D3/connectivity` chạy lần thăm này từ mỗi đỉnh chưa được đánh số. Một đỉnh $u$ là một đỉnh cắt khi dòng 5 xảy ra với nó, trừ tại gốc, vốn cần hai con. Mỗi cạnh được đẩy vào và lấy ra một lần, nên thời gian tỉ lệ với $n + m$. Đây là phương pháp của Tarjan [@tarjan1972].

::: figure fig:kcon-lowpoint {fig=d3-kcon-lowpoint width=0.9}
Cây tìm kiếm theo chiều sâu của đồ thị ở @fig:kcon-blocks từ $a$, với các cạnh ngược vẽ nét đứt. Mỗi đỉnh ghi $\mathrm{pre}$ và $\mathrm{low}$. Các con $d$, $g$, $k$ và $h$ có $\mathrm{low} \ge \mathrm{pre}$ của các đỉnh cha $c$, $e$, $e$ và $g$, nên đó là các đỉnh cắt.
:::

::: example
Trong @fig:kcon-lowpoint các cạnh ngược $ec$ và $fc$ cho $\mathrm{low}(d) = 3 = \mathrm{pre}(c)$, nên $c$ là một đỉnh cắt, và các cạnh được đẩy vào sau $cd$ tạo thành khối $B_2$. Con $g$ của $e$ có $\mathrm{low}(g) = 7 > 5 = \mathrm{pre}(e)$, nên $eg$ là một cầu, đúng quy tắc của D1.
:::

::: check chk:kcon-blocks
1. Tìm các khối và các đỉnh cắt của đường đi $P_5$ và của đồ thị mà hai tam giác tạo thành khi chúng chung một đỉnh.
2. Vẽ cây khối - đỉnh cắt của mạng ở @fig:kcon-opening.
3. Trong @fig:kcon-lowpoint, đỉnh $u$ nào và con $v$ nào cho khối $B_5$, và vì sao $a$ không phải là một đỉnh cắt?
:::
