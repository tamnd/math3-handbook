---
title: "Đường đi ngắn nhất và cung âm"
source: content/D12-algorithms/06-graph-algorithms/05-gra-bellman-ford.md
source_hash: "ec4dc53c"
translator: agent
reviewed_by: ""
---

Bây giờ mỗi cung $(u, v)$ có một trọng số $w(u, v)$, một số thực có thể âm. Một trọng số âm là một khoản lợi: một khoản hoàn tiền trên một tuyến đường, hay một chuỗi đổi tiền kết thúc với nhiều tiền hơn lúc bắt đầu. Trọng số của một hành trình là tổng các trọng số của các cung của nó.

::: definition def:gra-shortest-weight (Trọng số đường đi ngắn nhất)
Trong một đồ thị có hướng có trọng số, **trọng số đường đi ngắn nhất** $\delta(u, v)$ là cận dưới đúng của các trọng số của các hành trình từ $u$ tới $v$. Nó bằng $\infty$ nếu $v$ không tới được từ $u$, và bằng $-\infty$ nếu có các hành trình có trọng số nhỏ tùy ý. Một **chu trình âm** là một chu trình có trọng số âm. Một hành trình từ $u$ tới $v$ có trọng số $\delta(u, v)$ là một đường đi ngắn nhất.
:::

::: lean def:gra-shortest-weight
:::

Một hành trình đi qua một đỉnh của một chu trình âm có thể đi vòng quanh chu trình đó $k$ lần, và trọng số của nó tiến tới $-\infty$ khi $k$ tăng. Vậy $\delta(u, v) = -\infty$ khi một hành trình từ $u$ tới $v$ gặp một chu trình âm. Ngược lại, $\delta(u, v)$ là trọng số của một đường đi. Một hành trình lặp lại một đỉnh chứa một hành trình đóng, và hành trình đóng này tách thành các chu trình. Các chu trình này gặp hành trình, nên trọng số của chúng ít nhất là 0, và việc cắt bỏ hành trình đóng không làm tăng trọng số. Có hữu hạn đường đi, nên trọng số nhỏ nhất đạt được. Nói riêng, một đường đi ngắn nhất có nhiều nhất $n - 1$ cung.

Một phần của một đường đi ngắn nhất là một đường đi ngắn nhất. Nếu $\delta(s, v)$ hữu hạn và đường đi $s = v_0, \dots, v_k = v$ có trọng số $\delta(s, v)$, thì phần tới $v_i$ có trọng số $\delta(s, v_i)$. Một hành trình nhẹ hơn tới $v_i$, tiếp theo bởi phần còn lại của đường đi, sẽ là một hành trình nhẹ hơn tới $v$.

## Phép nới lỏng

Các thuật toán cho một nguồn $s$ giữ một ước lượng $D(v)$ của $\delta(s, v)$ và một cha $P(v)$ cho mỗi đỉnh. Chúng bắt đầu với $D(s) = 0$, $D(v) = \infty$ với $v \ne s$, và không có cha. Sau đó chúng chỉ thay đổi các ước lượng bằng một bước.

::: definition def:gra-relax (Phép nới lỏng)
**Phép nới lỏng** cung $(u, v)$ là bước: nếu $D(u) + w(u, v) < D(v)$, đặt $D(v) = D(u) + w(u, v)$ và $P(v) = u$.
:::

::: lean def:gra-relax
:::

D1 nới lỏng các cạnh theo cùng cách trong thuật toán Dijkstra (@alg:dijkstra, dòng 5). Các thuật toán chỉ khác nhau ở thứ tự của các phép nới lỏng.

::: proposition prop:gra-relaxation (Các tính chất của phép nới lỏng) {lean="none: thư viện này chỉ có phần 1, chưa có phần 2 về việc nới các cung của một đường đi ngắn nhất theo thứ tự"}
Bắt đầu với các ước lượng ở trên và nới lỏng các cung theo thứ tự bất kỳ. Khi đó:

1. mỗi $D(v)$ hữu hạn là trọng số của một hành trình từ $s$ tới $v$, nên $D(v) \ge \delta(s, v)$ tại mọi thời điểm, và một khi $D(v) = \delta(s, v)$ thì nó không thay đổi nữa;
2. giả sử không có chu trình âm nào tới được từ $s$, và cho $s = v_0, v_1, \dots, v_k$ là một đường đi ngắn nhất; nếu các cung $(v_0, v_1), (v_1, v_2), \dots, (v_{k-1}, v_k)$ được nới lỏng theo thứ tự này, có thể xen giữa là các phép nới lỏng khác, thì sau đó $D(v_k) = \delta(s, v_k)$.
:::

::: proof
Với khẳng định thứ nhất, dùng quy nạp theo số phép nới lỏng. Lúc bắt đầu, $D(s) = 0$ là trọng số của hành trình độ dài 0. Một phép nới lỏng đặt $D(v) = D(u) + w(u, v)$, trọng số của một hành trình tới $u$ tiếp theo bởi cung $(u, v)$. Một ước lượng chỉ giảm xuống, và nó không bao giờ xuống dưới $\delta(s, v)$, nên nó giữ nguyên ở $\delta(s, v)$ một khi đã tới đó.

Với khẳng định thứ hai, không có chu trình âm nào tới được, nên $\delta(s, s) = 0 = D(s)$, và $D(s)$ giữ nguyên bằng 0. Sau phép nới lỏng của $(v_{i-1}, v_i)$, ta có $D(v_i) \le D(v_{i-1}) + w(v_{i-1}, v_i)$. Theo quy nạp theo $i$, tại thời điểm đó $D(v_{i-1}) = \delta(s, v_{i-1})$, và phần của đường đi tới $v_i$ là một đường đi ngắn nhất. Vậy $D(v_i) \le \delta(s, v_i)$, và khẳng định thứ nhất cho dấu bằng, và dấu bằng này được giữ nguyên.
:::

Thuật toán Dijkstra chạy được trên các đồ thị có hướng với $w \ge 0$. Chứng minh của @thm:dijkstra-correct đúng nguyên văn khi thay các cạnh bằng các cung. Với một cung âm, nó thất bại.

::: pitfall pit:gra-dijkstra-negative (Thuật toán Dijkstra với một cung âm)
Lấy các cung $sa$ có trọng số 2, $sb$ có trọng số 3 và $ba$ có trọng số $-2$. Thuật toán Dijkstra đưa $s$ vào $F$, rồi $a$ với $D(a) = 2$, rồi $b$. Cung $ba$ không được nới lỏng, vì $a$ đã ở trong $F$. Vậy $D(a) = 2$, nhưng $\delta(s, a) = 1$. Quy tắc “một đỉnh trong $F$ là cuối cùng” cần các trọng số $w \ge 0$. Cộng một hằng số $c$ vào mọi trọng số không giúp được gì: một đường đi có $k$ cung được thêm $kc$, nên các đường đi có ít cung được ưu tiên.
:::

## Thuật toán Bellman-Ford

**Thuật toán Bellman-Ford** nới lỏng mọi cung trong mỗi lượt. Một đường đi ngắn nhất có nhiều nhất $n - 1$ cung, và lượt $i$ nới lỏng cung thứ $i$ của nó, nên $n - 1$ lượt là đủ khi không có chu trình âm. Một lượt $n$ vẫn còn làm giảm một ước lượng cho thấy một chu trình âm.

::: algorithm alg:gra-bellman-ford (Thuật toán Bellman-Ford)
Đầu vào: một đồ thị có hướng có trọng số và một đỉnh $s$.

1. đặt $D(s) = 0$, $D(v) = \infty$ với $v \ne s$, và không có cha
2. với $\mathrm{pass} = 1, 2, \dots, n$:
3. $\quad$ với mỗi đỉnh $u$ có $D(u) < \infty$, nới lỏng mỗi cung $(u, v)$
4. $\quad$ nếu không ước lượng nào thay đổi trong lượt này, trả về $D$ và $P$
5. báo rằng có một chu trình âm tới được từ $s$
:::

```go file=examples/D12/graphs/shortest.go region=bellman-ford
func (g *Digraph) BellmanFord(s int) (dist, parent []int, ok bool) {
    n := g.N()
    dist, parent = make([]int, n), make([]int, n)
    for v := range n {
        dist[v], parent[v] = Inf, -1
    }
    dist[s] = 0
    for pass := 1; pass <= n; pass++ {
        changed := false
        for u := range n {
            if dist[u] == Inf {
                continue
            }
            for _, a := range g.Out[u] {
                if dist[u]+a.W < dist[a.To] { // relax the arc (u, a.To)
                    dist[a.To] = dist[u] + a.W
                    parent[a.To] = u
                    changed = true
                }
            }
        }
        if !changed {
            return dist, parent, true
        }
    }
    return dist, parent, false // pass n changed an estimate: a negative cycle
}
```

::: theorem thm:gra-bellman-ford (Thuật toán Bellman-Ford là đúng) {lean="none: thư viện này có phép nới lỏng, nhưng không có các lượt của thuật toán Bellman-Ford"}
Cho $G$ có $n$ đỉnh, $m$ cung và các trọng số, và cho $s$ là một đỉnh. Nếu không có chu trình âm nào tới được từ $s$, thì @alg:gra-bellman-ford trả về $D(v) = \delta(s, v)$ với mọi đỉnh $v$, và các cha cho các đường đi ngắn nhất. Nếu có một chu trình âm tới được từ $s$, thuật toán báo nó. Thuật toán mất $O(n(n + m))$ bước.
:::

::: proof
Một lượt trong đó không ước lượng nào thay đổi để mọi ước lượng như cũ, nên mọi lượt sau đó cũng không thay đổi gì. Giả sử không có chu trình âm nào tới được. Mỗi $v$ có $\delta(s, v) < \infty$ có một đường đi ngắn nhất với nhiều nhất $n - 1$ cung. Lượt $i$ nới lỏng mọi cung, nên nó nới lỏng cung thứ $i$ của đường đi này sau các cung trước đó. Theo @prop:gra-relaxation, $D(v) = \delta(s, v)$ sau lượt $n - 1$. Các đỉnh mà $s$ không tới được giữ $D(v) = \infty = \delta(s, v)$. Vậy lượt $n$ không thay đổi gì, và thuật toán trả về muộn nhất là ở lượt $n$. Tại thời điểm đó $D(v) = \delta(s, v)$, dù nó trả về sớm hay không. Với $v \ne s$ có $D(v)$ hữu hạn, phép nới lỏng cuối cùng đã thay đổi $D(v)$ cho $D(v) = D(P(v)) + w(P(v), v)$, nên các cha lần ngược một đường đi ngắn nhất về $s$.

Bây giờ giả sử chu trình $v_0, v_1, \dots, v_k = v_0$ có trọng số âm và tới được từ $s$. Giả sử một lượt nào đó không thay đổi gì. Khi đó $D(v) \le D(u) + w(u, v)$ với mọi cung có $D(u) < \infty$. Vì $D(s) = 0$, mọi đỉnh mà $s$ tới được khi đó có ước lượng hữu hạn, trong đó có các đỉnh của chu trình. Cộng các bất đẳng thức $D(v_i) \le D(v_{i-1}) + w(v_{i-1}, v_i)$ với $i = 1, \dots, k$. Các tổng của $D$ ở hai vế bằng nhau, nên $0 \le w(v_0, \dots, v_k) < 0$, một mâu thuẫn. Vậy mọi lượt đều thay đổi một ước lượng, và dòng 5 báo chu trình. Mỗi lượt đọc mọi danh sách trong $O(n + m)$ bước, và có nhiều nhất $n$ lượt.
:::

@fig:gra-bellman-ford cho thấy một lần chạy với các đỉnh theo thứ tự $s, a, b, c, d$. Lượt 1 đã dùng cung âm $ba$, và lượt 3 không thay đổi gì. Chu trình $b, a, c, d, b$ có trọng số $-3 + 3 - 1 + 2 = 1$, nên không có chu trình âm.

::: figure fig:gra-bellman-ford {fig=d12-gra-bellman-ford width=0.95}
Trái: một đồ thị với nguồn $s$ và cung âm $ba$ có trọng số $-3$. Phải: các ước lượng $D$ sau mỗi lượt, khi các lượt nới lỏng các danh sách của $s, a, b, c, d$ theo thứ tự này. Các ô đã thay đổi được tô bóng. Lượt 3 không thay đổi gì, và cột cuối là $\delta(s, \cdot)$. Các cung của cây đường đi ngắn nhất có màu nhấn.
:::

Thứ tự của các cung trong một lượt ảnh hưởng tới tốc độ, không ảnh hưởng tới tính đúng. Trong một đồ thị không chu trình, các cung theo một thứ tự tôpô của các đuôi của chúng chỉ cần một lượt: đây là @alg:gra-dag-paths, trong $O(n + m)$ bước. Phương thức `BellmanFord` trả về sớm, nên trên nhiều đồ thị nó cần ít hơn $n$ lượt rất nhiều.

::: check chk:gra-bellman-ford
1. Chạy @alg:gra-bellman-ford trên các cung $sa$ có trọng số 2, $sb$ có trọng số 3 và $ba$ có trọng số $-2$. Nó thực hiện bao nhiêu lượt?
2. Chạy nó trên các cung $ab$ có trọng số 1 và $ba$ có trọng số $-2$, với nguồn $a$. Nó báo gì, và sau lượt nào?
3. Tại sao một đỉnh mà $s$ không tới được không bao giờ tham gia vào một phép nới lỏng?
:::
