---
title: Định lý Brooks
source: content/D3-graph-theory/05-vertex-coloring/02-vcol-brooks.md
source_hash: "0e895322"
translator: agent
reviewed_by: ""
---

D1 đã phát biểu định lý Brooks (@thm:brooks): một đồ thị liên thông $G$ không phải đồ thị đầy đủ và không phải chu trình lẻ có $\chi(G) \le \Delta(G)$. D1 đã chứng minh trường hợp đồ thị có một đỉnh bậc nhỏ hơn $\Delta(G)$ (@prop:col-brooks-nonregular). Chứng minh đó tô màu tham lam theo thứ tự khoảng cách giảm dần tới đỉnh $r$ đó, với $r$ cuối cùng. Mỗi đỉnh khác $r$ có một đỉnh kề gần $r$ hơn, đỉnh này đứng sau, nên nhiều nhất $\Delta - 1$ đỉnh kề của nó được tô trước nó. Đỉnh $r$ có ít hơn $\Delta$ đỉnh kề. Bây giờ ta chứng minh trường hợp chính quy, với chứng minh mà L. Lovász đưa ra năm 1975 [@lovasz1975].

## Hai đỉnh kề cùng một màu

Trong một đồ thị $\Delta$-chính quy, đỉnh cuối cùng $x$ của một thứ tự bất kỳ có $\Delta$ đỉnh kề đã được tô, nên hai trong số chúng phải dùng chung một màu. Ý tưởng của Lovász là tô trước hai đỉnh kề không kề nhau $y$ và $z$ của $x$, cả hai bằng màu 1. Các đỉnh khác đi theo thứ tự khoảng cách giảm dần tới $x$ trong $G - y - z$, đồ thị này phải liên thông.

::: lemma lem:vcol-lovasz-triple (Bộ ba Lovász) {lean="none: needs 2-connectivity and a long case split"}
Cho $G$ là một đồ thị 2-liên thông, $\Delta$-chính quy với $\Delta \ge 3$ và không đầy đủ. Khi đó $G$ có một đỉnh $x$ với hai đỉnh kề $y$ và $z$ sao cho $y$ và $z$ không kề nhau và $G - y - z$ liên thông.
:::

::: proof
Trước hết giả sử $G$ là 3-liên thông. Đồ thị liên thông và không đầy đủ, nên nó có hai đỉnh ở khoảng cách 2, với một đường đi $y x z$ giữa chúng. Khi đó $y$ và $z$ không kề nhau, và $G - y - z$ liên thông vì $\kappa(G) \ge 3$.

Bây giờ giả sử $\kappa(G) = 2$. Khi đó có một đỉnh $x$ sao cho $G - x$ có một [[cut-vertex|đỉnh cắt]]: lấy $x$ trong một tập tách gồm hai đỉnh. Đồ thị $G - x$ liên thông, vì $G$ là 2-liên thông, và nó có bậc nhỏ nhất ít nhất $\Delta - 1 \ge 2$. Theo @thm:kcon-block-tree nó có ít nhất hai khối lá $B_1$ và $B_2$, và theo @exr:kcon-leaf-block mỗi khối lá là 2-liên thông. Cho $c_i$ là đỉnh cắt của $G - x$ trong $B_i$. Nếu $x$ không có đỉnh kề nào trong $B_i - c_i$, thì $c_i$ sẽ tách $B_i - c_i$ khỏi phần còn lại của $G$, và $G$ sẽ không là 2-liên thông. Vậy $x$ có một đỉnh kề $y \in B_1 - c_1$ và một đỉnh kề $z \in B_2 - c_2$.

Các đỉnh $y$ và $z$ không kề nhau, vì một cạnh giữa chúng sẽ nằm trong một khối của $G - x$, mà $y$ và $z$ nằm trong hai khối khác nhau và không phải là đỉnh cắt. Đồ thị $B_1 - y$ liên thông và chứa $c_1$, vì $B_1$ là 2-liên thông, và tương tự $B_2 - z$ liên thông và chứa $c_2$. Vậy xóa $y$ và $z$ khỏi $G - x$ để lại một đồ thị liên thông. Cuối cùng, $x$ có bậc $\Delta \ge 3$, nên nó có một đỉnh kề khác $y$ và $z$, và $G - y - z$ liên thông.
:::

::: theorem thm:vcol-brooks (Định lý Brooks) {lean="none: Brooks's theorem is not in Mathlib; the proof is long"}
Cho $G$ là một đồ thị liên thông không phải đồ thị đầy đủ và không phải chu trình lẻ. Khi đó $\chi(G) \le \Delta(G)$.
:::

::: proof
Cho $\Delta = \Delta(G)$. Nếu $\Delta \le 2$, thì $G$ là một đường đi hoặc một chu trình chẵn, vì nó liên thông, không đầy đủ và không phải chu trình lẻ. Khi đó $\chi(G) \le 2 = \Delta$, trừ khi $G$ là $K_1$ hoặc $K_2$, mà hai đồ thị này đầy đủ. Vậy cho $\Delta \ge 3$. Nếu $G$ không chính quy, @prop:col-brooks-nonregular cho kết quả. Vậy cho $G$ là $\Delta$-chính quy.

Giả sử $G$ có một đỉnh cắt $v$. Cho $C_1, \dots, C_t$ là các thành phần liên thông của $G - v$, với $t \ge 2$, và cho $G_i = G[C_i \cup \{v\}]$. Trong $G_i$ đỉnh $v$ có ít hơn $\Delta$ đỉnh kề, vì nó có đỉnh kề trong mỗi $C_j$. Tô màu tham lam $G_i$ theo thứ tự khoảng cách giảm dần tới $v$, với $v$ cuối cùng. Như trong @prop:col-brooks-nonregular, cách này dùng nhiều nhất $\Delta$ màu. Đặt lại tên các màu trong mỗi $G_i$ sao cho $v$ nhận màu 1. Các cách tô màu khớp nhau tại $v$, và không có cạnh nào nối hai $C_i$ khác nhau, nên gộp lại chúng tô $G$ bằng $\Delta$ màu.

Bây giờ cho $G$ là 2-liên thông. Lấy $x, y, z$ như trong @lem:vcol-lovasz-triple. Sắp thứ tự các đỉnh như sau. Đầu tiên là $y$ và $z$. Tiếp theo là các đỉnh của $G - y - z$ theo thứ tự khoảng cách giảm dần tới $x$ trong $G - y - z$, khoảng cách này hữu hạn vì đồ thị này liên thông. Đỉnh $x$ đứng cuối cùng. Thuật toán tham lam cho $y$ và $z$ màu 1, vì chúng không kề nhau. Một đỉnh $v \notin \{x, y, z\}$ có một đỉnh kề trên một đường đi ngắn nhất tới $x$ trong $G - y - z$, và đỉnh kề này đứng sau $v$. Vậy nhiều nhất $\Delta - 1$ đỉnh kề của $v$ được tô trước $v$, và $v$ nhận một màu nhiều nhất là $\Delta$. Trong $\Delta$ đỉnh kề của $x$ có $y$ và $z$ cùng màu, nên chúng dùng nhiều nhất $\Delta - 1$ màu. Vậy $x$ cũng nhận một màu nhiều nhất là $\Delta$.
:::

Điều này chứng minh @thm:brooks của D1. @fig:vcol-brooks cho thấy thứ tự này trên đồ thị Petersen, một đồ thị 3-liên thông. Một đỉnh $x$ bất kỳ và hai đỉnh kề của nó đều dùng được làm bộ ba, vì đồ thị Petersen không có tam giác.

::: figure fig:vcol-brooks {fig=d3-vcol-brooks width=0.8}
Thứ tự Lovász trên đồ thị Petersen. (a) Các đỉnh $y$ và $z$ đứng đầu. Các đỉnh khác đi theo thứ tự khoảng cách giảm dần tới $x$ trong $G - y - z$, dọc theo cây tìm kiếm nét đậm, và $x$ đứng cuối cùng. Các số cho vị trí trong thứ tự. (b) Thuật toán tham lam theo thứ tự này cho $y$ và $z$ màu 1, và ba màu là đủ.
:::

## Thuật toán

Chứng minh là một thuật toán. Nó cần một phép tìm kiếm theo chiều rộng, một phép kiểm tra đỉnh cắt và, trong trường hợp 2-liên thông, một phép tìm bộ ba.

::: algorithm alg:vcol-brooks (Một cách tô bằng $\Delta$ màu)
1. nếu $G$ đầy đủ hoặc là một chu trình lẻ, dừng; nếu $\Delta \le 2$, tô bằng hai màu
2. nếu một đỉnh $r$ có bậc nhỏ hơn $\Delta$: tô màu tham lam theo thứ tự khoảng cách giảm dần tới $r$, với $r$ cuối cùng
3. nếu $G$ có một đỉnh cắt $v$: tô mỗi $G[C_i \cup \{v\}]$ với $v$ cuối cùng như ở bước 2, và đặt lại tên các màu sao cho $v$ có màu 1 trong tất cả các đồ thị đó
4. ngược lại, tìm $x, y, z$ như trong @lem:vcol-lovasz-triple, và tô màu tham lam theo thứ tự $y$, $z$, rồi $G - y - z$ theo khoảng cách giảm dần tới $x$, với $x$ cuối cùng
:::

Trong `examples/D3/coloring`, hàm `farFirst` trả về các đỉnh của một phép tìm kiếm theo chiều rộng theo thứ tự ngược, với gốc cuối cùng. Trong trường hợp cuối, `Brooks` thử mọi bộ ba, và bổ đề cho thấy một bộ ba thành công.

```go file=examples/D3/coloring/coloring.go region=brooks
for r := 0; r < n; r++ {
    if g.Degree(r) < delta { // not regular: color r last
        return d1col.Greedy(g, farFirst(g, r, make([]bool, n)))
    }
}
for v := 0; v < n; v++ {
    if !connectedWithout(g, v) { // a cut vertex
        return byCutVertex(g, v)
    }
}
for x := 0; x < n; x++ { // 2-connected and regular
    nb := g.Neighbors(x)
    for i, y := range nb {
        for _, z := range nb[i+1:] {
            if !g.HasEdge(y, z) && connectedWithout(g, y, z) {
                gone := make([]bool, n)
                gone[y], gone[z] = true, true
                order := append([]int{y, z}, farFirst(g, x, gone)...)
                return d1col.Greedy(g, order) // y and z get color 0
            }
        }
    }
}
```

Các phép thử chạy `Brooks` trên các đồ thị ngẫu nhiên, các đồ thị chính quy ngẫu nhiên, các siêu lập phương, đồ thị Petersen và một đồ thị 4-chính quy có một đỉnh cắt, và kiểm tra từng cách tô màu. Việc tìm bộ ba tốn $O(n \Delta^2 (n + m))$ bước; có thể làm trong thời gian tuyến tính (@exr:vcol-lovasz-paper).

::: pitfall pit:vcol-brooks-chi (Nói chung cận Brooks cách xa $\chi$)
Định lý Brooks cải thiện cận tham lam đúng một màu. Nó không nói gì về các đồ thị có $\chi$ nhỏ hơn $\Delta$ nhiều. Hình sao $K_{1,n}$ có $\Delta = n$ và $\chi = 2$. Để có một cận tốt, hãy thử độ suy biến của @thm:vcol-szekeres-wilf trước.
:::

::: check chk:vcol-brooks
1. Vì sao chứng minh cần $y$ và $z$ không kề nhau, và vì sao $G - y - z$ phải liên thông?
2. Trong $K_{3,3}$, hãy tìm một bộ ba $x, y, z$ như trong @lem:vcol-lovasz-triple. Thuật toán tham lam cho gì theo thứ tự của chứng minh?
3. Chứng minh dùng điều $G$ không phải chu trình lẻ ở đâu? Nó dùng điều $G$ không đầy đủ ở đâu?
:::
