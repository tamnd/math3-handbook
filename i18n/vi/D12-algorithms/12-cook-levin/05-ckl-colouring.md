---
title: "Tô màu với ba màu"
source: content/D12-algorithms/12-cook-levin/05-ckl-colouring.md
source_hash: "bba2bff6"
translator: agent
reviewed_by: ""
---

## Bài toán

Với một $k$ cố định, **bài toán tô màu** với $k$ màu, $k$-COLOURING, hỏi một đồ thị có một [[coloring|phép tô màu]] với $k$ màu (@def:coloring) hay không. Với $k = 2$ nó thuộc P: một đồ thị có một phép tô màu với hai màu khi và chỉ khi nó là hai phía (@def:bipartite-graph), và tìm kiếm theo chiều rộng kiểm tra điều này trong $O(n + m)$ bước, như D1 chỉ ra. Với $k = 3$ bài toán là NP-đầy đủ. Phép quy dẫn từ 3-SAT dựng một đồ thị từ ba loại khối ghép.

1. Bảng màu là một tam giác với các đỉnh $T$, $F$ và $B$. Ba đỉnh của nó nhận ba màu khác nhau, và ta đặt tên các màu theo chúng: đúng, sai và nền.
2. Mỗi biến $x_i$ có hai đỉnh, $x_i$ và $\neg x_i$, nối với nhau và với $B$. Vậy một trong hai đỉnh nhận màu của $T$ và đỉnh kia nhận màu của $F$.
3. Khối ghép “hoặc” nhận hai đỉnh $a$ và $b$. Nó thêm một tam giác $p$, $q$, $r$ và các cạnh $ap$ và $bq$, và $r$ là đầu ra của nó. Mỗi mệnh đề tuyển $(\ell_1 \vee \ell_2 \vee \ell_3)$ nhận hai khối ghép “hoặc” nối tiếp nhau: khối thứ nhất trên $\ell_1$ và $\ell_2$, khối thứ hai trên đầu ra của khối thứ nhất và $\ell_3$. Đầu ra cuối cùng được nối với $F$ và $B$.

@fig:ckl-colouring cho thấy các khối ghép của một mệnh đề tuyển. Đồ thị có $3 + 2n + 6m$ đỉnh với $n$ biến và $m$ mệnh đề tuyển.

::: figure fig:ckl-colouring {fig=d12-ckl-colouring width=0.95}
Đồ thị của mệnh đề tuyển $C_1 = (x_1 \vee \neg x_2 \vee x_3)$. Tam giác bảng màu nằm ở trên cùng, và mỗi biến có một cặp đỉnh nối với $B$. Hai tam giác “hoặc” bên dưới các literal dẫn tới đầu ra, mà các cạnh nét đứt nối với $F$ và $B$, nên nó phải nhận màu của $T$. Các màu đến từ $x_1 = x_2 = 1$ và $x_3 = 0$.
:::

::: lemma lem:ckl-or-gadget (Khối ghép “hoặc”)
Lấy một phép tô màu với ba màu của $T$, $F$ và $B$.

1. Nếu $a$ và $b$ đều có màu của $F$, thì $r$ có màu của $F$.
2. Cho $a$ và $b$ có màu trong $\{T, F\}$, và cho ít nhất một trong hai có màu của $T$. Khi đó các màu của $a$ và $b$ mở rộng được thành một phép tô màu của khối ghép trong đó $r$ có màu của $T$.
:::

::: proof
1. Các đỉnh $p$ và $q$ được nối với $a$ và $b$, nên không đỉnh nào trong hai đỉnh đó có màu của $F$. Chúng khác màu nhau, nên chúng có màu của $T$ và $B$, và $r$ có màu thứ ba, màu của $F$.
2. Nếu $a$ có màu của $T$, cho $p$ màu của $F$, $q$ màu của $B$ và $r$ màu của $T$. Cạnh $bq$ không vi phạm, vì $b$ không có màu $B$. Nếu $b$ có màu của $T$, đổi vai trò của $p$ và $q$.
:::

::: lean lem:ckl-or-gadget
:::

## Phép quy dẫn

::: theorem thm:ckl-colouring (Tô màu với ba màu là NP-đầy đủ) {lean="none: chứng minh cần tính NP-đầy đủ của 3-SAT, mà thư viện này chưa phát biểu"}
3-COLOURING là NP-đầy đủ, và $k$-COLOURING cũng vậy với mỗi $k \ge 3$.
:::

::: proof
Một phép tô màu là một chứng chỉ mà một bộ kiểm chứng kiểm tra từng cạnh một, nên $k$-COLOURING thuộc NP. Cho $G$ là đồ thị ở trên cho một công thức $\varphi$ của 3-SAT. Nó được dựng trong thời gian $O(n + m)$.

Cho một phép gán thỏa mãn $\varphi$. Tô màu bảng màu, cho mỗi literal đúng màu của $T$, và cho mỗi literal sai màu của $F$. Các cạnh của các cặp và các cạnh tới $B$ không vi phạm. Lấy một mệnh đề tuyển. Nếu $\ell_1$ hoặc $\ell_2$ đúng, khối ghép thứ nhất có đầu ra màu $T$ theo phần 2 của @lem:ckl-or-gadget, và khối thứ hai cũng vậy, lại theo phần 2. Nếu $\ell_1$ và $\ell_2$ sai, các màu của $p$ và $q$ trong khối ghép thứ nhất bị buộc như trong phần 1, và đầu ra của nó có màu của $F$. Khi đó $\ell_3$ đúng, và khối ghép thứ hai có đầu ra màu $T$ theo phần 2. Đầu ra có màu $T$, nên các cạnh của nó tới $F$ và $B$ không vi phạm.

Ngược lại, lấy một phép tô màu của $G$ với ba màu, và đặt tên các màu theo bảng màu. Mỗi đỉnh literal được nối với $B$, nên nó có màu của $T$ hoặc $F$, và hai đỉnh của một biến khác màu nhau. Đặt $x_i$ đúng khi đỉnh $x_i$ có màu của $T$. Giả sử một mệnh đề tuyển có ba literal sai. Phần 1 của @lem:ckl-or-gadget cho đầu ra thứ nhất màu của $F$, và rồi cho cả đầu ra thứ hai. Nhưng đầu ra cuối cùng được nối với $F$. Mâu thuẫn này cho thấy mọi mệnh đề tuyển có một literal đúng, nên $\varphi$ thỏa được.

Với $k > 3$, thêm $k - 3$ đỉnh mới nối với nhau và với mọi đỉnh của một đồ thị $H$. Đồ thị mới có một phép tô màu với $k$ màu khi và chỉ khi $H$ có một phép tô màu với ba màu, vì các đỉnh mới dùng $k - 3$ màu mà không đỉnh nào của $H$ được dùng.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-colouring
const T, F, B = 0, 1, 2 // the palette triangle: true, false, base
n, m := f.N, len(f.Clauses)
g := np.NewGraph(3+2*n+6*m, nil)
join := func(u, v int) { g[u][v], g[v][u] = true, true }
lit := func(l int) int { return 3 + l } // the vertex of the literal l
join(T, F)
join(T, B)
join(F, B)
for i := range n {
    join(lit(Pos(i)), lit(Neg(i)))
    join(lit(Pos(i)), B)
    join(lit(Neg(i)), B)
}
// or joins a and b to two corners of a new triangle and returns its third corner
next := 3 + 2*n
or := func(a, b int) int {
    p, q, r := next, next+1, next+2
    next += 3
    join(p, q)
    join(p, r)
    join(q, r)
    join(a, p)
    join(b, q)
    return r
}
for _, c := range f.Clauses {
    out := or(or(lit(c[0]), lit(c[1])), lit(c[2]))
    join(out, F)
    join(out, B) // so out must have the colour of T
}
return g
```

Các phép kiểm thử so sánh `Colourable` trên đồ thị, một phép tìm kiếm bằng quay lui, với `DPLL` trên công thức, cho 400 công thức ngẫu nhiên của 3-SAT với 3 hoặc 4 biến. Bài báo của Karp quy dẫn 3-SAT về sắc số với $n + 1$ màu cho $n$ biến, nên số màu tăng theo công thức [@karp1972]. Năm 1973 L. Stockmeyer chứng minh rằng ba màu đã là khó, ngay cả với đồ thị phẳng [@stockmeyer1973], và @exr:ckl-planar cho thấy một khối ghép cho các chỗ cắt nhau cho kết quả này như thế nào. Năm 1976 M. R. Garey, D. S. Johnson và L. Stockmeyer đưa ra thêm các phép quy dẫn loại này [@garey1976]. Các khối ghép ở trên là một dạng phổ biến của chứng minh trong sách giáo khoa [@kleinberg2006]. Với đồ thị phẳng, bốn màu luôn đủ, nên 4-COLOURING là tầm thường ở đó, trong khi 3-COLOURING là khó.

Vậy sắc số (@def:chromatic-number) khó tính: câu hỏi “có $\chi(G) \le 3$ không?” là NP-đầy đủ. Bước từ hai lên ba màu lặp lại bước từ 2-SAT lên 3-SAT.

::: check chk:ckl-colouring
1. Vì sao các đỉnh literal được nối với $B$?
2. Trong khối ghép “hoặc”, cho $a$ có màu của $B$ và $b$ có màu của $F$. $r$ có thể nhận những màu nào?
3. Cho biết số đỉnh của đồ thị với ví dụ xuyên suốt (@ex:ckl-running).
:::
