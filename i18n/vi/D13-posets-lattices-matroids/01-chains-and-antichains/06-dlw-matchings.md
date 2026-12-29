---
title: "Xích từ các cặp ghép"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/06-dlw-matchings.md
source_hash: "09f33c3b"
translator: agent
reviewed_by: ""
---

Một phân hoạch thành xích nối mỗi phần tử với nhiều nhất một phần tử kế tiếp nằm trên nó. Một cặp ghép của một đồ thị hai phía nối mỗi đỉnh với nhiều nhất một đỉnh khác. Mục này cho thấy hai hình ảnh ấy là một. Mối liên hệ này bắt nguồn từ D. R. Fulkerson [@fulkerson1956]. Khi đó định lý Kőnig cho một chứng minh thứ hai của định lý Dilworth, và việc tìm một cặp ghép lớn nhất cho một thuật toán mà đáp số đi kèm với chứng minh của chính nó.

::: definition def:dlw-split-graph (Đồ thị tách của một tập sắp thứ tự) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. *Đồ thị tách* $S(P)$ của nó là [[bipartite-graph|đồ thị hai phía]] có hai phía là hai bản sao của $P$. Nó có một đỉnh $x^-$ ở bên trái và một đỉnh $x^+$ ở bên phải với mỗi $x \in P$, và có cạnh $x^- y^+$ với mỗi cặp $x < y$ của $P$.
:::

Các cạnh của $S(P)$ đến từ mọi cặp $x < y$, không chỉ từ các đoạn thẳng của biểu đồ Hasse. @pit:dlw-cover-edges cho thấy điều gì sẽ sai nếu làm khác đi. Trong lý thuyết đồ thị, cụm từ “đồ thị tách” còn là tên của một lớp đồ thị khác, đó là các đồ thị có tập đỉnh chia được thành một clique và một tập độc lập. Chương này chỉ dùng cụm từ ấy theo nghĩa của @def:dlw-split-graph.

::: proposition prop:dlw-split (Cặp ghép và phân hoạch thành xích) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự có $n$ phần tử.

1. Một [[matching|cặp ghép]] của $S(P)$ có $m$ cạnh cho một phân hoạch của $P$ thành $n - m$ xích.
2. Một phân hoạch của $P$ thành $k$ xích cho một cặp ghép của $S(P)$ có $n - k$ cạnh.

Vậy kích thước nhỏ nhất của một phủ bằng xích của $P$ là $n - \nu(S(P))$, trong đó $\nu$ là số cạnh lớn nhất của một cặp ghép.
:::

::: proof
Với khẳng định thứ nhất, cho $M$ là một cặp ghép. Với mỗi cạnh $x^- y^+$ của $M$, gọi $y$ là *phần tử kế tiếp* của $x$ và gọi $x$ là *phần tử liền trước* của $y$. Mỗi phần tử có nhiều nhất một phần tử kế tiếp, vì $x^-$ nằm trên nhiều nhất một cạnh của $M$, và có nhiều nhất một phần tử liền trước, vì $y^+$ nằm trên nhiều nhất một cạnh. Phần tử kế tiếp lớn hơn phần tử liền trước của nó.

Gọi $x$ là một *phần tử đầu* nếu nó không có phần tử liền trước. Các cạnh của $M$, gồm $m$ cạnh, cho $m$ phần tử có phần tử liền trước, nên có $n - m$ phần tử đầu. Từ một phần tử đầu, đi theo các phần tử kế tiếp chừng nào chúng còn tồn tại. Các phần tử tăng ngặt, nên lần đi này dừng lại, và nó cho một xích $x_1 < x_2 < \dots < x_t$. Mỗi phần tử $y$ nằm trên lần đi từ đúng một phần tử đầu: từ $y$, đi xuống theo các phần tử liền trước. Chúng giảm ngặt, nên lần đi xuống này kết thúc tại một phần tử đầu, và lần đi lên từ phần tử đầu ấy đi qua $y$, vì phần tử kế tiếp và phần tử liền trước xác định lẫn nhau. Vậy $n - m$ lần đi lên lập thành một phân hoạch thành xích.

Với khẳng định thứ hai, cho $C_1, \dots, C_k$ là một phân hoạch thành xích. Viết mỗi xích là $y_1 < y_2 < \dots < y_t$, và lấy các cạnh $y_q^- \, y_{q+1}^+$ với $q = 1, \dots, t - 1$. Đỉnh $y_q^-$ chỉ nằm trên cạnh đi tới phần tử tiếp theo của xích chứa nó, và $y_q^+$ chỉ nằm trên cạnh đến từ phần tử đứng trước. Vậy các cạnh này lập thành một cặp ghép. Một xích có $t$ phần tử cho $t - 1$ cạnh, nên cặp ghép có $\sum_i (\lvert C_i \rvert - 1) = n - k$ cạnh.

Hai khẳng định cho câu cuối cùng, trong đó dùng @prop:dlw-partition cho các phủ không phải là phân hoạch.
:::

Bây giờ, định lý Kőnig trong D1 (@thm:konig) nói rằng một đồ thị hai phía $G$ có $\nu(G) = \beta(G)$, trong đó $\beta(G)$ là kích thước nhỏ nhất của một [[vertex-cover|phủ đỉnh]].

*Chứng minh thứ hai của @thm:dlw-dilworth.* Cho $P$ có $n$ phần tử, cho $M$ là một cặp ghép lớn nhất của $S(P)$ với $m$ cạnh, và cho $Q$ là một phủ đỉnh có $m$ đỉnh. Gọi $A$ là tập các phần tử $x$ sao cho cả $x^-$ lẫn $x^+$ đều không nằm trong $Q$. Mỗi đỉnh của $Q$ là bản sao của một phần tử, nên nhiều nhất $m$ phần tử có một bản sao trong $Q$, và $\lvert A \rvert \ge n - m$. Nếu $x < y$ trong $A$, thì cạnh $x^- y^+$ không có đầu mút nào trong $Q$, điều này không thể xảy ra. Vậy $A$ là một phản xích có ít nhất $n - m$ phần tử. Theo @prop:dlw-split, $P$ có một phân hoạch thành $n - m$ xích, và theo @prop:dlw-easy, $\lvert A \rvert = n - m = w(P)$.

Chứng minh này cũng là một thuật toán, vì D1 tìm được cả $M$ và $Q$.

::: algorithm alg:dlw-chain-cover (Một phủ nhỏ nhất bằng xích kèm một chứng chỉ)
Đầu vào: một tập sắp thứ tự $P$ có $n$ phần tử, cho bằng quan hệ $x < y$. Đầu ra: một phân hoạch của $P$ thành xích và một phản xích có số phần tử bằng số xích của phân hoạch.

1. Dựng đồ thị tách $S(P)$.
2. Tìm một cặp ghép lớn nhất $M$ bằng các đường tăng (@alg:bipartite-matching).
3. Đi theo các phần tử kế tiếp từ mỗi phần tử đầu, như trong chứng minh của @prop:dlw-split, và đưa ra $n - \lvert M \rvert$ xích.
4. Gọi $Z$ là tập các đỉnh mà một đường đi luân phiên tới được từ một đỉnh bên trái không được cạnh nào của $M$ phủ. Phủ đỉnh của @prop:match-cover-from-search là $Q = (\text{các đỉnh bên trái nằm ngoài } Z) \cup (\text{các đỉnh bên phải nằm trong } Z)$.
5. Đưa ra phản xích gồm các phần tử $x$ với $x^- \in Z$ và $x^+ \notin Z$, đó là các phần tử không có bản sao nào trong $Q$.
:::

Thuật toán đúng theo @prop:dlw-split, theo @prop:match-cover-from-search và theo chứng minh thứ hai ở trên. Mỗi đầu ra tự chứng minh cho nó: người đọc kiểm tra rằng mỗi phần là một xích và rằng phản xích không có cặp nào so sánh được, và @prop:dlw-easy làm phần còn lại. Hàm `ChainCover` của `examples/D13/chaincover` làm theo các bước này. Bước 1 và bước 2 là việc tìm các đường tăng, với `next` và `prev` cho các phần tử kế tiếp và các phần tử liền trước:

```go file=examples/D13/chaincover/chaincover.go region=matching
// The split graph has a left vertex x- and a right vertex y+ for each element, and the edge x- y+ when x < y.
// next[x] = y when x- y+ is in the matching, and prev[y] = x.
next, prev := make([]int, p.N), make([]int, p.N)
for i := range p.N {
    next[i], prev[i] = -1, -1
}
var augment func(x int, seen Set) bool
augment = func(x int, seen Set) bool {
    for y := range p.N {
        if !p.Less(x, y) || seen.Has(y) {
            continue
        }
        seen.Add(y)
        if prev[y] == -1 || augment(prev[y], seen) {
            next[x], prev[y] = y, x
            return true
        }
    }
    return false
}
for x := range p.N {
    augment(x, NewSet(p.N))
}
```

Bước 3 đi lên từ mỗi phần tử đầu:

```go file=examples/D13/chaincover/chaincover.go region=chains
for x := range p.N {
    if prev[x] != -1 {
        continue
    }
    c := []int{x}
    for next[c[len(c)-1]] != -1 {
        c = append(c, next[c[len(c)-1]])
    }
    chains = append(chains, c)
}
```

Bước 4 và bước 5 tính $Z$ bằng một lần tìm thứ hai và đọc ra phản xích:

```go file=examples/D13/chaincover/chaincover.go region=antichain
// Z is the set of vertices that an alternating path from an unmatched left vertex reaches. The least vertex
// cover is (left vertices outside Z) together with (right vertices in Z). The elements with neither copy in the
// cover form the antichain.
zl, zr := NewSet(p.N), NewSet(p.N)
var stack []int
for x := range p.N {
    if next[x] == -1 {
        zl.Add(x)
        stack = append(stack, x)
    }
}
for len(stack) > 0 {
    x := stack[len(stack)-1]
    stack = stack[:len(stack)-1]
    for y := range p.N {
        if p.Less(x, y) && !zr.Has(y) {
            zr.Add(y)
            if u := prev[y]; u != -1 && !zl.Has(u) {
                zl.Add(u)
                stack = append(stack, u)
            }
        }
    }
}
for x := range p.N {
    if zl.Has(x) && !zr.Has(x) {
        antichain = append(antichain, x)
    }
}
```

Mỗi lần gọi `augment` thăm mỗi đỉnh bên phải nhiều nhất một lần, nên nó tốn nhiều nhất $n^2$ bước. Cả $n$ lần gọi tốn nhiều nhất $n^3$ bước. Các phép thử của gói này kiểm tra đầu ra trên các số từ 1 đến 10 và từ 1 đến 100. Chúng cũng kiểm tra đầu ra trên các tập con của các tập có nhiều nhất 6 phần tử và trên 1000 tập sắp thứ tự ngẫu nhiên.

::: example ex:dlw-split-ten (Đồ thị tách của các số từ 1 đến 10)
Các số từ 1 đến 10 có 17 cặp $x < y$: chín cặp nằm trên $1$, bốn cặp trên $2$, hai cặp trên $3$, một cặp trên $4$ và một cặp trên $5$. Vậy $S(P)$ có 17 cạnh. @fig:dlw-split cho thấy cặp ghép
$$ 1^- 2^+, \quad 2^- 4^+, \quad 3^- 6^+, \quad 4^- 8^+, \quad 5^- 10^+ $$
có năm cạnh. Các phần tử đầu là $1, 3, 5, 7, 9$, và các lần đi lên là năm xích của @eq:dlw-five-chains. Năm đỉnh $1^-, \dots, 5^-$ lập thành một phủ đỉnh, vì mỗi cặp $x < y$ có $y \ge 2x$ và do đó $x \le 5$. Các phần tử không có bản sao nào trong phủ là $6, 7, 8, 9, 10$, tức là phản xích của @sec:dlw-opening.
:::

::: figure fig:dlw-split {fig=d13-dlw-split width=0.8}
Đồ thị tách của các số từ 1 đến 10. Cột bên trái có các đỉnh $x^-$ và cột bên phải có các đỉnh $x^+$. Các cạnh đậm lập thành cặp ghép có năm cạnh. Các đỉnh được khoanh tròn $1^-, \dots, 5^-$ là một phủ đỉnh.
:::

::: pitfall pit:dlw-cover-edges (Chỉ các đoạn thẳng của biểu đồ là không đủ)
Cho $a < x$, $c < x$, $x < b$ và $x < d$, cùng các quan hệ suy ra từ đó. Độ rộng là $2$, và $\{a, x, b\}$, $\{c, d\}$ là một phân hoạch thành xích, vì $c < x < d$ cho $c < d$. Giả sử đồ thị chỉ có các cạnh $a^- x^+$, $c^- x^+$, $x^- b^+$ và $x^- d^+$ của biểu đồ Hasse. Khi đó một cặp ghép có nhiều nhất một cạnh tại $x^+$ và nhiều nhất một cạnh tại $x^-$. Một cặp ghép như vậy có nhiều nhất hai cạnh, nên nó cho ít nhất $5 - 2 = 3$ xích. Cạnh $c^- d^+$ của $S(P)$ đến từ một cặp không phải là một đoạn thẳng của biểu đồ.
:::

Con đường này cũng đi được theo chiều ngược lại: định lý Kőnig là trường hợp chiều cao 2 của định lý Dilworth.

::: proposition prop:dlw-konig (Từ Dilworth suy ra Kőnig) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Định lý Dilworth cho các tập sắp thứ tự có chiều cao nhiều nhất $2$ kéo theo định lý Kőnig: mỗi đồ thị hai phía $G$ có $\nu(G) = \beta(G)$.
:::

::: proof
Cho $G$ có hai phía $X$ và $Y$ và có tập đỉnh $V = X \cup Y$. Sắp thứ tự $V$ bằng cách đặt $x < y$ khi $x \in X$, $y \in Y$ và $xy$ là một cạnh. Không phần tử nào của $Y$ nằm dưới một phần tử khác, nên không có quan hệ $u < v < z$ nào, và quan hệ này có tính bắc cầu. Vậy ta có một tập sắp thứ tự với chiều cao nhiều nhất $2$.

Một xích là một đỉnh đơn lẻ hoặc hai đầu mút của một cạnh. Vậy một phân hoạch thành $k$ xích gồm $\lvert V \rvert - k$ cạnh rời nhau, chúng lập thành một cặp ghép, và gồm các đỉnh đơn lẻ. Ngược lại, một cặp ghép có $m$ cạnh cùng với các đỉnh còn lại lập thành một phân hoạch thành $\lvert V \rvert - m$ xích. Vậy kích thước nhỏ nhất của một phân hoạch thành xích là $\lvert V \rvert - \nu(G)$.

Một phản xích là một tập đỉnh không chứa cạnh nào bên trong, tức là một tập độc lập. Một tập $A$ là độc lập đúng khi $V \setminus A$ gặp mỗi cạnh, tức là khi $V \setminus A$ là một phủ đỉnh. Vậy $w(V) = \lvert V \rvert - \beta(G)$. Định lý Dilworth nói rằng $\lvert V \rvert - \nu(G) = \lvert V \rvert - \beta(G)$.
:::

Vậy hai định lý kéo theo lẫn nhau. @exr:dlw-hall suy ra định lý Hall theo cùng cách.

::: check chk:dlw-matchings

1. Đồ thị tách của một xích có bốn phần tử có bao nhiêu cạnh? Một cặp ghép lớn nhất có bao nhiêu cạnh, và nó cho phủ nào?
2. Đồ thị tách của một phản xích có $n$ phần tử là gì, và @prop:dlw-split cho điều gì với nó?
3. Trong @ex:dlw-split-ten, các cạnh $1^- 3^+$, $3^- 9^+$, $2^- 6^+$, $5^- 10^+$, $4^- 8^+$ cũng lập thành một cặp ghép. Nó cho những xích nào?
:::
