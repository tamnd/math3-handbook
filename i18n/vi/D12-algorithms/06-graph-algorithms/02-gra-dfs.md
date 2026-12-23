---
title: "Tìm kiếm theo chiều sâu trong đồ thị có hướng"
source: content/D12-algorithms/06-graph-algorithms/02-gra-dfs.md
source_hash: "122a795c"
translator: agent
reviewed_by: ""
---

Tìm kiếm theo chiều sâu (@alg:dfs) đi theo các cung chưa dùng xa nhất có thể và chỉ quay lại khi bị kẹt. Trong một đồ thị có hướng, một lần tìm kiếm từ $s$ chỉ tìm ra các đỉnh mà $s$ tới được. Vậy phép tìm kiếm đầy đủ bắt đầu lại tại mỗi đỉnh mà chưa lần tìm kiếm nào trước đó tìm ra, và nó ghi lại hai thời điểm tại mỗi đỉnh.

## Thời điểm phát hiện và thời điểm kết thúc

::: algorithm alg:gra-dfs-times (Tìm kiếm theo chiều sâu với các thời điểm)
Đầu vào: một đồ thị có hướng với các danh sách láng giềng ra.

1. tô mọi đỉnh màu trắng, và đặt $t = 0$
2. với mỗi đỉnh $u$ theo thứ tự $0, 1, \dots, n - 1$: nếu $u$ màu trắng, đặt $\mathrm{parent}(u) = \mathrm{none}$ và gọi $\mathrm{visit}(u)$
3. trong đó $\mathrm{visit}(u)$ làm như sau:
4. $\quad$ đặt $t = t + 1$ và $d(u) = t$, và tô $u$ màu xám
5. $\quad$ với mỗi láng giềng ra $v$ của $u$: nếu $v$ màu trắng, đặt $\mathrm{parent}(v) = u$ và gọi $\mathrm{visit}(v)$
6. $\quad$ đặt $t = t + 1$ và $f(u) = t$, và tô $u$ màu đen
:::

::: definition def:gra-dfs-times (Thời điểm phát hiện và thời điểm kết thúc) {lean="none: thư viện này chưa có tìm kiếm theo chiều sâu"}
Trong một lần chạy @alg:gra-dfs-times, thời điểm phát hiện $d(u)$ và thời điểm kết thúc $f(u)$ là các giá trị được đặt ở các dòng 4 và 6. Khoảng của $u$ là $[d(u), f(u)]$. Các liên kết cha tạo thành rừng tìm kiếm, có các gốc là các đỉnh ở dòng 2. Một đỉnh $v$ là một hậu duệ của $u$ nếu đường đi theo các liên kết cha từ $v$ đi qua $u$, và khi đó $u$ là một tổ tiên của $v$. Mỗi đỉnh là hậu duệ của chính nó.
:::

Đỉnh $u$ màu trắng trước $d(u)$, màu xám từ $d(u)$ tới $f(u)$, và màu đen sau $f(u)$. Các đỉnh xám tại một thời điểm bất kỳ là các đỉnh có lời gọi visit đã bắt đầu và chưa kết thúc. Chúng tạo thành đường đi của rừng từ một gốc tới đỉnh hiện tại. Mỗi đỉnh được thăm một lần, và lời gọi $\mathrm{visit}(u)$ đọc danh sách của nó một lần, nên phép tìm kiếm mất $O(n + m)$ bước. $2n$ thời điểm là các số $1, \dots, 2n$, mỗi số được dùng một lần.

```go file=examples/D12/graphs/dfs.go region=dfs-times
func (g *Digraph) DFS() Search {
    n := g.N()
    s := Search{D: make([]int, n), F: make([]int, n), Parent: make([]int, n)}
    time := 0
    var visit func(u int)
    visit = func(u int) {
        time++
        s.D[u] = time // u turns grey
        for _, a := range g.Out[u] {
            if s.D[a.To] == 0 { // a.To is white
                s.Parent[a.To] = u
                visit(a.To)
            }
        }
        time++
        s.F[u] = time // u turns black
        s.Order = append(s.Order, u)
    }
    for u := range n {
        if s.D[u] == 0 {
            s.Parent[u] = -1
            visit(u)
        }
    }
    slices.Reverse(s.Order)
    return s
}
```

Danh sách `Order` thu thập các đỉnh khi chúng kết thúc và được đảo ngược ở cuối, nên nó chứa các đỉnh theo thứ tự giảm dần của $f$. @sec:gra-topological và @sec:gra-strong dùng thứ tự này.

Ví dụ xuyên suốt của mục này và của @sec:gra-strong có các đỉnh $a, \dots, h$ và các cung
$$
ab, \; ac, \; bc, \; bd, \; ca, \; de, \; ef, \; fd, \; gh, \; hg, \; he,
$$
trong đó $ab$ là cung $(a, b)$. Các danh sách theo thứ tự bảng chữ cái, và phép tìm kiếm bắt đầu tại $a$. Nó thăm $a, b, c$ và tìm thấy cung $ca$ tới đỉnh xám $a$. Sau đó $c$ kết thúc, $b$ đi tiếp tới $d, e, f$, và cứ thế. @fig:gra-dfs-intervals cho thấy các thời điểm. Đỉnh $a$ có khoảng $[1, 12]$, khoảng này chứa các khoảng của $b, c, d, e, f$. Một cây mới bắt đầu tại $g$ với $[13, 16]$.

::: figure fig:gra-dfs-intervals {fig=d12-gra-dfs-intervals width=0.9}
Các khoảng $[d(v), f(v)]$ của một lần tìm kiếm theo chiều sâu trên ví dụ xuyên suốt, trên một trục thời gian từ 1 tới 16. Khoảng của mỗi đỉnh nằm bên trong khoảng của nút cha của nó, và hai khoảng hoặc lồng nhau hoặc không giao nhau. Hai cây của rừng tìm kiếm có các gốc $a$ và $g$.
:::

::: lemma lem:gra-parenthesis (Bổ đề dấu ngoặc) {lean="none: phát biểu dùng các thời điểm phát hiện và kết thúc của một lần tìm kiếm theo chiều sâu, mà thư viện này chưa phát biểu"}
Trong một lần tìm kiếm theo chiều sâu, hai khoảng bất kỳ $[d(u), f(u)]$ và $[d(v), f(v)]$ hoặc không giao nhau hoặc một khoảng chứa khoảng kia. Khoảng của $v$ nằm bên trong khoảng của $u$ đúng khi $v$ là một hậu duệ của $u$.
:::

::: proof
Cho $d(u) < d(v)$. Nếu $d(v) < f(u)$, thì $v$ được phát hiện khi $u$ đang xám, tức là khi lời gọi $\mathrm{visit}(u)$ đang chạy. Vậy lời gọi $\mathrm{visit}(v)$ được thực hiện bên trong nó, và $v$ là một hậu duệ của $u$. Lời gọi bên trong này kết thúc trước, nên $f(v) < f(u)$ và khoảng của $v$ nằm bên trong khoảng của $u$. Nếu $d(v) > f(u)$, hai khoảng không giao nhau. Ngược lại, một hậu duệ $v$ của $u$ được phát hiện bên trong lời gọi $\mathrm{visit}(u)$, nên khoảng của nó nằm bên trong khoảng của $u$.
:::

Tên gọi đến từ việc viết “$(u$” tại $d(u)$ và “$u)$” tại $f(u)$: kết quả là một biểu thức dấu ngoặc đúng quy cách. Định lý tiếp theo cho biết những đỉnh nào cuối cùng nằm dưới $u$, qua các màu tại thời điểm $d(u)$.

::: theorem thm:gra-white-path (Định lý đường đi trắng) {lean="none: phát biểu dùng các thời điểm phát hiện và kết thúc của một lần tìm kiếm theo chiều sâu, mà thư viện này chưa phát biểu"}
Xét một lần tìm kiếm theo chiều sâu trên một đồ thị có hướng. Đỉnh $v$ là một hậu duệ của $u$ đúng khi, tại thời điểm $d(u)$, có một đường đi từ $u$ tới $v$ mà các đỉnh khác $u$ của nó đều màu trắng.
:::

::: proof
Cho $v$ là một hậu duệ của $u$. Mỗi đỉnh $w$ trên đường đi của rừng từ $u$ tới $v$ là một hậu duệ của $u$. Vậy $d(u) < d(w)$ với $w \ne u$ theo @lem:gra-parenthesis, và $w$ màu trắng tại thời điểm $d(u)$.

Ngược lại, cho $u = w_0, w_1, \dots, w_k = v$ là một đường đi có các đỉnh $w_1, \dots, w_k$ màu trắng tại thời điểm $d(u)$. Giả sử một $w_i$ nào đó không phải là hậu duệ của $u$, và lấy $i$ nhỏ nhất như vậy. Khi đó $i \ge 1$, và $w_{i-1}$ là một hậu duệ của $u$, nên $f(w_{i-1}) \le f(u)$. Lời gọi $\mathrm{visit}(w_{i-1})$ đọc cung $(w_{i-1}, w_i)$ trước khi nó kết thúc. Tại thời điểm đó $w_i$ hoặc đã được phát hiện hoặc được phát hiện ngay lúc đó, nên $d(w_i) < f(w_{i-1}) \le f(u)$. Ngoài ra $d(u) < d(w_i)$, vì $w_i$ màu trắng tại thời điểm $d(u)$. Vậy khoảng của $w_i$ giao khoảng của $u$ và bắt đầu muộn hơn. Theo @lem:gra-parenthesis, nó nằm bên trong, và $w_i$ là một hậu duệ của $u$, mâu thuẫn.
:::

## Bốn loại cung

Một lần tìm kiếm theo chiều sâu xếp mỗi cung của đồ thị vào một trong bốn lớp. **Phân loại cung** này là công cụ chính của các mục tiếp theo. Cho $(u, v)$ là một cung.

- Nó là một [cung cây]{.idx} nếu $v$ được phát hiện dọc theo nó, sao cho $\mathrm{parent}(v) = u$.
- Nó là một [cung ngược]{.idx} nếu $v$ là một tổ tiên của $u$.
- Nó là một [cung xuôi]{.idx} nếu $v$ là một hậu duệ của $u$ và cung không phải là cung cây.
- Nó là một [cung chéo]{.idx} nếu không đỉnh nào trong $u$ và $v$ là hậu duệ của đỉnh kia.

Màu của $v$ tại thời điểm $\mathrm{visit}(u)$ đọc cung cho biết lớp. Nếu $v$ màu trắng, cung là một cung cây. Nếu $v$ màu xám, thì $v$ nằm trên đường đi các đỉnh xám từ một gốc tới $u$, nên nó là một tổ tiên của $u$, và cung là một cung ngược. Nếu $v$ màu đen, thì $v$ đã kết thúc trước thời điểm này, nên $f(v) < f(u)$. Khi $d(u) < d(v)$, khoảng của $v$ nằm bên trong khoảng của $u$ và cung là một cung xuôi. Khi $d(v) < d(u)$, hai khoảng không giao nhau, nên $f(v) < d(u)$ và cung là một cung chéo. Các cung chéo luôn đi tới một đỉnh đã kết thúc sớm hơn.

Trong ví dụ xuyên suốt, các cung cây là $ab, bc, bd, de, ef, gh$, các cung ngược là $ca, fd, hg$, cung $ac$ là một cung xuôi, và $he$ là một cung chéo. @fig:gra-arc-classes vẽ chúng. Phương thức `Class` của gói Go cho lớp của một cung từ bốn thời điểm $d(u), f(u), d(v), f(v)$ và nút cha của $v$.

::: figure fig:gra-arc-classes {fig=d12-gra-arc-classes width=0.85}
Rừng tìm kiếm của ví dụ xuyên suốt với hai cây của nó. Các cung cây là nét liền màu đen. Các cung ngược $ca$, $fd$ và $hg$ là nét đứt có màu nhấn, cung xuôi $ac$ là nét chấm, và cung chéo $he$ màu xám. Mỗi đỉnh mang khoảng $d/f$ của nó.
:::

::: proposition prop:gra-back-arc (Chu trình và cung ngược) {lean="none: phát biểu dùng các cung ngược của một lần tìm kiếm theo chiều sâu, mà thư viện này chưa phát biểu"}
Một đồ thị có hướng có một chu trình đúng khi một lần tìm kiếm theo chiều sâu trên nó tìm thấy một cung ngược. Điều này đúng với mọi thứ tự của các đỉnh và của các danh sách.
:::

::: proof
Một cung ngược $(u, v)$ đi từ $u$ tới tổ tiên $v$ của nó, và $v \ne u$ vì không có khuyên. Đường đi của rừng từ $v$ tới $u$ và cung $(u, v)$ tạo thành một chu trình.

Ngược lại, cho $C$ là một chu trình, cho $v$ là đỉnh của $C$ mà phép tìm kiếm phát hiện đầu tiên, và cho $u$ là đỉnh đứng trước $v$ trên $C$. Tại thời điểm $d(v)$, đường đi dọc theo $C$ từ $v$ tới $u$ có mọi đỉnh khác $v$ màu trắng. Theo @thm:gra-white-path, $u$ là một hậu duệ của $v$. Vậy cung $(u, v)$ đi tới một tổ tiên của $u$, và nó là một cung ngược.
:::

Phương thức `HasCycle` chạy một lần tìm kiếm và tìm một cung ngược, trong $O(n + m)$ bước. Trong một đồ thị không có hướng, mọi cạnh của một lần tìm kiếm theo chiều sâu nối một tổ tiên với một hậu duệ (@prop:conn-dfs-ancestor). Khi có hướng, các cung chéo xuất hiện. Chúng chỉ đi từ một cây hoặc một nhánh sau tới một cây hoặc nhánh trước, không bao giờ theo chiều ngược lại.

::: pitfall pit:gra-grey-black (Đã thấy là chưa đủ)
Phép tìm kiếm của D1 chỉ đánh dấu một đỉnh là đã thấy hoặc chưa thấy. Để tìm chu trình, một phép tìm kiếm phải phân biệt các đỉnh xám với các đỉnh đen. Một cung tới một đỉnh đen không khép chu trình nào. Trong đồ thị có các cung $ab$, $ac$ và $cb$, phép tìm kiếm từ $a$ kết thúc $b$ và sau đó tìm thấy cung $cb$ tới đỉnh đen $b$. Nhưng đồ thị không có chu trình. Một phép thử “cung đi tới một đỉnh đã thấy” sẽ báo một chu trình ở đây.
:::

::: check chk:gra-dfs
1. Chạy @alg:gra-dfs-times trên đồ thị có các cung $(1, 2), (1, 3), (2, 4), (3, 4), (4, 1)$, với các danh sách theo thứ tự tăng dần. Cho các thời điểm của mỗi đỉnh.
2. Phân loại năm cung của lần tìm kiếm này.
3. Một cung chéo có thể đi từ $u$ tới $v$ với $d(u) < d(v)$ không?
:::
