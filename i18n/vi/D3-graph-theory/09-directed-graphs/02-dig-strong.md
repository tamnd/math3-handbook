---
title: "Liên thông mạnh"
source: content/D3-graph-theory/09-directed-graphs/02-dig-strong.md
source_hash: "c54b1938"
translator: agent
reviewed_by: ""
---

Trong một đồ thị, $u$ tới được $v$ đúng khi $v$ tới được $u$. Trong một đồ thị có hướng điều này không còn đúng, và tính liên thông tách thành những mảnh chỉ tới được nhau theo một chiều.

## Thành phần liên thông mạnh

::: definition def:dig-strongly-connected (Đồ thị có hướng liên thông mạnh)
Một đồ thị có hướng là **liên thông mạnh**, hay [mạnh]{.idx}, nếu mỗi đỉnh tới được mỗi đỉnh khác.
:::

::: lean def:dig-strongly-connected
:::

Viết $u \sim v$ khi $u$ tới được $v$ và $v$ tới được $u$. Quan hệ này có tính phản xạ và đối xứng. Nó có tính bắc cầu, vì các đường đi từ $u$ tới $v$ và từ $v$ tới $w$ tạo thành một hành trình từ $u$ tới $w$, và hành trình này chứa một đường đi. Vậy $\sim$ là một quan hệ tương đương.

::: definition def:dig-strong-component (Thành phần liên thông mạnh)
Các **thành phần liên thông mạnh** của một đồ thị có hướng $D$ là các đồ thị con của $D$ cảm sinh bởi các lớp của quan hệ $\sim$.
:::

::: lean def:dig-strong-component
:::

Mỗi thành phần liên thông mạnh là mạnh. Một đường đi giữa hai đỉnh của một lớp nằm trọn trong lớp đó, vì mỗi đỉnh trên nó tới được cả hai đầu mút và được tới từ cả hai đầu mút. Một đỉnh không nằm trên chu trình có hướng nào tự nó là một thành phần liên thông mạnh.

::: definition def:dig-condensation (Đồ thị co)
**Đồ thị co** của một đồ thị có hướng $D$ có một đỉnh cho mỗi thành phần liên thông mạnh của $D$. Nó có một cung từ thành phần $C$ tới thành phần $C'$ khi $C \ne C'$ và $D$ có một cung từ một đỉnh của $C$ tới một đỉnh của $C'$.
:::

::: lean def:dig-condensation
:::

::: theorem thm:dig-condensation (Đồ thị co không có chu trình)
Đồ thị co của mọi đồ thị có hướng là một đồ thị có hướng không chu trình.
:::

::: proof
Giả sử đồ thị co có một chu trình có hướng $C_1, C_2, \dots, C_k, C_1$ với $k \ge 2$. Lấy $u \in C_1$ và $v \in C_2$. Cung từ $C_1$ tới $C_2$ và các đường đi bên trong các thành phần cho một hành trình từ $u$ tới $v$. Đi tiếp quanh chu trình cho một hành trình từ $v$ quay về $u$. Vậy $u \sim v$, và $C_1 = C_2$, mâu thuẫn.
:::

::: lean thm:dig-condensation
:::

Vậy mọi đồ thị có hướng là một đồ thị có hướng không chu trình gồm các thành phần liên thông mạnh, như trong @fig:dig-condensation. Theo @thm:dig-topological-order, đồ thị co có một thành phần nguồn, không có cung nào đi vào, và một thành phần đích, không có cung nào rời khỏi. Một đồ thị có hướng là mạnh đúng khi đồ thị co của nó có một đỉnh.

::: figure fig:dig-condensation {fig=d3-dig-condensation width=0.9}
Trái: một đồ thị có hướng trên chín đỉnh với ba thành phần liên thông mạnh được tô bóng. Phải: đồ thị co của nó, với một đỉnh cho mỗi thành phần. Thành phần $A$ là một nguồn và $C$ là một đích.
:::

## Thuật toán Tarjan

Năm 1972, R. Tarjan tìm ra các thành phần liên thông mạnh bằng một lần tìm kiếm theo chiều sâu [@tarjan1972]. Tìm kiếm theo chiều sâu trên một đồ thị có hướng hoạt động như trong D1 (@alg:dfs), nhưng nó chỉ đi theo các cung về phía trước, từ đuôi tới đầu. Đánh số các đỉnh $1, 2, \dots$ theo thứ tự mà phép tìm kiếm tới chúng lần đầu, và gọi số này là $\operatorname{index}(v)$. Phép tìm kiếm cũng giữ một ngăn xếp gồm các đỉnh nó đã tới nhưng chưa đưa vào thành phần nào.

::: algorithm alg:dig-tarjan (Thành phần liên thông mạnh bằng tìm kiếm theo chiều sâu)
Đầu vào: một đồ thị có hướng $D$. Với mỗi đỉnh $v$ chưa được tới, gọi $\operatorname{visit}(v)$:

1. cho $v$ chỉ số tiếp theo, đặt $\operatorname{low}(v) = \operatorname{index}(v)$, và đẩy $v$ vào ngăn xếp
2. với mỗi cung $vw$: nếu $w$ chưa được tới, gọi $\operatorname{visit}(w)$ và đặt $\operatorname{low}(v) = \min(\operatorname{low}(v), \operatorname{low}(w))$; ngược lại nếu $w$ nằm trên ngăn xếp, đặt $\operatorname{low}(v) = \min(\operatorname{low}(v), \operatorname{index}(w))$
3. nếu $\operatorname{low}(v) = \operatorname{index}(v)$: lấy các đỉnh ra khỏi ngăn xếp cho tới $v$, và xuất các đỉnh vừa lấy ra thành một thành phần liên thông mạnh
:::

Số $\operatorname{low}(v)$ là chỉ số nhỏ nhất mà phép tìm kiếm có thể thấy từ các đỉnh bên dưới $v$ qua một cung tới một đỉnh trên ngăn xếp. Phép tìm kiếm tới các đỉnh của một thành phần liên thông mạnh $C$ lần đầu tại một trong số chúng, mà ta gọi là [gốc]{.idx} của $C$. Trong khi $\operatorname{visit}(r)$ chạy với gốc $r$, mọi đỉnh khác của $C$ đều tới được từ $r$ qua các đỉnh chưa được tới. Vậy mọi đỉnh của $C$ được tới bên trong $\operatorname{visit}(r)$, như một hậu duệ của $r$ trong cây tìm kiếm.

::: proposition prop:dig-tarjan (Thuật toán Tarjan đúng) {lean="none: a statement about Tarjan's algorithm, and Mathlib has no model of it"}
Bước 3 xuất ra đúng các thành phần liên thông mạnh của $D$. Một đỉnh $v$ được lấy ra như đỉnh cuối cùng của một thành phần đúng khi $v$ là gốc của thành phần của nó, và các đỉnh được lấy ra cùng nó là các đỉnh khác của thành phần đó.
:::

::: proof
Ta dùng quy nạp theo thứ tự mà các lời gọi tới bước 3, và giả sử khẳng định đúng với các lời gọi trước đó. Khi đó mỗi đỉnh $u$ trên ngăn xếp nằm trong một thành phần có gốc thuộc một lời gọi chưa kết thúc. Thật vậy, nếu lời gọi của gốc đã kết thúc, nó đã lấy ra cả thành phần, cùng với $u$.

Cho $\operatorname{visit}(v)$ tới bước 3. Trước hết cho $v$ không phải là gốc, và cho $r$ là gốc của thành phần của nó. Một đường đi từ $v$ tới $r$ rời khỏi cây con của $v$, vì $r$ được tới trước $v$. Cho $xw$ là cung đầu tiên của nó rời khỏi cây con. Khi đó $w$ được tới trước $v$, vì một đỉnh được tới lần đầu từ $x$ nằm bên dưới $x$. Ngoài ra $w$ nằm trong thành phần của $v$, vì $w$ tới được $r$. Thành phần đó chưa được xuất ra, nên $w$ nằm trên ngăn xếp. Vậy $\operatorname{low}(v) \le \operatorname{index}(w) < \operatorname{index}(v)$, và bước 3 không làm gì.

Bây giờ cho $v$ là gốc của thành phần $C$ của nó. Giả sử một cung $xw$ với $x$ bên dưới $v$ kết thúc tại một đỉnh $w$ trên ngăn xếp với $\operatorname{index}(w) < \operatorname{index}(v)$. Gốc $r'$ của thành phần của $w$ thuộc một lời gọi chưa kết thúc, nên $r'$ nằm phía trên $v$ trong cây, và $r'$ tới được $v$. Ngoài ra $v$ tới được $w$, và $w$ tới được $r'$. Vậy $r'$ nằm trong $C$, trái với việc chọn $v$ là gốc. Vậy $\operatorname{low}(v) = \operatorname{index}(v)$, và bước 3 lấy ra. Các đỉnh phía trên $v$ trên ngăn xếp được tới bên trong $\operatorname{visit}(v)$. Gốc của thành phần của một đỉnh $u$ như vậy thuộc một lời gọi chưa kết thúc, nên nó là $v$ hoặc nằm phía trên $v$. Nếu nó nằm phía trên $v$, nó tới được $v$, và $v$ tới được $u$, nên nó nằm trong $C$, điều này lại không thể xảy ra. Vậy các đỉnh được lấy ra nằm trong $C$. Ngược lại, mỗi đỉnh của $C$ được tới bên trong $\operatorname{visit}(v)$ và chưa được xuất ra, nên nó được lấy ra cùng với $v$.
:::

Phép tìm kiếm xét mỗi cung một lần, nên thuật toán Tarjan chạy trong thời gian tỉ lệ với $n + m$. Nó xuất các thành phần đích trước: khi $C$ được lấy ra, mọi thành phần mà một cung từ $C$ đi vào đều đã được xuất ra. Vậy đảo ngược thứ tự xuất là một thứ tự tôpô của đồ thị co. Trong `examples/D3/digraph`, hàm `Strong` đánh số các thành phần theo thứ tự xuất.

```go file=examples/D3/digraph/digraph.go region=tarjan
var visit func(v int)
visit = func(v int) {
    t++
    index[v], low[v] = t, t
    stack = append(stack, v)
    onStack[v] = true
    for _, w := range out[v] {
        if index[w] == 0 {
            visit(w)
            low[v] = min(low[v], low[w])
        } else if onStack[w] { // w is in a component that is not finished
            low[v] = min(low[v], index[w])
        }
    }
    if low[v] == index[v] { // v is the first vertex of its component: pop the component
        for {
            w := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            onStack[w] = false
            comp[w] = k
            if w == v {
                break
            }
        }
        k++
    }
}
```

Phép kiểm thử so sánh kết quả với tính tới được: $u$ và $v$ nhận cùng một số đúng khi một phép tìm kiếm từ $u$ tới được $v$ và một phép tìm kiếm từ $v$ tới được $u$.

## Định hướng mạnh

Các con đường của một thị trấn là đường hai chiều. Liệu ta có thể biến tất cả thành đường một chiều mà vẫn lái xe được từ mỗi nơi tới mỗi nơi khác? H. E. Robbins đã trả lời câu hỏi này năm 1939 [@robbins1939].

::: definition def:dig-strong-orientation (Định hướng mạnh)
Một **định hướng mạnh** của một đồ thị $G$ là một định hướng của $G$ (@def:lcol-orientation) liên thông mạnh.
:::

::: lean def:dig-strong-orientation
:::

::: theorem thm:dig-robbins (Định lý Robbins) {lean="none: the Digraph library of Mathlib has no walks and no strong connectivity"}
Một đồ thị có ít nhất hai đỉnh có một định hướng mạnh khi và chỉ khi nó 2-liên thông cạnh.
:::

::: proof
Cho $G$ có một định hướng mạnh $D$. Khi đó $G$ liên thông. Cho $uv$ là một cạnh, được định hướng từ $u$ tới $v$ trong $D$. Khi đó $D$ có một đường đi có hướng từ $v$ tới $u$, và nó không dùng cung $uv$. Vậy $G - uv$ vẫn liên thông, và $G$ không có cầu.

Ngược lại, cho $G$ là 2-liên thông cạnh. Theo @thm:kcon-closed-ears, nó có một phép phân tích tai đóng $P_0, P_1, \dots, P_k$, trong đó $P_0$ là một chu trình. Định hướng $P_0$ theo vòng. Định hướng mỗi tai sau đó thành một đường đi có hướng từ đầu mút này tới đầu mút kia, và mỗi tai đóng theo vòng của nó. Cho $H$ là hợp của các phần đã được định hướng, và giả sử $H$ là mạnh. Một tai $P$ từ $a$ tới $b$ thêm các đỉnh trong mới. Mỗi đỉnh như vậy được tới từ $a$ dọc theo $P$ và tới được $b$ dọc theo $P$, nên $H \cup P$ là mạnh. Một tai đóng tại $a$ cũng như vậy, với $b = a$. Cuối cùng toàn bộ $G$ được định hướng, và định hướng đó là mạnh.
:::

@fig:dig-robbins cho thấy chứng minh hoạt động. Tìm kiếm theo chiều sâu cho một chứng minh thứ hai và một thuật toán nhanh: định hướng mỗi cạnh của cây ra xa gốc và mỗi cạnh khác hướng về gốc. Hàm `Orient` trong `examples/D3/digraph` làm việc này, và @exr:dig-robbins-dfs yêu cầu chứng minh.

::: figure fig:dig-robbins {fig=d3-dig-robbins width=0.8}
Một định hướng mạnh được dựng từng tai một. Chu trình $P_0$ được định hướng theo vòng, tai $P_1$ từ $a$ tới $b$ thành một đường đi có hướng, và tai đóng $P_2$ tại $c$ theo vòng của nó. Các màu đánh dấu ba phần.
:::

::: check chk:dig-strong
1. Các cung là $12$, $23$, $31$, $34$, $45$, $54$ và $56$. Tìm các thành phần liên thông mạnh và đồ thị co.
2. Chứng minh rằng một đồ thị có hướng là mạnh khi và chỉ khi với mọi tập $X$ với $\varnothing \ne X \ne V$ có một cung rời khỏi $X$.
3. Đồ thị nào trong các đồ thị $K_4$, $K_{2,3}$ và đường đi $P_4$ có một định hướng mạnh?
:::
