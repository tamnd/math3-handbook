---
title: Đa thức sắc độ
source: content/D3-graph-theory/05-vertex-coloring/06-vcol-chromatic-polynomial.md
source_hash: "8753db6d"
translator: agent
reviewed_by: ""
---

Năm 1912 G. D. Birkhoff đếm các cách tô màu đúng của một bản đồ bằng $k$ màu [@birkhoff1912]. Ông hy vọng chứng minh được rằng số đếm này dương với $k = 4$. Kế hoạch đó không thành công, nhưng số đếm có một cấu trúc phong phú.

::: definition def:vcol-chromatic-polynomial (Đa thức sắc độ)
Cho $G$ là một đồ thị và $k \ge 0$ là một số nguyên. Khi đó $P(G, k)$ là số cách tô màu đúng của $G$ bằng các màu lấy từ tập $\{1, \dots, k\}$. Không cần dùng hết $k$ màu.
:::

::: lean def:vcol-chromatic-polynomial
:::

Vậy $\chi(G)$ là số $k$ nhỏ nhất với $P(G, k) > 0$. Đồ thị $\overline{K_n}$ không có cạnh nào có $P(\overline{K_n}, k) = k^n$. Với $K_n$ các đỉnh lần lượt nhận các màu khác nhau, nên
$$ P(K_n, k) = k (k - 1) (k - 2) \cdots (k - n + 1) . $$
Công thức truy hồi dưới đây cho thấy với mỗi $G$ số đếm này là một đa thức theo $k$, có bậc $n$. Ta gọi nó là **đa thức sắc độ** của $G$, và ta viết $P(G, x)$ cho giá trị của nó tại một số thực $x$.

## Xóa và co

Công cụ cơ bản là một công thức truy hồi theo các cạnh. Với một cạnh $e = uv$, đồ thị $G/e$ là phép co của Chương 1: $u$ và $v$ trở thành một đỉnh, kề với mọi đỉnh kề của $u$ và của $v$. Hai cạnh trở thành song song được giữ lại thành một cạnh.

::: theorem thm:vcol-deletion-contraction (Xóa và co)
Với mọi cạnh $e$ của một đồ thị $G$,
$$ P(G, k) = P(G - e, k) - P(G / e, k) . $$ {#eq:vcol-deletion-contraction}
:::

::: proof
Cho $e = uv$. Các cách tô màu đúng của $G - e$ chia thành hai nhóm. Trong nhóm thứ nhất, $u$ và $v$ có màu khác nhau. Đây là các cách tô màu đúng của $G$. Trong nhóm thứ hai, $u$ và $v$ có cùng màu. Một cách tô như vậy cho một cách tô màu đúng của $G/e$, với màu chung trên đỉnh được nhập. Mỗi cách tô màu đúng của $G/e$ đến từ đúng một cách tô trong nhóm này. Vậy $P(G - e, k) = P(G, k) + P(G/e, k)$.
:::

::: lean thm:vcol-deletion-contraction
:::

Các đồ thị ở vế phải có ít cạnh hơn. Một đồ thị không có cạnh nào có $k^n$ cách tô màu, nên quy nạp theo số cạnh cho thấy $P(G, k)$ là một đa thức theo $k$. @fig:vcol-deletion-contraction áp dụng công thức truy hồi cho $C_4$.

::: figure fig:vcol-deletion-contraction {fig=d3-vcol-deletion-contraction width=0.9}
Xóa và co với (a) chu trình $C_4$ và cạnh $e = uv$. (b) Đồ thị $C_4 - e$ là một đường đi với $k (k - 1)^3$ cách tô màu đúng. (c) Đồ thị $C_4 / e$ là một tam giác với $k (k - 1) (k - 2)$ cách tô màu đúng.
:::

::: example ex:vcol-four-cycle (Chu trình độ dài bốn)
Từ @fig:vcol-deletion-contraction,
$$ P(C_4, k) = k (k - 1)^3 - k (k - 1)(k - 2) = k (k - 1)(k^2 - 3k + 3) = k^4 - 4k^3 + 6k^2 - 3k . $$
Với $k = 2$ công thức này cho hai cách tô màu luân phiên quanh chu trình.
:::

::: proposition prop:vcol-tree-polynomial (Cây và chu trình) {lean="none: Mathlib has no chromatic polynomial, and the D3 count of colorings is a number, not a polynomial"}
Mọi cây $T$ có $n$ đỉnh đều có $P(T, k) = k (k - 1)^{n-1}$. Với $n \ge 3$, chu trình $C_n$ có
$$ P(C_n, k) = (k - 1)^n + (-1)^n (k - 1) . $$ {#eq:vcol-cycle-polynomial}
:::

::: proof
Với cây, dùng quy nạp theo $n$. Trường hợp $n = 1$ là rõ ràng. Với $n \ge 2$, cho $v$ là một lá của $T$. Mỗi cách tô màu đúng của $T - v$ mở rộng được theo $k - 1$ cách, vì $v$ phải tránh màu của đỉnh kề duy nhất của nó. Vậy $P(T, k) = (k - 1) P(T - v, k)$.

Với chu trình, dùng quy nạp theo $n$. Với $n = 3$, $P(C_3, k) = k(k - 1)(k - 2) = (k - 1)^3 - (k - 1)$. Với $n \ge 4$, lấy một cạnh $e$ của $C_n$. Khi đó $C_n - e$ là một đường đi có $n$ đỉnh, và $C_n / e$ là $C_{n-1}$. Theo @thm:vcol-deletion-contraction và giả thiết quy nạp,
$$ P(C_n, k) = k (k - 1)^{n-1} - (k - 1)^{n-1} - (-1)^{n-1} (k - 1) = (k - 1)^n + (-1)^n (k - 1) . $$
:::

Các đồ thị khác nhau có thể có cùng một đa thức: mọi cây có $n$ đỉnh đều như vậy.

## Các hệ số

::: proposition prop:vcol-polynomial-coefficients (Các hệ số) {lean="none: Mathlib has no chromatic polynomial, so its coefficients are not available"}
Cho $G$ có $n \ge 1$ đỉnh và $m$ cạnh, và viết $P(G, k) = \sum_{i=0}^{n} c_i k^i$. Khi đó:

1. $c_n = 1$ và $c_{n-1} = -m$;
2. các hệ số đan dấu: $(-1)^{n-i} c_i \ge 0$ với mọi $i$;
3. $c_0 = 0$.
:::

::: proof
Dùng quy nạp theo $m$. Nếu $m = 0$, thì $P(G, k) = k^n$, và cả ba khẳng định đều đúng. Cho $m \ge 1$ và cho $e$ là một cạnh. Đồ thị $G - e$ có $n$ đỉnh và $m - 1$ cạnh. Đồ thị $G/e$ có $n - 1 \ge 1$ đỉnh và nhiều nhất $m - 1$ cạnh. Theo giả thiết quy nạp, $P(G - e, k) = k^n - (m - 1) k^{n-1} + \dots$ và $P(G/e, k) = k^{n-1} - \dots$. Trừ như trong @eq:vcol-deletion-contraction cho $c_n = 1$ và $c_{n-1} = -(m - 1) - 1 = -m$.

Về dấu, hệ số của $k^i$ trong $P(G - e, k)$ có dấu $(-1)^{n-i}$ hoặc bằng không. Hệ số của $k^i$ trong $P(G/e, k)$ có dấu $(-1)^{n-1-i}$ hoặc bằng không, nên số đối của nó có dấu $(-1)^{n-i}$ hoặc bằng không. Tổng của hai số cùng dấu có dấu đó. Cả hai hạng tử tự do đều bằng không, nên $c_0 = 0$.
:::

Vậy đa thức sắc độ không có nghiệm âm. Với $x < 0$, mọi số hạng $c_i x^i$ có dấu $(-1)^{n-i} (-1)^i = (-1)^n$ hoặc bằng không, và số hạng $x^n$ khác không. Vậy $(-1)^n P(G, x) > 0$. Số thành phần liên thông là số $i$ nhỏ nhất với $c_i \ne 0$ (@exr:vcol-components).

Giá trị tại $-1$ cũng đếm một thứ. Một phép định hướng của $G$ là [không chu trình]{.idx} nếu nó không có chu trình có hướng nào.

::: theorem thm:vcol-stanley (Định lý Stanley) {lean="none: needs the chromatic polynomial at a negative value and acyclic orientations, which Mathlib does not have"}
Với mọi đồ thị $G$ có $n$ đỉnh, $(-1)^n P(G, -1)$ là số phép định hướng không chu trình của $G$.
:::

R. Stanley chứng minh điều này năm 1973 [@stanley1973]. Với $K_n$ giá trị này là $n!$, và một phép định hướng không chu trình của $K_n$ cũng chính là một thứ tự tuyến tính của các đỉnh của nó.

## Tính đa thức

::: algorithm alg:vcol-chromatic-polynomial (Đa thức sắc độ bằng phép xóa và phép co)
**Đầu vào:** một đồ thị với các đỉnh $0, \dots, n - 1$, cho bởi một danh sách cạnh.

**Đầu ra:** các hệ số $c_0, \dots, c_n$ của đa thức sắc độ của nó.

1. Nếu không có cạnh nào, trả về $k^n$.
2. Ngược lại, lấy cạnh đầu tiên $e = uv$. Tính đa thức của $G - e$ và đa thức của $G/e$ bằng đệ quy.
3. Trả về hiệu của chúng.
:::

Chương trình `chrom` trong `examples/D3/coloring` dùng số nguyên chính xác. Để lập $G/e$, nó nhập $v$ vào $u$ và cho đỉnh cuối cùng số hiệu $v$ vừa được giải phóng.

```go file=examples/D3/coloring/coloring.go region=chrompoly
p := make([]*big.Int, n+1)
for i := range p {
    p[i] = new(big.Int)
}
if len(edges) == 0 { // n vertices and no edge: k^n
    p[n].SetInt64(1)
    return p
}
u, v := edges[0][0], edges[0][1]
rest := edges[1:]
// G / e: v merges into u, and the last vertex n-1 takes the number v
merged := [][2]int{}
seen := map[[2]int]bool{}
for _, e := range rest {
    a, b := e[0], e[1]
    if a == v {
        a = u
    }
    if b == v {
        b = u
    }
    if a == n-1 {
        a = v
    }
    if b == n-1 {
        b = v
    }
    f := [2]int{min(a, b), max(a, b)}
    if !seen[f] { // two edges to the same vertex become one
        seen[f] = true
        merged = append(merged, f)
    }
}
del, con := chrom(n, rest), chrom(n-1, merged)
for i := range del {
    p[i].Set(del[i])
    if i < len(con) {
        p[i].Sub(p[i], con[i]) // P(G) = P(G - e) - P(G / e)
    }
}
return p
```

Mỗi lần gọi thực hiện hai lần gọi với ít hơn một cạnh, nên thời gian chạy nhiều nhất là $2^m$ nhân với một đa thức. Phép thử so sánh kết quả với một phép đếm mọi cách tô màu với $k \le 5$. Khó có một phương pháp nhanh, vì phép kiểm tra $P(G, 3) > 0$ quyết định $G$ có tô được bằng 3 màu hay không, một câu hỏi NP-đầy đủ.

@fig:vcol-chromatic-poly vẽ ba đa thức sắc độ gần các số nguyên nhỏ.

::: figure fig:vcol-chromatic-poly {fig=d3-vcol-chromatic-poly width=0.75}
Các đa thức sắc độ của $C_4$, $C_5$ và $K_4 - e$ với $-0.3 \le k \le 2.8$. Cả ba đều triệt tiêu tại $k = 0$ và $k = 1$. Các đồ thị $C_5$ và $K_4 - e$ cần ba màu, nên các đa thức của chúng cũng triệt tiêu tại $k = 2$. Đa thức của $C_4$ dương tại $k = 2$, vì $C_4$ là đồ thị hai phía.
:::

Theo cách nói này, định lý bốn màu [@appel1977] nói rằng $P(G, 4) > 0$ với mọi đồ thị phẳng $G$.

::: check chk:vcol-chromatic-polynomial
1. Tính $P(K_{1,3}, k)$ và $P(K_4 - e, k)$.
2. $k^4 - 3k^3 + 3k^2$ có thể là một đa thức sắc độ không?
3. Tìm số phép định hướng không chu trình của $C_4$ từ @ex:vcol-four-cycle.
:::
