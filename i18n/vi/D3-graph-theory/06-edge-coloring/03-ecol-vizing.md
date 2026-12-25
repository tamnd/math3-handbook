---
title: Định lý Vizing
source: content/D3-graph-theory/06-edge-coloring/03-ecol-vizing.md
source_hash: "c1e04b02"
translator: agent
reviewed_by: ""
---

Năm 1964, V. G. Vizing chứng minh rằng mọi đồ thị đơn đều có $\chi'(G) \le \Delta(G) + 1$ [@vizing1964]. D1 đã phát biểu định lý này (@thm:col-vizing). Ta chứng minh nó bằng lập luận của J. Misra và D. Gries năm 1992 [@misra1992], lập luận này cũng là một thuật toán. Như trong @sec:ecol-konig, ta tô từng cạnh một, giờ bằng $\Delta + 1$ màu $1, \dots, \Delta + 1$. Mỗi đỉnh có nhiều nhất $\Delta$ cạnh, nên tại mọi thời điểm mỗi đỉnh đều có một màu tự do. Khó khăn là một màu tự do tại $u$ và một màu tự do tại $v$ không nhất thiết trùng nhau, và lập luận đường đi của Kőnig hỏng khi không có hai phía.

## Quạt

::: definition def:ecol-fan (Quạt Vizing)
Cho $c$ là một cách tô màu cạnh bộ phận của $G$, và cho $uv_0$ là một cạnh chưa có màu. Một **quạt Vizing** tại $u$ là một dãy $v_0, v_1, \dots, v_k$ gồm các đỉnh kề khác nhau của $u$ sao cho với $1 \le i \le k$ cạnh $uv_i$ có màu, và màu này tự do tại $v_{i-1}$. Quạt là *tối đại* nếu không thể thêm đỉnh kề nào của $u$ vào cuối.
:::

::: lean def:ecol-fan
:::

@fig:ecol-fan cho một quạt với $k = 2$. Tìm một quạt tối đại là dễ. Bắt đầu với $v_0$. Chừng nào còn một cạnh $uw$, với $w$ chưa nằm trong quạt, có màu tự do tại đỉnh cuối, thêm $w$ vào.

::: figure fig:ecol-fan {fig=d3-ecol-fan width=0.5}
Một quạt $v_0, v_1, v_2$ tại $u$, với bốn màu và $\Delta = 3$. Cạnh $uv_0$ là nét đứt: nó chưa có màu. Các dấu ngoặc nhọn cho các màu tự do. Màu 1 của $uv_1$ tự do tại $v_0$, và màu 2 của $uv_2$ tự do tại $v_1$. Quạt là tối đại, vì màu duy nhất tự do tại $v_2$ là 1, và $uv_1$ đã nằm trong quạt.
:::

Quạt cho phép ta dời màu còn thiếu đi dọc theo nó. Mỗi cạnh của quạt nhận màu của cạnh tiếp theo.

::: lemma lem:ecol-fan-rotation (Phép xoay quạt) {lean="none: Mathlib has no partial edge colorings and no fans; the proof is long"}
Cho $v_0, \dots, v_k$ là một quạt tại $u$, và cho $d$ là một màu tự do tại $u$ và tại $v_k$. Tô $uv_{i-1}$ bằng màu cũ của $uv_i$ với $1 \le i \le k$, và tô $uv_k$ bằng màu $d$. Kết quả là một cách tô màu cạnh bộ phận trong đó $uv_0$ có màu, và không cạnh nào khác được thêm hay mất màu.
:::

@fig:ecol-rotation cho thấy một phép xoay. @exr:ecol-rotation yêu cầu bạn chứng minh bổ đề: kiểm tra các màu tại $u$, tại $v_0, \dots, v_{k-1}$ và tại $v_k$.

::: figure fig:ecol-rotation {fig=d3-ecol-rotation width=0.85}
Một phép xoay. Trước đó, màu 4 tự do tại $u$ và tại $v_2$. Sau đó, $uv_0$ có màu cũ 1 của $uv_1$, $uv_1$ có màu cũ 2 của $uv_2$, và $uv_2$ có màu 4.
:::

## Định lý

Nếu có một màu tự do tại $u$ và tại đỉnh cuối của một quạt tối đại, bổ đề tô được $uv_0$. Nếu không, trước hết một phép đổi trên đường đi làm cho một màu như vậy trở thành tự do.

::: theorem thm:ecol-misra-gries (Bước Misra-Gries) {lean="none: rests on the rotation of fans and the swap along alternating paths; the proof is long"}
Cho $G$ là một đồ thị có bậc lớn nhất $\Delta$, cho $c$ là một cách tô màu cạnh bộ phận của $G$ bằng $\Delta + 1$ màu, và cho $uv_0$ là một cạnh chưa có màu. Khi đó tồn tại một cách tô màu cạnh bộ phận bằng $\Delta + 1$ màu trong đó các cạnh có màu là các cạnh có màu của $c$ và cạnh $uv_0$.
:::

::: proof
Cho $F = v_0, \dots, v_k$ là một quạt tối đại tại $u$. Cho $c_0$ là một màu tự do tại $u$ và $d$ là một màu tự do tại $v_k$. Nếu $d$ tự do tại $u$, xoay $F$ theo @lem:ecol-fan-rotation.

Vậy giả sử $d$ không tự do tại $u$, và cho $uw$ là cạnh có màu $d$. Nếu $w$ không nằm trong $F$, ta có thể thêm nó vào cuối, vì $d$ tự do tại $v_k$. Vậy $w = v_{j+1}$ với một $j$ nào đó thỏa $0 \le j < k$, và $d$ tự do tại $v_j$ theo định nghĩa của quạt. Cho $P$ là đường đi $c_0 d$ từ $u$. Nó bắt đầu bằng cạnh $uv_{j+1}$. Đổi chỗ $c_0$ và $d$ trên $P$. Bây giờ $d$ tự do tại $u$.

Phép đổi chỉ thay đổi các cạnh của $P$, và chỉ các màu $c_0$ và $d$. Không cạnh nào của quạt có màu $c_0$, vì màu này tự do tại $u$. Vậy cạnh duy nhất của quạt bị thay đổi là $uv_{j+1}$, giờ có màu $c_0$. Việc một màu khác $c_0$ và $d$ có tự do tại một đỉnh hay không thì không thay đổi. Một đỉnh mà tại đó $d$ đã tự do có nhiều nhất một cạnh của $P$, nên nó là một đầu của $P$ hoặc không nằm trên $P$. Hai đầu của $P$ là $u$ và một đỉnh khác. Có hai trường hợp.

1. Đầu kia của $P$ không phải $v_j$. Khi đó $d$ vẫn tự do tại $v_j$, và $v_0, \dots, v_j$ vẫn là một quạt, vì các cạnh của nó giữ nguyên màu. Xoay nó theo @lem:ecol-fan-rotation, với màu $d$.
2. Đầu kia của $P$ là $v_j$. Khi đó $v_k$ không phải một đầu của $P$, vì $k \ne j$, nên $d$ vẫn tự do tại $v_k$. Đường đi tới $v_j$ bằng một cạnh màu $c_0$, vì $d$ đã tự do tại $v_j$. Sau phép đổi cạnh này có màu $d$, nên $c_0$ tự do tại $v_j$. Vậy màu mới $c_0$ của $uv_{j+1}$ tự do tại $v_j$, và $v_0, \dots, v_k$ vẫn là một quạt. Xoay nó với màu $d$.
:::

@fig:ecol-path-swap cho thấy trường hợp 1 với $j = 0$: đường đi từ $u$ kết thúc tại $z$, quạt co lại còn $v_0$, và phép xoay tô $uv_0$ bằng $d$.

::: figure fig:ecol-path-swap {fig=d3-ecol-path-swap width=0.85}
Phép đổi trên đường đi cho quạt của @fig:ecol-fan. Màu $c_0 = 3$ tự do tại $u$ và $d = 1$ tự do tại $v_2$, nhưng $d$ không tự do tại $u$. Phép đổi trên đường đi $u v_1 y z$ giải phóng $d$ tại $u$. Bây giờ $d$ tự do tại $v_0$, và $uv_0$ nhận màu 1.
:::

::: theorem thm:ecol-vizing (Định lý Vizing) {lean="none: thư viện này chỉ có cận dưới, chưa có cận trên của định lý"}
Mọi đồ thị đơn $G$ đều có $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
:::

::: proof
Cận dưới là @eq:col-index-lower. Với cận trên, bắt đầu khi chưa có cạnh nào được tô và áp dụng @thm:ecol-misra-gries một lần cho mỗi cạnh.
:::

Chứng minh cần một đồ thị đơn: quạt dùng các đỉnh kề khác nhau của $u$, mỗi đỉnh một cạnh. @sec:ecol-multigraphs chỉ ra rằng các đa đồ thị có thể cần nhiều màu hơn.

## Thuật toán

::: algorithm alg:ecol-misra-gries (Thuật toán Misra-Gries)
1. với lần lượt từng cạnh $uv$: dựng một quạt tối đại $v_0 = v, v_1, \dots, v_k$ tại $u$
2. cho $c_0$ là một màu tự do tại $u$ và $d$ là một màu tự do tại $v_k$; nếu $d$ không tự do tại $u$, đổi chỗ $c_0$ và $d$ trên đường đi $c_0 d$ từ $u$
3. cho $v_w$ là đỉnh đầu tiên của quạt mà tại đó $d$ tự do và sao cho $v_0, \dots, v_w$ vẫn là một quạt
4. xoay $v_0, \dots, v_w$ và tô $uv_w$ bằng màu $d$
:::

Chứng minh cho thấy bước 3 luôn tìm được một đỉnh. Trong `examples/D3/edgecolor`, chương trình gọi $c_0$ và $d$ bằng các tên `a` và `b`.

```go file=examples/D3/edgecolor/edgecolor.go region=misragries
u := e[0]
fan := []int{e[1]} // a maximal fan at u that starts with the uncolored edge uv
for grown := true; grown; {
    grown = false
    last := fan[len(fan)-1]
    for _, w := range g.Neighbors(u) {
        if x := c[u][w]; x != 0 && free(g, c, last, x) && !contains(fan, w) {
            fan, grown = append(fan, w), true
            break
        }
    }
}
a := freeColor(g, c, u, k)               // free at u
b := freeColor(g, c, fan[len(fan)-1], k) // free at the last vertex of the fan
if !free(g, c, u, b) {
    swapPath(g, c, u, b, a) // now b is free at u
}
w := -1 // the first fan vertex with b free that ends a fan
for i := range fan {
    if i > 0 && !free(g, c, fan[i-1], c[u][fan[i]]) {
        break // the edge colors of the fan were changed by the swap
    }
    if free(g, c, fan[i], b) {
        w = i
        break
    }
}
if w < 0 {
    panic("no fan vertex with the color free") // the proof of Vizing's theorem excludes this
}
for i := 0; i < w; i++ { // rotate: each fan edge takes the color of the next
    x := c[u][fan[i+1]]
    c[u][fan[i]], c[fan[i]][u] = x, x
}
c[u][fan[w]], c[fan[w]][u] = b, b
```

Một quạt có nhiều nhất $\Delta$ đỉnh, và một đường đi có nhiều nhất $n$ đỉnh. Misra và Gries chỉ ra rằng với các bảng thích hợp một bước mất thời gian $O(n)$, nên thuật toán mất thời gian $O(mn)$. Các phép thử chạy `MisraGries` trên 60 đồ thị ngẫu nhiên có tới 200 đỉnh, và trên đồ thị Petersen, $K_9$, $K_{10}$ và khối lập phương $Q_5$. Mỗi lần, `Proper` kiểm tra rằng kết quả là một cách tô màu cạnh bằng $\Delta + 1$ màu.

Thuật toán không quyết định được $\Delta$ màu có đủ hay không. Trên một đồ thị hai phía nó có thể dùng $\Delta + 1$ màu, trong khi @alg:ecol-bipartite dùng $\Delta$ màu. @sec:ecol-classes chỉ ra rằng bài toán quyết định này là khó.

::: check chk:ecol-vizing
1. Trong @fig:ecol-fan, vì sao $v_2$ không thể là đỉnh đầu tiên sau $v_0$ trong một quạt?
2. Trong chứng minh của @thm:ecol-misra-gries, vì sao đường đi $c_0 d$ từ $u$ bắt đầu bằng một cạnh màu $d$?
3. Chạy @alg:ecol-misra-gries bằng tay trên đường đi $P_3$ với hai cạnh của nó, và trên $K_3$.
:::
