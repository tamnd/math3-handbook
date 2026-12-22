---
title: "Nhân và định lý Galvin"
source: content/D3-graph-theory/07-list-coloring/06-lcol-galvin.md
source_hash: "8198996e"
translator: agent
reviewed_by: ""
---


Chương 6 đã tô màu các cạnh của một đồ thị hai phía $G$ bằng $\Delta(G)$ màu (@thm:ecol-konig). Điều đó có còn đúng với danh sách không? Năm 1979, Dinitz đặt câu hỏi này cho $K_{n,n}$, dưới dạng một câu hỏi về các bảng $n \times n$ với một danh sách gồm $n$ ký hiệu trong mỗi ô. Galvin đã trả lời nó năm 1995 [@galvin1995]. Chứng minh của ông kết hợp các định hướng với các cặp ghép ổn định của D1.

## Nhân

::: definition def:lcol-kernel (Nhân của một đồ thị có hướng)
Một **nhân** của một đồ thị có hướng $D$ là một tập $K$ các đỉnh có hai tính chất sau:

- $K$ là tập độc lập: không có cung nào nối hai đỉnh của $K$;
- mọi đỉnh nằm ngoài $K$ là đuôi của một cung có đầu nằm trong $K$.
:::

::: lean def:lcol-kernel
:::

::: definition def:lcol-kernel-perfect (Đồ thị có hướng hoàn hảo nhân)
Một đồ thị có hướng $D$ là **hoàn hảo nhân** nếu với mọi tập $S$ các đỉnh, đồ thị con $D[S]$ cảm sinh bởi $S$ có một nhân.
:::

::: lean def:lcol-kernel-perfect
:::

Không phải đồ thị có hướng nào cũng có nhân. @fig:lcol-kernel cho thấy tam giác có hướng. Một nhân có thể chứa nhiều nhất một đỉnh của nó, vì hai đỉnh bất kỳ đều được nối bởi một cung. Nhưng một đỉnh không nhận cung nào từ đỉnh mà nó trỏ tới. Đồ thị thứ hai có hai nhân. Một đồ thị có hướng không có chu trình có hướng là hoàn hảo nhân (@exr:lcol-acyclic-kernel). Chương 9 nghiên cứu các giải đấu, trong đó hai đỉnh bất kỳ đều được nối bởi một cung. Ở đó một nhân là một đỉnh nhận một cung từ mọi đỉnh khác, nên phần lớn các giải đấu không có nhân.

::: figure fig:lcol-kernel {fig=d3-lcol-kernel width=0.8}
Các nhân. (a) Tam giác có hướng không có nhân. (b) Một chu trình có hướng độ dài 6 với dây cung từ 0 tới 3. Tập được tô đặc $\{1, 3, 5\}$ là một nhân: nó độc lập, và mỗi đỉnh rỗng có một cung đi vào nó. Tập $\{0, 2, 4\}$ là nhân còn lại.
:::

Các nhân cho các cách tô màu theo danh sách, theo định lý tiếp theo. Nó mở rộng cận tham lam $|L(v)| > \deg^{+}_D(v)$ từ các định hướng không có chu trình có hướng sang mọi định hướng hoàn hảo nhân.

::: theorem thm:lcol-kernel-coloring (Các định hướng hoàn hảo nhân cho các cách tô màu theo danh sách) {lean="none: Mathlib has no kernels of directed graphs; the proof is long"}
Cho $D$ là một định hướng hoàn hảo nhân của một đồ thị $G$, và cho $L$ là một phép gán danh sách với $|L(v)| > \deg^{+}_D(v)$ với mọi đỉnh $v$. Khi đó $G$ có một $L$-tô màu.
:::

::: proof
Ta quy nạp theo số đỉnh. Một đồ thị không có đỉnh nào có cách tô màu rỗng. Trái lại, lấy một màu $\alpha$ trong một danh sách nào đó, và cho $S$ là tập các đỉnh có danh sách chứa $\alpha$. Tập $S$ khác rỗng. Cho $K$ là một nhân của $D[S]$. Cho mọi đỉnh của $K$ màu $\alpha$. Điều này được phép, vì $K$ độc lập trong $D[S]$, nên không có cạnh nào của $G$ nối hai đỉnh của $K$.

Bây giờ cho $G' = G - K$ với định hướng $D' = D - K$. Mọi đồ thị con cảm sinh của $D'$ là một đồ thị con cảm sinh của $D$, nên $D'$ lại là hoàn hảo nhân. Với $v \in S \setminus K$, cho $L'(v) = L(v) \setminus \{\alpha\}$, và với $v \notin S$, cho $L'(v) = L(v)$. Lấy $v \in S \setminus K$. Nó đã mất một màu. Nó cũng đã mất ít nhất một láng giềng ra, vì $K$ là một nhân của $D[S]$ và $v$ có một cung đi vào $K$. Vậy $|L'(v)| > \deg^{+}_{D'}(v)$ vẫn đúng. Một đỉnh nằm ngoài $S$ giữ nguyên danh sách của nó, và bậc ra của nó không tăng. Theo giả thiết quy nạp, $G'$ có một $L'$-tô màu. Không màu nào trong đó là $\alpha$, vì $\alpha$ không nằm trong danh sách $L'(v)$ nào. Vậy cách tô màu của $G'$ cùng với màu $\alpha$ trên $K$ tạo thành một $L$-tô màu của $G$.
:::

## Một định hướng của đồ thị đường

Cho $G$ là đồ thị hai phía với hai phía $X$ và $Y$. Đồ thị đường $L(G)$ của Chương 6 (@def:ecol-line-graph) có các cạnh của $G$ làm đỉnh, và hai cạnh kề nhau nếu chúng chung một đầu mút. Ta muốn một định hướng hoàn hảo nhân của $L(G)$ với các bậc ra nhỏ. Lấy một cách tô màu cạnh đúng $c$ của $G$ bằng các màu $1, \dots, \Delta$, cách tô này tồn tại theo @thm:ecol-konig. Hai cạnh kề nhau $e$ và $f$ chung đúng một đầu mút. Định hướng chúng như sau:

- nếu chúng chung một đầu mút $x \in X$, cung đi từ cạnh có màu nhỏ hơn tới cạnh có màu lớn hơn;
- nếu chúng chung một đầu mút $y \in Y$, cung đi từ cạnh có màu lớn hơn tới cạnh có màu nhỏ hơn.

Gọi định hướng này là $D_c$. Một cạnh $e = xy$ có màu $i$ có nhiều nhất $\Delta - i$ cạnh tại $x$ có màu lớn hơn, và nhiều nhất $i - 1$ cạnh tại $y$ có màu nhỏ hơn. Vậy
$$ \deg^{+}_{D_c}(e) \le (\Delta - i) + (i - 1) = \Delta - 1 . $$

::: lemma lem:lcol-stable-kernel (Các cặp ghép ổn định là nhân) {lean="none: needs stable matchings and kernels; the proof is long"}
Định hướng $D_c$ là hoàn hảo nhân.
:::

::: proof
Cho $S$ là một tập các cạnh của $G$. Ta tìm một nhân của $D_c[S]$ bằng một cặp ghép ổn định (@def:stable-matching). Các phần tử của $X$ là người đề nghị và các phần tử của $Y$ là người nhận. Mỗi $x$ xếp hạng các cạnh của $S$ tại $x$ theo màu của chúng, màu lớn nhất trước. Mỗi $y$ xếp hạng các cạnh của $S$ tại $y$ theo màu của chúng, màu nhỏ nhất trước. D1 cần hai phía có cùng kích thước và các danh sách đầy đủ. Vì vậy hãy thêm các phần tử mới vào phía nhỏ hơn cho tới khi hai phía có cùng kích thước. Rồi cho mỗi phần tử đặt các phần tử của phía kia mà nó chưa xếp hạng vào cuối danh sách của nó. Theo @thm:gale-shapley, có một cặp ghép ổn định $M$. Cho $K$ là tập các cạnh của $S$ nằm trong $M$.

Tập $K$ là một cặp ghép, nên không có hai cạnh nào của nó chung một đầu mút, và nó độc lập trong $D_c[S]$. Cho $e = xy$ là một cạnh của $S$ nằm ngoài $K$. Vì $M$ ổn định, $(x, y)$ không phải là một cặp chặn, nên $x$ thích bạn ghép của mình hơn $y$, hoặc $y$ thích bạn ghép của mình hơn $x$. Trong trường hợp thứ nhất, $y$ nằm trong phần đầu của danh sách của $x$, nên bạn ghép của $x$ được xếp trước $y$ ở đó. Như vậy bạn ghép cho một cạnh $f$ của $S$ tại $x$ có màu lớn hơn $e$. Khi đó $f \in K$, và $D_c$ có cung từ $e$ tới $f$. Trường hợp thứ hai tương tự, với một cạnh của $K$ tại $y$ có màu nhỏ hơn. Vậy $K$ là một nhân của $D_c[S]$.
:::

## Định lý Galvin

::: definition def:lcol-list-chromatic-index (Chỉ số sắc số danh sách)
**Chỉ số sắc số danh sách** $\operatorname{ch}'(G)$ của một đồ thị $G$ là số $k$ nhỏ nhất sao cho với mọi cách gán các danh sách kích thước $k$ cho các cạnh, các cạnh có một cách tô màu đúng từ danh sách của chúng. Như vậy $\operatorname{ch}'(G) = \operatorname{ch}(L(G))$.
:::

::: lean def:lcol-list-chromatic-index
:::

Các danh sách bằng nhau cho thấy $\operatorname{ch}'(G) \ge \chi'(G) \ge \Delta(G)$.

::: theorem thm:lcol-galvin (Định lý Galvin) {lean="none: rests on kernels and stable matchings; the proof is long"}
Mọi đồ thị hai phía $G$ đều thỏa mãn $\operatorname{ch}'(G) = \Delta(G)$.
:::

::: proof
Cận dưới $\operatorname{ch}'(G) \ge \Delta(G)$ đúng với mọi đồ thị. Với cận trên, lấy $c$ và $D_c$ như trên. Theo @lem:lcol-stable-kernel, $D_c$ là một định hướng hoàn hảo nhân của $L(G)$ với các bậc ra nhiều nhất là $\Delta - 1$. Các danh sách kích thước $\Delta$ dài hơn các bậc ra này, nên @thm:lcol-kernel-coloring cho một cách tô màu từ chúng.
:::

@fig:lcol-galvin cho thấy định hướng với $K_{3,3}$. Chứng minh của @thm:lcol-kernel-coloring là một thuật toán, và bổ đề tìm ra từng nhân.

::: figure fig:lcol-galvin {fig=d3-lcol-galvin width=0.8}
Định hướng của Galvin cho $K_{3,3}$. (a) Một cách tô màu đúng các cạnh bằng các màu 1, 2, 3. (b) Đồ thị đường, với cạnh $x_i y_j$ ở hàng $i$ và cột $j$. Trong một hàng, các cung đi tới các màu lớn hơn, và trong một cột, tới các màu nhỏ hơn, nên mỗi đỉnh có bậc ra 2. Ba cạnh có màu 3 được tô đặc. Chúng tạo thành một nhân, là cặp ghép ổn định trong đó mỗi $x_i$ thích các màu lớn hơn và mỗi $y_j$ thích các màu nhỏ hơn.
:::

::: algorithm alg:lcol-galvin (Tô màu cạnh theo danh sách của Galvin)
Đầu vào: một đồ thị hai phía $G$ và một danh sách kích thước $\Delta$ cho mỗi cạnh.

1. tô màu các cạnh bằng $1, \dots, \Delta$ theo @alg:ecol-bipartite, và cho $D_c$ là định hướng ở trên
2. chừng nào còn một cạnh chưa có màu, lấy một màu $\alpha$ từ danh sách của nó
3. cho $S$ là tập các cạnh chưa có màu có danh sách chứa $\alpha$
4. tìm một cặp ghép ổn định của $S$ trong đó mỗi $x$ thích các màu lớn hơn và mỗi $y$ thích các màu nhỏ hơn, và cho các cạnh của nó màu $\alpha$
5. loại bỏ $\alpha$ khỏi danh sách của các cạnh khác của $S$
:::

Trong `examples/D3/listcolor`, hàm `Galvin` chạy vòng lặp này, và hàm `Kernel` tìm cặp ghép ổn định bằng chương trình của D1 trong `examples/D1/galeshapley`:

```go file=examples/D3/listcolor/listcolor.go region=galvin
a := 0 // a color in the list of some edge without a color
for i := range edges {
    if col[i] == 0 && len(lists[i]) > 0 {
        a = lists[i][0]
        break
    }
}
if a == 0 {
    break
}
var S [][2]int // the edges without a color that have a in their lists
for i, e := range edges {
    if col[i] == 0 && contains(lists[i], a) {
        S = append(S, e)
    }
}
for _, e := range Kernel(left, c, S) { // a kernel of S gets the color a
    if e[0] > e[1] {
        e[0], e[1] = e[1], e[0]
    }
    col[index[e]] = a
}
for _, e := range S { // the rest of S loses a
    if i := index[e]; col[i] == 0 {
        lists[i] = without(lists[i], a)
    }
}
```

Các phép kiểm thử kiểm tra kết quả trên những đồ thị hai phía ngẫu nhiên với các danh sách ngẫu nhiên kích thước $\Delta$. Mỗi vòng tô màu ít nhất một cạnh, nên có nhiều nhất $m$ vòng của thuật toán Gale-Shapley.

Với $K_{n,n}$, định lý trả lời câu hỏi của Dinitz: mọi bảng $n \times n$ với các danh sách kích thước $n$ đều có một cách chọn là một hình vuông Latin theo các hàng và các cột. Bài báo của Galvin cũng bao quát các đa đồ thị hai phía [@galvin1995].

## Giả thuyết tô màu theo danh sách

Định lý Galvin nói rằng $\operatorname{ch}'(G) = \chi'(G)$ với các đồ thị hai phía. Chưa biết đồ thị nào mà hai số này khác nhau.

::: remark rem:lcol-list-conjecture (Giả thuyết tô màu theo danh sách)
Mọi đa đồ thị $G$ đều thỏa mãn $\operatorname{ch}'(G) = \chi'(G)$.
:::

Giả thuyết này còn mở. Cùng với định lý Vizing (@thm:ecol-vizing), nó sẽ cho $\operatorname{ch}'(G) \le \Delta(G) + 1$ với mọi đồ thị đơn, và ngay cả cận yếu hơn này cũng chưa được chứng minh. Với đỉnh, khoảng cách có thể lớn (@thm:lcol-bipartite-not-choosable), nhưng với các đồ thị đường, chưa biết khoảng cách nào.

::: check chk:lcol-galvin
1. Tìm một nhân của đường đi có hướng $1 \to 2 \to 3 \to 4$. Nó có duy nhất không?
2. Trong định hướng $D_c$, vì sao một cạnh có màu $\Delta$ không có láng giềng ra nào tại đầu mút của nó trong $X$?
3. Vì sao chứng minh của @thm:lcol-kernel-coloring cần một nhân của $D[S]$, mà không phải một nhân của $D$?
:::
