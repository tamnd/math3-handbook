---
title: Định lý tô màu cạnh của Kőnig
source: content/D3-graph-theory/06-edge-coloring/02-ecol-konig.md
source_hash: "3400f676"
translator: agent
reviewed_by: ""
---

D1 đã tô màu các cạnh của $K_{3,3}$ bằng ba màu (@ex:col-index-examples), và Chương 3 đã chia các cạnh của mọi đồ thị hai phía $k$-chính quy thành $k$ cặp ghép hoàn hảo (@thm:fctr-regular-bipartite). Năm 1916, D. Kőnig chứng minh rằng mọi đồ thị hai phía chỉ cần $\Delta$ màu [@konig1916]. Ta đưa ra hai chứng minh. Chứng minh thứ nhất tô từng cạnh một và là một thuật toán. Chứng minh thứ hai quy về trường hợp chính quy.

## Tô màu bộ phận và màu tự do

Một [cách tô màu cạnh bộ phận]{.idx} bằng $k$ màu gán cho một số cạnh một màu trong $\{1, \dots, k\}$, sao cho hai cạnh đã tô có chung một đầu nhận hai màu khác nhau. Một màu là *tự do* tại một đỉnh $v$ nếu không cạnh đã tô nào tại $v$ có màu đó. Nếu $v$ có bậc nhiều nhất là $k$ và có một cạnh tại $v$ chưa có màu, thì có ít nhất một màu tự do tại $v$.

Cho $\alpha$ và $\beta$ là hai màu. Các cạnh có hai màu này tạo thành một đồ thị con trong đó mỗi đỉnh có bậc nhiều nhất là 2, nên mỗi thành phần liên thông là một đường đi hoặc một chu trình với các màu luân phiên. Các thành phần này chính là các xích Kempe của D1 (@def:col-kempe-chain), giờ dành cho cạnh. Nếu $\beta$ tự do tại $v$ còn $\alpha$ thì không, thành phần chứa $v$ là một đường đi có $v$ là một đầu, gọi là *đường đi $\alpha\beta$ từ $v$*. Đổi chỗ $\alpha$ và $\beta$ trên một đường đi như vậy lại cho một cách tô màu cạnh bộ phận. Mỗi đỉnh trong của đường đi giữ một cạnh mỗi màu, còn hai đầu mất một màu và nhận màu kia. Sau phép đổi, $\alpha$ tự do tại $v$.

## Định lý

::: theorem thm:ecol-konig (Định lý tô màu cạnh của Kőnig) {lean="none: Mathlib has no chromatic index; the swap along alternating paths is long"}
Mọi đồ thị hai phía $G$ đều có $\chi'(G) = \Delta(G)$.
:::

::: proof
Cận dưới $\chi'(G) \ge \Delta(G)$ là @eq:col-index-lower. Với cận trên, cho $\Delta = \Delta(G)$. Ta tô từng cạnh một bằng các màu $1, \dots, \Delta$ và giữ cho cách tô bộ phận luôn đúng. Cho $uv$ là một cạnh chưa có màu. Đỉnh $u$ có nhiều nhất $\Delta - 1$ cạnh đã tô, nên có một màu $\alpha$ tự do tại $u$. Tương tự có một màu $\beta$ tự do tại $v$. Nếu $\alpha$ cũng tự do tại $v$, tô $uv$ bằng màu $\alpha$.

Trường hợp ngược lại, cho $P$ là đường đi $\alpha\beta$ từ $v$. Các cạnh của nó có các màu $\alpha, \beta, \alpha, \dots$ theo thứ tự này tính từ $v$. Viết $P = x_0 x_1 \dots x_r$ với $x_0 = v$. Đỉnh $x_i$ nằm cùng phía với $v$ khi $i$ chẵn và cùng phía với $u$ khi $i$ lẻ. Nếu $u = x_i$, thì $i$ lẻ và cạnh $x_{i-1} x_i$ có màu $\alpha$, vì $i - 1$ chẵn. Nhưng $\alpha$ tự do tại $u$. Vậy $u$ không nằm trên $P$. Đổi chỗ $\alpha$ và $\beta$ trên $P$. Bây giờ $\alpha$ tự do tại $v$, và nó vẫn tự do tại $u$. Tô $uv$ bằng màu $\alpha$.
:::

@fig:ecol-konig cho thấy một bước. Chứng minh này cũng đúng cho các đa đồ thị hai phía, vì nó chỉ dùng các màu tại mỗi đỉnh.

::: figure fig:ecol-konig {fig=d3-ecol-konig width=0.85}
Một bước của chứng minh. Màu 1 tự do tại $u$ và màu 2 tự do tại $v$. Đường đi từ $v$ theo các màu 1 và 2 không thể tới $u$, và phép đổi giải phóng màu 1 tại $v$.
:::

::: algorithm alg:ecol-bipartite (Thuật toán tô màu cạnh của Kőnig)
1. với lần lượt từng cạnh $uv$: cho $\alpha$ là một màu tự do tại $u$ và $\beta$ là một màu tự do tại $v$, trong các màu $1, \dots, \Delta$
2. nếu $\alpha$ không tự do tại $v$, đổi chỗ $\alpha$ và $\beta$ trên đường đi $\alpha\beta$ từ $v$
3. tô $uv$ bằng màu $\alpha$
:::

Trong `examples/D3/edgecolor`, cách tô màu là một ma trận `c` với `c[u][v]` là màu của cạnh $uv$, và 0 nghĩa là chưa có màu. Hàm `swapPath` đi theo đường đi từ `v`.

```go file=examples/D3/edgecolor/edgecolor.go region=bipartite
u, v := e[0], e[1]
a := freeColor(g, c, u, k) // free at u, since uv has no color yet
b := freeColor(g, c, v, k) // free at v
if !free(g, c, v, a) {
    swapPath(g, c, v, a, b) // the ab-path from v cannot reach u
}
c[u][v], c[v][u] = a, a
```

Một đường đi có nhiều nhất $n$ đỉnh. Với một bảng cho biết, với mỗi đỉnh và mỗi màu, cạnh có màu đó, một bước mất thời gian $O(n)$, và cả thuật toán mất thời gian $O(mn)$. Các phép thử tô màu các đồ thị hai phía ngẫu nhiên có tới 120 đỉnh và kiểm tra kết quả bằng `Proper`.

## Chứng minh thứ hai nhờ một đồ thị chứa nó và chính quy

::: proof
Ta chứng minh $\chi'(G) \le \Delta$ cho một đồ thị hai phía $G$ với hai phía $X$ và $Y$ theo một cách thứ hai. Thêm các đỉnh cô lập vào phía nhỏ hơn, để $|X| = |Y|$. Mỗi cạnh có một đầu trong $X$ và một đầu trong $Y$, nên
$$ \sum_{x \in X} d(x) = m = \sum_{y \in Y} d(y) . $$
Giả sử có một đỉnh của $X$ có bậc nhỏ hơn $\Delta$. Khi đó tổng trên $X$ nhỏ hơn $\Delta |X|$, nên tổng trên $Y$ cũng nhỏ hơn $\Delta |Y|$, và có một đỉnh của $Y$ có bậc nhỏ hơn $\Delta$. Nối hai đỉnh này bằng một cạnh mới, cạnh này có thể song song với một cạnh cũ. Lặp lại cho tới khi mọi đỉnh có bậc $\Delta$. Kết quả là một đa đồ thị hai phía $\Delta$-chính quy $H$ chứa $G$. Theo @thm:fctr-regular-bipartite, định lý vẫn đúng cho đa đồ thị, các cạnh của $H$ chia thành $\Delta$ cặp ghép hoàn hảo. Thu hẹp chúng về $G$ ta được $\Delta$ cặp ghép phủ các cạnh của $G$.
:::

Chứng minh thứ hai dùng định lý Hall, thông qua @thm:fctr-regular-bipartite. Chứng minh thứ nhất cho một thuật toán và không cần định lý nào về cặp ghép. Mỗi chứng minh cho thêm một sự kiện về cặp ghép.

::: corollary cor:ecol-regular-bipartite (Một cặp ghép đi qua các đỉnh có bậc lớn nhất) {lean="none: rests on Kőnig's line coloring theorem"}
Mọi đồ thị hai phía $G$ có ít nhất một cạnh đều có một cặp ghép phủ mọi đỉnh có bậc $\Delta(G)$. Các cạnh của nó chia thành $\Delta(G)$ cặp ghép như vậy.
:::

::: proof
Tô màu các cạnh bằng $\Delta = \Delta(G)$ màu theo @thm:ecol-konig. Một đỉnh bậc $\Delta$ gặp $\Delta$ cạnh có các màu khác nhau, nên nó gặp mọi lớp màu. Vậy mỗi lớp trong $\Delta$ lớp màu là một cặp ghép phủ mọi đỉnh có bậc $\Delta$.
:::

Với một đồ thị hai phía $k$-chính quy, hệ quả này cho lại @thm:fctr-regular-bipartite: mỗi lớp màu là một cặp ghép hoàn hảo.

::: check chk:ecol-konig
1. Trong chứng minh của @thm:ecol-konig, vì sao có một màu tự do tại $u$, dù $u$ có thể có bậc $\Delta$?
2. Vì sao chứng minh này hỏng với tam giác $K_3$? Tính hai phía được dùng ở đâu?
3. Tô màu các cạnh của khối lập phương $Q_3$ bằng ba màu.
:::
