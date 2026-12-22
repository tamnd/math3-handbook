---
title: Các cận và độ suy biến
source: content/D3-graph-theory/05-vertex-coloring/01-vcol-degeneracy.md
source_hash: "f1799e2c"
translator: agent
reviewed_by: ""
---

Ta nhắc lại các cận của D1. Với mọi đồ thị $G$ có $n$ đỉnh,
$$ \omega(G) \le \chi(G) \qquad \text{và} \qquad \frac{n}{\alpha(G)} \le \chi(G) \le \Delta(G) + 1 . $$ {#eq:vcol-bounds}
Các cận dưới đến từ @prop:col-lower-bounds, và cận trên đến từ tô màu tham lam theo một thứ tự bất kỳ (@thm:greedy-bound). Cận trên dùng bậc lớn nhất, nên chỉ một đỉnh bậc cao cũng làm nó yếu đi. Một hình sao $K_{1,n}$ có $\Delta = n$ và $\chi = 2$. Một cận tốt hơn nhìn vào thứ tự mà thuật toán tham lam tô các đỉnh.

## Độ suy biến

Thuật toán tham lam cho mỗi đỉnh màu nhỏ nhất mà các đỉnh kề đứng trước nó không dùng. Vậy một đỉnh có nhiều nhất $d$ đỉnh kề đứng trước nhận một màu nhiều nhất là $d + 1$. Ta muốn một thứ tự trong đó mọi đỉnh có ít đỉnh kề đứng trước.

::: definition def:vcol-degenerate (Đồ thị suy biến và số tô màu)
Cho $d \ge 0$. Một đồ thị $G$ là $d$-suy biến, một **đồ thị suy biến** với cận $d$, nếu mọi đồ thị con của $G$ có ít nhất một đỉnh đều có một đỉnh bậc nhiều nhất $d$. [Độ suy biến]{.idx} của $G$ là số $d$ nhỏ nhất sao cho $G$ là $d$-suy biến. **Số tô màu** $\operatorname{col}(G)$ là số $k$ nhỏ nhất sao cho các đỉnh của $G$ có một thứ tự trong đó mỗi đỉnh có ít hơn $k$ đỉnh kề đứng trước nó.
:::

::: lean def:vcol-degenerate
:::

Một rừng là 1-suy biến, vì mọi rừng có một cạnh đều có một lá. Một đồ thị $d$-chính quy không phải là $(d-1)$-suy biến, vì toàn bộ đồ thị có bậc nhỏ nhất $d$. Trong định nghĩa, chỉ cần kiểm tra các [[induced-subgraph|đồ thị con cảm sinh]]: một đồ thị con $H$ có các bậc bằng hoặc nhỏ hơn các bậc của $G[V(H)]$. Vậy độ suy biến là giá trị lớn nhất của $\delta(H)$ trên các đồ thị con cảm sinh $H$ của $G$.

Thứ tự mà số tô màu đòi hỏi được dựng từ cuối lên. Lấy một đỉnh có bậc nhỏ nhất và đặt nó cuối cùng. Xóa nó đi, lấy một đỉnh có bậc nhỏ nhất trong phần còn lại, và đặt nó ngay trước đỉnh cuối. Tiếp tục cho tới khi không còn đỉnh nào.

::: algorithm alg:vcol-smallest-last (Thứ tự nhỏ nhất sau cùng)
1. cho $H = G$, và cho $i = n$
2. khi $H$ còn đỉnh: chọn một đỉnh $v$ có bậc nhỏ nhất trong $H$, đặt $v_i = v$, xóa $v$ khỏi $H$, và giảm $i$ đi 1
3. trả về thứ tự $v_1, \dots, v_n$, và bậc lớn nhất mà một đỉnh được chọn có vào lúc nó được chọn
:::

Chương trình `Degeneracy` trong `examples/D3/coloring` đi theo các bước này. Nó giữ các bậc trong phần còn lại, và cập nhật bậc của các đỉnh kề sau mỗi lần xóa.

```go file=examples/D3/coloring/coloring.go region=degeneracy
n := g.N()
deg := g.Degrees()
gone := make([]bool, n)
order = make([]int, n)
for i := n - 1; i >= 0; i-- {
    v := -1 // a vertex of least degree among those left
    for u := 0; u < n; u++ {
        if !gone[u] && (v < 0 || deg[u] < deg[v]) {
            v = u
        }
    }
    d = max(d, deg[v])
    gone[v] = true
    order[i] = v
    for _, w := range g.Neighbors(v) {
        if !gone[w] {
            deg[w]--
        }
    }
}
return order, d
```

Việc tìm $v$ mất $n$ bước, nên chương trình chạy trong thời gian $O(n^2 + m)$. Các ngăn chứa đỉnh theo bậc cho thời gian $O(n + m)$.

::: theorem thm:vcol-szekeres-wilf (Szekeres và Wilf) {lean="none: the smallest-last order is an algorithm, and its link to induced subgraphs is a long proof"}
Cho $G$ có ít nhất một đỉnh, và cho $d$ là bậc lớn nhất mà một đỉnh có vào lúc @alg:vcol-smallest-last chọn nó. Khi đó $d = \max_H \delta(H)$, trên các đồ thị con cảm sinh $H$ của $G$. Mỗi đỉnh có nhiều nhất $d$ đỉnh kề đứng trước nó trong thứ tự, và
$$ \chi(G) \le \operatorname{col}(G) = 1 + \max_{H} \delta(H) . $$ {#eq:vcol-szekeres-wilf}
:::

::: proof
Cho $d_v$ là bậc của $v$ vào lúc thuật toán chọn $v$, và cho $d$ là giá trị lớn nhất của các $d_v$. Vào lúc đó, các đỉnh còn lại là $v$ và các đỉnh đứng trước $v$ trong thứ tự. Vậy $d_v$ là số đỉnh kề của $v$ đứng trước $v$. Mỗi đỉnh có nhiều nhất $d$ đỉnh kề đứng trước, nên $\operatorname{col}(G) \le d + 1$.

Tập các đỉnh còn lại vào lúc $v$ được chọn cảm sinh một đồ thị con $H$ với $\delta(H) = d_v$, vì $v$ có bậc nhỏ nhất trong $H$. Vậy $d \le \max_H \delta(H)$.

Bây giờ lấy một thứ tự bất kỳ và một đồ thị con cảm sinh $H$ bất kỳ. Cho $u$ là đỉnh cuối cùng của $H$ trong thứ tự. Tất cả $\deg_H(u) \ge \delta(H)$ đỉnh kề của $u$ trong $H$ đứng trước $u$. Vậy mọi thứ tự đều có một đỉnh với ít nhất $\max_H \delta(H)$ đỉnh kề đứng trước, và $\operatorname{col}(G) \ge 1 + \max_H \delta(H) \ge d + 1$. Ba số này bằng nhau. Cuối cùng, thuật toán tham lam theo một thứ tự mà mỗi đỉnh có ít hơn $k$ đỉnh kề đứng trước dùng nhiều nhất $k$ màu, nên $\chi(G) \le \operatorname{col}(G)$.
:::

@fig:vcol-degeneracy cho thấy thứ tự này với một đồ thị nhỏ. Đồ thị có một đồ thị con với bậc nhỏ nhất 2, một tam giác, và không có đồ thị con nào với bậc nhỏ nhất 3. Vậy nó là 2-suy biến, và thuật toán tham lam theo thứ tự này dùng ba màu.

::: figure fig:vcol-degeneracy {fig=d3-vcol-degeneracy width=1.0}
Thứ tự nhỏ nhất sau cùng của một đồ thị 2-suy biến có bảy đỉnh. (a) Chỉ số của mỗi đỉnh cho vị trí của nó trong thứ tự, và các số trong các hình tròn là các màu tham lam. (b) Các đỉnh theo thứ tự, với mỗi cạnh là một cung. Không đỉnh nào có nhiều hơn hai cung về bên trái.
:::

Cận này không bao giờ tệ hơn cận tham lam, vì $\delta(H) \le \Delta(G)$. Với một hình sao nó cho 2, giá trị chính xác. Các đồ thị phẳng là 5-suy biến, vì mọi đồ thị phẳng đều có một đỉnh bậc nhiều nhất 5, và vì thế $\chi \le 6$ với chúng. Đây là @prop:col-six-colors của D1.

::: example ex:vcol-degeneracy-values (Một vài độ suy biến)
1. Một cây có ít nhất hai đỉnh có độ suy biến 1, nên $\operatorname{col} = 2 = \chi$.
2. Hình lập phương $Q_3$ là 3-chính quy, nên độ suy biến của nó là 3 và $\operatorname{col}(Q_3) = 4$, trong khi $\chi(Q_3) = 2$.
3. Đồ thị hai phía đầy đủ $K_{m,n}$ với $m \le n$ có độ suy biến $m$. Một đồ thị con có $a$ đỉnh ở phía nhỏ và $b$ đỉnh ở phía lớn có bậc nhỏ nhất nhiều nhất là $\min(a, b) \le m$.
:::

Vậy $\operatorname{col}(G)$ có thể cách xa $\chi(G)$, nhưng nó dễ tính.

## Đồ thị khoảng

Với một số đồ thị, một thứ tự tốt cho đúng sắc số. Ví dụ đầu tiên đến từ việc xếp lịch.

::: definition def:vcol-interval (Đồ thị khoảng)
Một **đồ thị khoảng** là một đồ thị có các đỉnh là các khoảng đóng $[a_v, b_v]$ của đường thẳng thực, hai đỉnh kề nhau khi hai khoảng giao nhau.
:::

::: lean def:vcol-interval
:::

Hai bài giảng trùng thời gian cần hai phòng khác nhau, nên số phòng ít nhất là sắc số của đồ thị khoảng.

::: proposition prop:vcol-interval (Đồ thị khoảng cần $\omega$ màu) {lean="none: Mathlib has no interval graphs and no greedy coloring in a given order"}
Sắp thứ tự các khoảng của một đồ thị khoảng $G$ theo đầu mút trái của chúng. Thuật toán tham lam theo thứ tự này dùng $\omega(G)$ màu, nên $\chi(G) = \omega(G)$.
:::

::: proof
Cho $I = [a, b]$ là một khoảng, và cho $J = [a', b']$ là một đỉnh kề đứng trước. Khi đó $a' \le a$, và $J$ giao $I$, nên $b' \ge a$. Vậy $J$ chứa điểm $a$. Mọi đỉnh kề đứng trước của $I$ đều chứa $a$, và $I$ cũng vậy. Các khoảng có chung một điểm thì đôi một kề nhau, nên $I$ và các đỉnh kề đứng trước của nó tạo thành một clique. Chúng có nhiều nhất $\omega(G)$ đỉnh, nên $I$ có nhiều nhất $\omega(G) - 1$ đỉnh kề đứng trước và nhận một màu nhiều nhất là $\omega(G)$. Cùng với @eq:vcol-bounds, $\chi(G) = \omega(G)$.
:::

Các đồ thị con cảm sinh của một đồ thị khoảng là các đồ thị khoảng, nên chúng cũng cần đúng $\omega$ màu. Mục 5.7 đặt tên cho tính chất này.

::: check chk:vcol-degeneracy
1. Độ suy biến và số tô màu của $K_n$, của bánh xe $W_n$ và của đồ thị Petersen là bao nhiêu?
2. Một đồ thị có $n$ đỉnh và là $d$-suy biến. Vì sao nó có nhiều nhất $dn$ cạnh?
3. Năm bài giảng diễn ra trong các khoảng thời gian $[1, 4]$, $[2, 6]$, $[3, 5]$, $[5, 8]$ và $[7, 9]$. Chúng cần bao nhiêu phòng?
:::
