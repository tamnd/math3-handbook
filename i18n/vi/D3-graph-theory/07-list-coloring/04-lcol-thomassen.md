---
title: "Định lý Thomassen"
source: content/D3-graph-theory/07-list-coloring/04-lcol-thomassen.md
source_hash: "bd887f06"
translator: agent
reviewed_by: ""
---


D1 đã chứng minh rằng mọi đồ thị phẳng đều 5-tô màu được (@thm:five-color). Chứng minh đó tô lại màu một xích Kempe, và một phép tô lại màu kiểu này cần cùng một bộ màu ở mọi nơi. Với danh sách, nó thất bại. Năm 1994, Thomassen tìm ra một chứng minh bằng quy nạp [@thomassen1994] không cần tô lại màu. Mẹo của nó là chứng minh một phát biểu mạnh hơn, mà các điều kiện thêm vào của nó làm cho phép quy nạp chạy được.

## Các gần tam giác phân

Ta dùng các đồ thị phẳng đã vẽ như trong D1 (@def:plane-graph, @def:face), và một số sự kiện mà Chương 12 giải thích đầy đủ. Mọi đồ thị phẳng đã vẽ đơn có ít nhất ba đỉnh là một đồ thị con bao trùm của một tam giác phân phẳng, tức là một đồ thị phẳng đã vẽ đơn trong đó mọi mặt được bao bởi một tam giác. Một chu trình của một đồ thị phẳng đã vẽ là một đa giác hay đường cong khép kín, và theo định lý đường cong Jordan (@thm:col-jordan) nó có một phần trong và một phần ngoài.

::: definition def:lcol-near-triangulation (Gần tam giác phân) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
Một **gần tam giác phân** là một đồ thị phẳng đã vẽ có ít nhất ba đỉnh, trong đó mọi mặt khác mặt ngoài được bao bởi một tam giác. Mặt ngoài của nó phải được bao bởi một chu trình $C$, gọi là [chu trình ngoài]{.idx}. Các đỉnh không nằm trên $C$ là các đỉnh trong. Một [dây cung]{.idx} của $C$ là một cạnh nối hai đỉnh của $C$ và không phải là một cạnh của $C$.
:::

Một tam giác phân phẳng là một gần tam giác phân có chu trình ngoài là một tam giác. @fig:lcol-near-triangulation cho thấy một gần tam giác phân có bảy đỉnh trên chu trình ngoài và ba đỉnh trong. Nó có một dây cung.

::: figure fig:lcol-near-triangulation {fig=d3-lcol-near-triangulation width=0.42}
Một gần tam giác phân. Chu trình ngoài $v_1 v_2 \dots v_7$ được vẽ đậm, các đỉnh trong là $a$, $b$ và $c$, và mọi mặt trong đều là tam giác. Các đỉnh $v_1$ và $v_2$ đã có màu. Cạnh nét đứt $v_3 v_6$ là một dây cung.
:::

Phép quy nạp dùng hai sự kiện suy ra từ định lý đường cong Jordan. Ta dùng chúng mà không chứng minh đầy đủ.

1. Một dây cung $xy$ nằm bên trong $C$. Nó tách $C$ thành hai đường đi từ $x$ tới $y$, và mỗi đường đi tạo với $xy$ một chu trình. Phần của $G$ nằm trên và bên trong mỗi chu trình trong hai chu trình này là một gần tam giác phân. Hai phần chỉ chung nhau $x$, $y$ và cạnh $xy$, và không có cạnh nào nối phần còn lại của phần này với phần còn lại của phần kia.
2. Cho $C$ không có dây cung, và cho $w$ là một đỉnh của $C$ với các láng giềng $p$ và $q$ trên $C$. Khi đó các láng giềng của $w$, theo thứ tự của chúng quanh $w$, là $p, u_1, \dots, u_m, q$ với các đỉnh trong $u_i$, và các đỉnh liên tiếp thì kề nhau, vì các mặt tại $w$ bên trong $C$ là tam giác. Nếu $G$ có nhiều hơn ba đỉnh, đồ thị $G - w$ là một gần tam giác phân có chu trình ngoài là $C$ với $w$ được thay bằng đường đi $p u_1 \dots u_m q$.

## Phát biểu mạnh hơn

::: theorem thm:lcol-thomassen (Định lý Thomassen) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
Cho $G$ là một gần tam giác phân với chu trình ngoài $C = v_1 v_2 \dots v_k$. Cho $L$ là một phép gán danh sách có các tính chất sau:

- $v_1$ và $v_2$ đã có hai màu khác nhau, $\alpha$ và $\beta$;
- $|L(v)| \ge 3$ với mọi đỉnh $v$ khác của $C$;
- $|L(v)| \ge 5$ với mọi đỉnh trong $v$.

Khi đó các màu của $v_1$ và $v_2$ mở rộng được thành một $L$-tô màu của $G$.
:::

::: proof
Ta quy nạp theo số đỉnh $n$. Nếu $n = 3$, thì $G$ là tam giác $v_1 v_2 v_3$. Danh sách của $v_3$ có ít nhất ba màu, nên nó có một màu khác $\alpha$ và $\beta$.

Cho $n \ge 4$. Có hai trường hợp.

**Trường hợp 1: $C$ có một dây cung $xy$.** Theo sự kiện 1, dây cung tách $G$ thành hai gần tam giác phân. Cho $G_1$ là phần có chu trình ngoài chứa cạnh $v_1 v_2$, và $G_2$ là phần kia, như trong @fig:lcol-thomassen-chord. Mỗi phần thiếu một đỉnh của $C$, nên mỗi phần có ít đỉnh hơn $G$. Phần $G_1$ thỏa mãn các điều kiện của định lý: chu trình ngoài của nó gồm các đỉnh của $C$ và chứa $v_1 v_2$, và các đỉnh trong của nó là các đỉnh trong của $G$. Theo giả thiết quy nạp, các màu của $v_1$ và $v_2$ mở rộng được thành một $L$-tô màu $c_1$ của $G_1$. Bây giờ $x$ và $y$ có các màu $c_1(x) \ne c_1(y)$, và chúng kề nhau trên chu trình ngoài của $G_2$. Vậy $G_2$ với $x$ và $y$ ở vị trí của $v_1$ và $v_2$ cũng thỏa mãn các điều kiện, và theo giả thiết quy nạp nó có một $L$-tô màu $c_2$ trùng với $c_1$ tại $x$ và $y$. Hai phần chỉ chung nhau $x$ và $y$, và không có cạnh nào nối phần còn lại của $G_1$ với phần còn lại của $G_2$. Vậy $c_1$ và $c_2$ cùng nhau tạo thành một $L$-tô màu của $G$.

**Trường hợp 2: $C$ không có dây cung.** Xét $v_k$, láng giềng của $v_1$ trên $C$ khác $v_2$. Theo sự kiện 2, các láng giềng của nó theo thứ tự là $v_1, u_1, \dots, u_m, v_{k-1}$, với các đỉnh trong $u_i$, và đồ thị $G' = G - v_k$ là một gần tam giác phân với chu trình ngoài
$$ C' = v_1 v_2 \dots v_{k-1} u_m \dots u_1 . $$
Danh sách của $v_k$ có ít nhất ba màu, nên nó có hai màu $\gamma$ và $\delta$ khác $\alpha$. Ta giữ chúng lại cho $v_k$. Định nghĩa các danh sách mới trên $G'$: $L'(u_i) = L(u_i) \setminus \{\gamma, \delta\}$ với $i = 1, \dots, m$, và $L'(v) = L(v)$ với mọi đỉnh khác. Các $u_i$ là đỉnh trong của $G$, nên $|L'(u_i)| \ge 5 - 2 = 3$. Bây giờ $G'$ với $L'$ thỏa mãn các điều kiện của định lý. Các đỉnh $v_1$ và $v_2$ giữ nguyên màu của chúng, và các đỉnh của $C'$ có danh sách kích thước ít nhất 3. Các đỉnh trong của $G'$ là các đỉnh trong của $G$ với danh sách cũ của chúng. Theo giả thiết quy nạp, $G'$ có một $L'$-tô màu $c'$.

Còn lại việc tô màu $v_k$. Các láng giềng của nó là $v_1$, với màu $\alpha \notin \{\gamma, \delta\}$, các đỉnh $u_i$, có màu không phải $\gamma$ hay $\delta$, và $v_{k-1}$, có một màu. Vậy $v_{k-1}$ chặn nhiều nhất một trong hai màu $\gamma$ và $\delta$, và $v_k$ nhận màu còn lại. @fig:lcol-thomassen-no-chord cho thấy trường hợp này.
:::

::: figure fig:lcol-thomassen-chord {fig=d3-lcol-thomassen-chord width=0.8}
Trường hợp 1 của chứng minh, cho gần tam giác phân của @fig:lcol-near-triangulation. Trái: phần $G_1$ bên dưới dây cung $v_3 v_6$ chứa $v_1 v_2$, và phép quy nạp tô màu nó trước. Phải: phần $G_2$ bên trên dây cung, với $v_3$ và $v_6$ bây giờ đã có màu, đóng vai trò của toàn bộ đồ thị, với $v_3$ và $v_6$ ở vị trí của $v_1$ và $v_2$.
:::

::: figure fig:lcol-thomassen-no-chord {fig=d3-lcol-thomassen-no-chord width=0.8}
Trường hợp 2 của chứng minh. Trái: chu trình ngoài không có dây cung, và $v_k$ có các láng giềng $v_1, u_1, u_2, u_3, v_{k-1}$, với các cạnh nét đứt tới các đỉnh trong. Phải: $G - v_k$, có chu trình ngoài chạy qua $u_1, u_2, u_3$. Các đỉnh này mất hai màu $\gamma, \delta$ mà $v_k$ giữ lại, nên chúng có danh sách kích thước ít nhất 3.
:::

Phép quy nạp chạy được vì phát biểu mạnh hơn kết quả ta muốn. Trong Trường hợp 2, các đỉnh $u_i$ chuyển lên chu trình ngoài với danh sách kích thước 3, và trong Trường hợp 1, phần thứ hai bắt đầu với hai đỉnh đã có màu. Một phát biểu với danh sách kích thước 5 ở mọi nơi sẽ không vượt qua được bước nào trong hai bước đó.

::: theorem thm:lcol-five-choosable (Các đồ thị phẳng là 5-chọn được) {lean="none: rests on Thomassen's theorem on near-triangulations"}
Mọi đồ thị phẳng đều 5-chọn được.
:::

::: proof
Cho $G$ là đồ thị phẳng, với các danh sách kích thước 5. Một đồ thị có nhiều nhất hai đỉnh có một cách tô màu từ chúng, nên cho $G$ có ít nhất ba đỉnh. Vẽ $G$ trên mặt phẳng, và thêm cạnh cho tới khi nó là một tam giác phân phẳng $T$. Mặt ngoài của nó là một tam giác $v_1 v_2 v_3$, nên $T$ là một gần tam giác phân. Cho $v_1$ một màu $\alpha$ từ danh sách của nó và $v_2$ một màu $\beta \ne \alpha$ từ danh sách của nó. Mọi danh sách khác có kích thước 5, nên @thm:lcol-thomassen cho một $L$-tô màu của $T$. Nó là một $L$-tô màu của $G$, đồ thị có ít cạnh hơn.
:::

Với mọi danh sách đều bằng $\{1, \dots, 5\}$, đây là một chứng minh mới của định lý năm màu của D1.

## Thuật toán

Chứng minh là một thuật toán đệ quy. Chương trình cần đồ thị phẳng đã vẽ dưới dạng một [hệ quay]{.idx}: với mỗi đỉnh, danh sách các láng giềng của nó theo thứ tự vòng quanh nó. Chương 12 nghiên cứu các hệ quay. Ở đây chúng cho thứ tự $v_1, u_1, \dots, u_m, v_{k-1}$ của Trường hợp 2.

::: algorithm alg:lcol-thomassen (Phép quy nạp của Thomassen)
Đầu vào: một gần tam giác phân cùng hệ quay của nó, chu trình ngoài $v_1 \dots v_k$, các danh sách như trong @thm:lcol-thomassen, và các màu tại $v_1$ và $v_2$.

1. nếu $G$ là một tam giác, cho $v_3$ một màu trong danh sách của nó khác các màu của $v_1$ và $v_2$, và dừng
2. nếu $C$ có một dây cung $xy$, tách $G$ dọc theo nó; giải phần chứa $v_1 v_2$, rồi giải phần kia với $x$ và $y$ là hai đỉnh đã có màu của nó
3. nếu không, đọc các láng giềng $v_1, u_1, \dots, u_m, v_{k-1}$ của $v_k$ từ hệ quay, giữ lại hai màu $\gamma, \delta$ của $L(v_k) \setminus \{c(v_1)\}$, loại bỏ chúng khỏi danh sách của các $u_i$, và giải $G - v_k$ với chu trình ngoài $v_1 \dots v_{k-1} u_m \dots u_1$
4. cho $v_k$ màu trong hai màu $\gamma, \delta$ mà $v_{k-1}$ không có
:::

Trong `examples/D3/listcolor`, hàm `Thomassen` chạy thuật toán này. Nó đánh dấu các đỉnh của phần hiện tại là còn sống, và nó tìm phần của một dây cung bằng một phép tìm kiếm không đi qua $x$ hay $y$. Nó đọc Trường hợp 2 từ hệ quay tại $v_k$:

```go file=examples/D3/listcolor/listcolor.go region=nochord
v1, vk, vk1 := outer[0], outer[k-1], outer[k-2]
var ring []int // the alive neighbours of vk in their cyclic order, starting at v1
r := rot[vk]
at := 0
for i, x := range r {
    if x == v1 {
        at = i
    }
}
for i := range r {
    if x := r[(at+i)%len(r)]; alive[x] {
        ring = append(ring, x)
    }
}
if ring[1] == vk1 { // the inner neighbours lie on the other side
    ring = append([]int{v1}, reverse(ring[1:])...)
}
inner := ring[1 : len(ring)-1]  // u_1, ..., u_m from v1 to v_{k-1}
ab := without(L[vk], c[v1])[:2] // two colors of vk kept in reserve
L2 := append([][]int(nil), L...)
for _, u := range inner {
    L2[u] = without(L[u], ab...)
}
alive[vk] = false
thomassen(g, rot, alive, append(append([]int{}, outer[:k-1]...), reverse(inner)...), L2, c)
alive[vk] = true
c[vk] = ab[0]
for _, w := range g.Neighbors(vk) {
    if alive[w] && c[w] == ab[0] {
        c[vk] = ab[1] // at most one neighbour, v_{k-1}, can have a color in ab
    }
}
```

Các phép kiểm thử dựng những tam giác phân phẳng ngẫu nhiên cùng hệ quay của chúng, loại bỏ một số đỉnh ngoài để chu trình ngoài dài hơn, và kiểm tra kết quả với các danh sách ngẫu nhiên kích thước 3 và 5. Mỗi bước loại bỏ một đỉnh hoặc tách đồ thị sau một phép tìm kiếm trên phần đó, nên thời gian chạy là $O(n^2)$.

::: check chk:lcol-thomassen
1. Trong Trường hợp 2 của chứng minh, vì sao $\gamma$ và $\delta$ phải khác màu của $v_1$, nhưng không cần khác màu của $v_{k-1}$?
2. Vì sao định lý đòi hỏi $v_1$ và $v_2$ kề nhau?
3. Hãy chạy chứng minh bằng tay trên bánh xe $W_4$, một chu trình độ dài 4 $v_1 v_2 v_3 v_4$ với một tâm $z$. Cho $v_1, v_2$ có màu 1 và 2, cho $v_3, v_4$ có danh sách $\{1, 2, 3\}$, và cho $z$ có danh sách $\{1, 2, 3, 4, 5\}$.
:::
