---
title: Đồ thị có hướng và đường tăng
source: content/D3-graph-theory/01-graph-connectivity/06-kcon-directed.md
source_hash: "7e3ea67f"
translator: agent
reviewed_by: ""
---

Chứng minh của Göring cho định lý Menger thì ngắn, nhưng nó không nói cách tìm các đường đi. D1 đã tìm một cặp ghép lớn nhất của một đồ thị hai phía bằng các [[augmenting-path|đường tăng]] (@alg:bipartite-matching). Cùng ý tưởng đó tìm ra các đường đi rời nhau, và nó làm việc tốt nhất trên đồ thị có hướng.

## Đồ thị có hướng

::: definition def:kcon-directed-graph (Đồ thị có hướng)
Một **đồ thị có hướng** $D$ là một tập hữu hạn $V(D)$ các đỉnh cùng với một tập $A(D)$ các [cung]{.idx}, mỗi cung là một cặp có thứ tự $(u, v)$ gồm hai đỉnh khác nhau, viết là $uv$. Cung $uv$ đi từ [đuôi]{.idx} $u$ của nó đến [đầu]{.idx} $v$ của nó. **Bậc ra** $\deg^{+}(v)$ của một đỉnh $v$ là số cung có đuôi $v$, và **bậc vào** $\deg^{-}(v)$ là số cung có đầu $v$.
:::

::: lean def:kcon-directed-graph
:::

Mỗi cung có một đuôi và một đầu, nên
$$ \sum_{v} \deg^{+}(v) = \sum_{v} \deg^{-}(v) = \lvert A(D) \rvert , $$ {#eq:kcon-directed-handshake}
đây là dạng có hướng của bổ đề bắt tay (@thm:handshake). Một [đường đi có hướng]{.idx} từ $s$ đến $t$ là một dãy các đỉnh khác nhau $s = v_0, v_1, \dots, v_k = t$ trong đó mỗi $v_{i-1}v_i$ là một cung. Các đường đi có hướng là [rời cung]{.idx} khi không cung nào nằm trên hai đường trong số đó.

::: theorem thm:kcon-menger-directed (Định lý Menger cho đồ thị có hướng) {lean="none: needs directed paths and flows, and the Digraph library of Mathlib has no walks"}
Cho $s \ne t$ là các đỉnh của một đồ thị có hướng $D$. Số lớn nhất các đường đi có hướng rời cung từ $s$ đến $t$ bằng số cung ít nhất mà bỏ đi thì không còn đường đi có hướng nào từ $s$ đến $t$. Hơn nữa, số nhỏ nhất này đạt được bởi tập mọi cung từ $X$ đến $V(D) \setminus X$, với một tập $X$ nào đó chứa $s$ mà không chứa $t$.
:::

Một bất đẳng thức giống như ở Mục 5, còn bất đẳng thức kia đến từ một thuật toán.

## Luồng đơn vị và đồ thị thặng dư

Trong khi thuật toán chạy, một đường đi có thể nhường một cung cho một đường khác, nên thuật toán chỉ giữ tập các cung đang được dùng. Một [luồng đơn vị]{.idx} từ $s$ đến $t$ là một tập $F$ các cung sao cho tại mọi đỉnh khác $s$ và $t$, số cung của $F$ đi vào bằng số cung đi ra. [Giá trị]{.idx} của nó là số cung của $F$ rời $s$ trừ đi số cung đi vào $s$. Hợp của $k$ đường đi rời cung từ $s$ đến $t$ là một luồng đơn vị có giá trị $k$, và điều ngược lại cũng đúng.

::: lemma lem:kcon-flow-paths (Một luồng đơn vị chứa các đường đi của nó) {lean="none: needs network flows and their split into directed paths, which Mathlib does not have"}
Một luồng đơn vị có giá trị $k$ chứa $k$ đường đi có hướng rời cung từ $s$ đến $t$.
:::

::: proof
Quy nạp theo $k$. Cho $k \ge 1$ và đi từ $s$ dọc theo các cung của $F$, không bao giờ dùng một cung hai lần. Tại một đỉnh $v \notin \{s, t\}$ hành trình đã dùng số cung đi vào $v$ nhiều hơn số cung đi ra một đơn vị, nên có một cung chưa dùng của $F$ rời $v$. Tại $s$ cũng có một cung chưa dùng rời đi, vì số cung của $F$ rời $s$ nhiều hơn số cung đi vào. Vậy hành trình dừng tại $t$, và nó chứa một đường đi có hướng $P$ từ $s$ đến $t$. Các cung của $F$ không nằm trên $P$ tạo thành một luồng đơn vị có giá trị $k - 1$.
:::

::: definition def:kcon-residual-graph (Đồ thị thặng dư)
Cho $F$ là một luồng đơn vị trong $D$. **Đồ thị thặng dư** $D_F$ có các đỉnh của $D$ và một cung cho mỗi cung $uv$ của $D$: cung $uv$ nếu $uv \notin F$, và cung đảo ngược $vu$ nếu $uv \in F$. Một [đường tăng]{.idx} cho $F$ là một đường đi có hướng từ $s$ đến $t$ trong $D_F$.
:::

::: lean def:kcon-residual-graph
:::

Mỗi cung của $D_F$ nhớ cung của $D$ mà nó sinh ra từ đó. Một cung đảo ngược trong một đường tăng có nghĩa là một đường đi của $F$ nhường cung $uv$ và đi theo một tuyến khác.

::: algorithm alg:kcon-augment (Các đường đi rời nhau nhờ đường tăng)
1. đặt $F = \varnothing$
2. lặp lại:
3. $\quad$ tìm trên $D_F$ từ $s$ bằng tìm kiếm theo chiều rộng
4. $\quad$ nếu phép tìm kiếm không đến được $t$: dừng, và trả về $F$ cùng tập $X$ các đỉnh đã đến được
5. $\quad$ với mỗi cung của đường đi tìm được đến $t$: nếu nó sinh ra từ một cung $a \notin F$, thêm $a$ vào $F$; ngược lại bỏ $a$ khỏi $F$
:::

Chứng minh sau đây cho thấy thuật toán đúng, và do đó nó chứng minh @thm:kcon-menger-directed.

::: proof
Sau mỗi bước $F$ là một luồng đơn vị, và giá trị của nó tăng thêm một. Thật vậy, lấy một cung $uv$ của đường đi. Thêm $uv$ vào $F$, hoặc bỏ $vu$ khỏi nó, cộng một vào hiệu số cung ra trừ số cung vào tại $u$, và trừ một khỏi hiệu đó tại $v$. Vậy hiệu số chỉ thay đổi tại $s$ và $t$.

Bây giờ giả sử phép tìm kiếm dừng với tập $X$, nên $s \in X$ và $t \notin X$. Một cung $uv$ của $D$ với $u \in X$ và $v \notin X$ thì thuộc $F$, vì nếu không $D_F$ có cung $uv$ và phép tìm kiếm đến được $v$. Một cung $vu$ của $D$ với $v \notin X$ và $u \in X$ thì không thuộc $F$, cùng lý do với cung $uv$ của $D_F$. Cộng các hiệu số trên $X$: chỉ $s$ được tính, và các cung bên trong $X$ triệt tiêu nhau. Vậy giá trị $k$ của $F$ là số cung của $D$ đi từ $X$ ra ngoài. Các cung này gặp mọi đường đi có hướng từ $s$ đến $t$, và theo @lem:kcon-flow-paths $F$ chứa $k$ đường đi rời cung.
:::

Mỗi bước tìm một đường đi trong thời gian tỉ lệ với $n + m$, và có nhiều nhất $\deg^{+}(s)$ bước, vì mỗi đường đi rời $s$ bằng một cung riêng. Vậy thuật toán chạy trong thời gian tỉ lệ với $\deg^{+}(s)(n + m)$. @fig:kcon-augment cho thấy một lần chạy có hai bước.

::: figure fig:kcon-augment {fig=d3-kcon-augment width=1.0}
Trái: đường tăng thứ nhất $s\,a\,b\,t$. Giữa: đồ thị thặng dư của nó, trong đó các cung của đường đi bị đảo ngược; đường tăng thứ hai $s\,c\,b\,a\,d\,t$ dùng cung đảo ngược từ $b$ đến $a$. Phải: kết quả, hai đường đi rời cung $s\,a\,d\,t$ và $s\,c\,b\,t$.
:::

::: example
Trong @fig:kcon-augment các cung là $sa$, $sc$, $ab$, $ad$, $cb$, $bt$ và $dt$. Phép tìm kiếm tìm thấy $s\,a\,b\,t$ trước, và không đường đi nào của $D$ tránh được các cung của nó, nên một phương pháp tham lam dừng lại với một đường đi. Bước thứ hai dùng cung $ba$ của $D_F$, nên $ab$ rời khỏi $F$, và $F$ chứa hai đường đi của khung bên phải. Phép tìm kiếm thứ ba chỉ đến được $s$, nên $X = \{s\}$, với hai cung $sa$ và $sc$ rời khỏi nó.
:::

Hàm `MaxPaths` của `examples/D3/flow` thực hiện @alg:kcon-augment. Nó lưu mỗi cung $a$ của $D$ cạnh cung ngược chiều của nó, tức cung $a \oplus 1$. Mỗi cung có một khả năng còn lại: 1 và 0 cho một cung chưa dùng, 0 và 1 cho một cung đã dùng. Các cung của $D_F$ là những cung có khả năng bằng 1.

```go file=examples/D3/flow/flow.go region=augment
for flow < limit {
    via := make([]int, n) // via[v] is the arc along which the search reached v
    for v := range via {
        via[v] = -1
    }
    seen := make([]bool, n)
    seen[s] = true
    queue := []int{s}
    for len(queue) > 0 && !seen[t] { // breadth-first search in the residual graph
        u := queue[0]
        queue = queue[1:]
        for _, a := range d.out[u] {
            if v := d.head[a]; d.cap[a] > 0 && !seen[v] {
                seen[v], via[v] = true, a
                queue = append(queue, v)
            }
        }
    }
    if !seen[t] {
        break // no augmenting path: the vertices in seen give a cut of size flow
    }
    for v := t; v != s; v = d.head[via[v]^1] { // go back from t along the path
        d.cap[via[v]]--   // use the arc
        d.cap[via[v]^1]++ // and let a later path send the unit back
    }
    flow++
}
```

## Tính độ liên thông

Định lý có hướng cho cả hai dạng vô hướng. Với @thm:kcon-menger-edge, thay mỗi cạnh $uv$ của $G$ bằng hai cung $uv$ và $vu$. Các đường đi rời cạnh trong $G$ cho các đường đi có hướng rời cung. Ngược lại, lấy luồng đơn vị $F$ của thuật toán. Nếu nó dùng cả $uv$ lẫn $vu$, bỏ cả hai đi; điều này vẫn giữ một luồng đơn vị có cùng giá trị. Khi đó các đường đi của @lem:kcon-flow-paths dùng mỗi cạnh của $G$ nhiều nhất một lần. Các cung từ $X$ ra ngoài tương ứng với các cạnh của lát cắt cạnh $[X, \overline{X}]$ của $G$, vốn tách $x$ khỏi $y$ và có $k$ cạnh. Điều này chứng minh @thm:kcon-menger-edge.

Với các đường đi rời trong, tách mỗi đỉnh $v$ của $G$ thành một lối vào $v^{-}$ và một lối ra $v^{+}$, nối bởi cung $v^{-}v^{+}$, và thay mỗi cạnh $uv$ bằng các cung $u^{+}v^{-}$ và $v^{+}u^{-}$. Một đường đi có hướng từ $x^{+}$ đến $y^{-}$ đi qua mỗi đỉnh khác $v$ bằng cung $v^{-}v^{+}$, nên các đường đi rời cung của đồ thị này là các đường đi rời trong của $G$. Hàm `Local` dựng đồ thị này, với $v^{-} = 2v$ và $v^{+} = 2v + 1$, rồi chạy `MaxPaths`.

- $\kappa(G) = n - 1$ nếu $G$ đầy đủ. Trong trường hợp còn lại, một tập tách nhỏ nhất tách hai đỉnh $x$ và $y$ không kề nhau, nên $\kappa(G)$ là số cục bộ nhỏ nhất trên mọi cặp như vậy. Hàm `Kappa` lấy số nhỏ nhất này, với nhiều nhất $n^2/2$ lần chạy `Local`.
- Một lát cắt cạnh nhỏ nhất $[X, \overline{X}]$ có đỉnh $0$ ở một phía và một đỉnh $t$ nào đó ở phía kia. Vậy $\kappa'(G)$ là số nhỏ nhất các đường đi rời cạnh từ $0$ đến $t$ trên $n - 1$ cách chọn $t$, và `EdgeKappa` tính số này.

`Kappa` chạy trong thời gian tỉ lệ với $n^3(n + m)$ và `EdgeKappa` trong thời gian tỉ lệ với $n\,m(n + m)$. Các phép thử so sánh chúng với một phép tìm trên mọi tập, trên 600 đồ thị ngẫu nhiên.

Nếu mỗi cung $a$ có thể mang tới $c(a)$ đơn vị, cũng các đường tăng đó tìm ra một luồng lớn nhất, và các cung ra khỏi $X$ cho một lát cắt có cùng khả năng. Đây là định lý luồng cực đại và lát cắt cực tiểu của Ford và Fulkerson, được chứng minh trong D12 Thuật toán (@thm:flw-max-flow-min-cut).

::: check chk:kcon-directed
1. Định hướng các cạnh của $C_4$ sao cho mọi đỉnh có $\deg^{+}(v) = \deg^{-}(v) = 1$, và kiểm tra @eq:kcon-directed-handshake.
2. Bỏ cung $dt$ khỏi đồ thị ở @fig:kcon-augment. Chạy @alg:kcon-augment, và cho biết tập $X$ mà nó trả về.
3. Vì sao `EdgeKappa` chỉ cần các cặp $(0, t)$, trong khi `Kappa` cần mọi cặp không kề nhau?
:::
