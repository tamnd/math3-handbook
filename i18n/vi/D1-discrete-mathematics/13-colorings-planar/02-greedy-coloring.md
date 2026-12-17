---
title: Thuật toán tham lam và cận Δ + 1
source: content/D1-discrete-mathematics/13-colorings-planar/02-greedy-coloring.md
source_hash: "f991b6e8"
translator: agent
reviewed_by: ""
---

Các cận dưới của mục trước cần một lập luận về mọi cách tô màu. Một cận trên chỉ cần một cách tô màu, và cách dễ nhất để tìm một cách tô là tô lần lượt từng đỉnh và không bao giờ quay lại. Đây là **tô màu tham lam**: mỗi đỉnh lần lượt nhận màu nhỏ nhất mà không đỉnh kề nào đã được tô của nó có.

## Thuật toán

Ta viết $\Delta(G)$ cho bậc lớn nhất của một đỉnh của $G$. Các đỉnh được lấy theo một thứ tự $v_1, v_2, \dots, v_n$ mà ta cố định từ trước, và các màu là các số nguyên dương.

::: algorithm alg:greedy-coloring (Tô màu tham lam)
Đầu vào: một đồ thị $G$ và một thứ tự $v_1, \dots, v_n$ của các đỉnh của nó.

1. với $i$ từ 1 tới $n$:
2. $\quad$ cho $U$ là tập các màu của các đỉnh kề của $v_i$ trong số $v_1, \dots, v_{i-1}$
3. $\quad$ $c(v_i) \gets$ số nguyên dương nhỏ nhất không nằm trong $U$
4. trả về $c$
:::

Bản Go dưới đây đánh số các đỉnh và các màu từ 0, nên các màu của nó là $0, 1, \dots$ chứ không phải $1, 2, \dots$. Một đỉnh bậc $d$ có nhiều nhất $d$ đỉnh kề đã được tô, nên một trong các màu $0, \dots, d$ còn trống, và slice `used` có $d + 1$ vị trí.

```go file=examples/D1/coloring/coloring.go region=greedy
c := make([]int, g.N())
for v := range c {
    c[v] = -1 // not colored yet
}
for _, v := range order {
    used := make([]bool, g.Degree(v)+1) // colors 0..deg(v) suffice
    for _, u := range g.Neighbors(v) {
        if c[u] >= 0 && c[u] < len(used) {
            used[c[u]] = true
        }
    }
    k := 0
    for used[k] { // the least free color
        k++
    }
    c[v] = k
}
return c
```

Mỗi đỉnh xem các đỉnh kề của nó một lần, nên khối lượng công việc là một hằng số nhân với $n + m$, trong đó $m$ là số cạnh. Chương 16 làm cho phép đếm số bước này chính xác.

::: theorem thm:greedy-bound (Cận tham lam)
Với mọi thứ tự của các đỉnh, @alg:greedy-coloring trả về một cách tô màu $G$ bằng nhiều nhất $\Delta(G) + 1$ màu. Nói riêng $\chi(G) \le \Delta(G) + 1$.
:::

::: proof
Khi thuật toán tô $v_i$, nó cho $v_i$ một màu mà không đỉnh kề nào đứng trước có. Lấy một cạnh $v_i v_j$ với $i < j$. Khi $v_j$ được tô, $v_i$ là một đỉnh kề đứng trước, nên $c(v_j) \ne c(v_i)$. Vậy $c$ là một cách tô màu. Tập $U$ ở bước 2 có nhiều nhất $\deg(v_i) \le \Delta(G)$ phần tử, nên một trong các số $1, \dots, \Delta(G) + 1$ không nằm trong $U$, và màu trống nhỏ nhất không vượt quá $\Delta(G) + 1$.
:::

::: lean thm:greedy-bound
:::

Cận này đạt được. Đồ thị đầy đủ $K_n$ có $\Delta = n - 1$ và $\chi = n$. Một chu trình lẻ có $\Delta = 2$ và, như Mục 3 cho thấy, $\chi = 3$. Với nhiều đồ thị nó rất xa giá trị thật: một hình sao có $n - 1$ lá có $\Delta = n - 1$ và $\chi = 2$.

## Thứ tự có ảnh hưởng

Thuật toán tham lam có thể làm tốt hoặc làm tệ trên cùng một đồ thị, như @fig:greedy-order cho thấy.

::: figure fig:greedy-order {fig=d1-greedy-order width=1.0}
Đồ thị vương miện trên tám đỉnh: $a_i$ được nối với $b_j$ khi $i \ne j$. Các số nhỏ màu xám cho thứ tự của các đỉnh. (a) Theo thứ tự $a_1, b_1, a_2, b_2, \dots$ mỗi cặp $a_i, b_i$ nhận một màu mới, và thuật toán tham lam dùng 4 màu. (b) Theo thứ tự $a_1, \dots, a_4, b_1, \dots, b_4$ thuật toán tham lam dùng 2 màu.
:::

::: example ex:col-crown (Đồ thị vương miện)
Đồ thị vương miện trên $2m$ đỉnh có các đỉnh $a_1, \dots, a_m$ và $b_1, \dots, b_m$, và một cạnh $a_i b_j$ với mỗi $i \ne j$. Nó là đồ thị hai phía, nên sắc số của nó là 2. Theo thứ tự $a_1, b_1, a_2, b_2, \dots, a_m, b_m$ thuật toán tham lam cho $a_i$ và $b_i$ màu $i$. Để thấy điều này, giả sử nó đúng với các cặp đứng trước $i$. Khi đó $a_i$ thấy các màu $1, \dots, i - 1$ trên $b_1, \dots, b_{i-1}$, nên nó nhận màu $i$, và $b_i$ thấy cùng các màu đó trên $a_1, \dots, a_{i-1}$ và cũng nhận màu $i$. Vậy thuật toán tham lam dùng $m$ màu trong khi 2 màu là đủ.
:::

Một thứ tự tệ có thể làm thuật toán tham lam dùng nhiều màu hơn mức cần rất nhiều, nhưng luôn có một thứ tự tốt.

::: proposition prop:col-good-order (Có một thứ tự tốt)
Mỗi đồ thị $G$ có một thứ tự các đỉnh mà với nó @alg:greedy-coloring dùng đúng $\chi(G)$ màu.
:::

::: proof
Cho $k = \chi(G)$ và cố định một cách tô màu $c$ bằng $k$ màu. Sắp xếp các đỉnh sao cho mọi đỉnh có màu 1 theo $c$ đứng đầu, rồi tới mọi đỉnh có màu 2, và cứ thế. Ta chứng minh rằng thuật toán tham lam cho mỗi đỉnh $v$ một màu không vượt quá $c(v)$. Giả sử điều này đúng với mọi đỉnh đứng trước $v$, và cho $c(v) = j$. Các đỉnh kề của $v$ được tô trước $v$ có màu theo $c$ nhỏ hơn $j$, vì lớp của $v$ là một tập độc lập. Theo giả thiết, thuật toán tham lam đã cho chúng các màu trong $\{1, \dots, j - 1\}$. Vậy nhiều nhất $j - 1$ màu bị chặn đối với $v$, và màu trống nhỏ nhất không vượt quá $j$. Do đó thuật toán tham lam dùng nhiều nhất $k$ màu, và nó không thể dùng ít hơn, vì $k = \chi(G)$.
:::

Chứng minh này không giúp được gì trong thực tế, vì nó bắt đầu từ một cách tô màu tốt nhất. Chưa biết phương pháp nhanh nào tìm được sắc số của mọi đồ thị, và Chương 16 gọi tên lớp các bài toán khó như vậy. Điều ta có thể làm là thử các thứ tự thường cho kết quả tốt.

## Thứ tự Welsh-Powell

Một đỉnh có bậc lớn khó tô nếu tô muộn, khi nhiều đỉnh kề của nó đã có màu. Năm 1967 D. Welsh và M. Powell đề xuất tô các đỉnh theo thứ tự bậc giảm dần [@welsh1967].

```go file=examples/D1/coloring/coloring.go region=welshpowell
order := make([]int, g.N())
for v := range order {
    order[v] = v
}
slices.SortStableFunc(order, func(u, v int) int {
    return g.Degree(v) - g.Degree(u) // larger degree first
})
return order
```

::: proposition prop:col-welsh-powell (Cận Welsh-Powell)
Cho các đỉnh được sắp xếp sao cho $\deg(v_1) \ge \deg(v_2) \ge \dots \ge \deg(v_n)$. Khi đó thuật toán tham lam theo thứ tự này dùng nhiều nhất
$$ \max_{1 \le i \le n} \min\bigl(\deg(v_i) + 1, \; i\bigr) $$ {#eq:col-welsh-powell}
màu. Vậy $\chi(G)$ không vượt quá số này.
:::

::: proof
Khi $v_i$ được tô, tập $U$ ở bước 2 có nhiều nhất $\deg(v_i)$ phần tử, và cũng có nhiều nhất $i - 1$ phần tử, vì chỉ có $i - 1$ đỉnh đứng trước $v_i$. Vậy $c(v_i) \le \min(\deg(v_i), i - 1) + 1$, và đó là số hạng ứng với $i$ trong @eq:col-welsh-powell.
:::

Cận này không bao giờ tệ hơn $\Delta(G) + 1$, và nó tốt hơn khi ít đỉnh có bậc lớn. Một hình sao có $n - 1$ lá cho $\max(\min(n, 1), \min(2, 2), \dots) = 2$. Với bánh xe $W_5$ các bậc là $5, 3, 3, 3, 3, 3$, các số hạng là $1, 2, 3, 4, 4, 4$, và cận là 4, bằng $\chi(W_5)$. @exr:col-random-orders thử nhiều thứ tự ngẫu nhiên.

::: pitfall pit:col-greedy-optimal (Thuật toán tham lam cho một cận trên, không cho đáp số)
Số màu mà thuật toán tham lam dùng là một cận trên của $\chi(G)$, và không hơn. Khi thuật toán tham lam theo một thứ tự nào đó dùng 5 màu, không suy ra được $\chi(G) = 5$. Để chứng minh $\chi(G) \ge 5$ bạn cần một lập luận riêng, chẳng hạn một clique cỡ 5.
:::

::: check chk:col-greedy
1. Chạy thuật toán tham lam trên đường đi có các đỉnh $1, 2, 3, 4$ (các cạnh $12, 23, 34$) theo thứ tự $1, 4, 2, 3$. Nó dùng bao nhiêu màu? Hãy cho một thứ tự dùng 2 màu.
2. @thm:greedy-bound cho gì với đồ thị Petersen, trong đó mỗi đỉnh có bậc 3?
3. Một đồ thị có các bậc $6, 6, 2, 2, 2, 2, 2, 2$. @eq:col-welsh-powell cho cận nào?
:::
