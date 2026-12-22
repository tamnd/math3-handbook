---
title: Đồ thị hoàn hảo và đồ thị dây cung
source: content/D3-graph-theory/05-vertex-coloring/07-vcol-perfect.md
source_hash: "b7131674"
translator: agent
reviewed_by: ""
---

Các mục 5.3 và 5.4 đã cho thấy $\chi(G)$ có thể lớn hơn $\omega(G)$ rất nhiều. Mục này nghiên cứu các đồ thị mà với chúng cận clique là chính xác trong mọi đồ thị con cảm sinh.

::: definition def:vcol-perfect (Đồ thị hoàn hảo)
Đồ thị $G$ là một **đồ thị hoàn hảo** nếu $\chi(H) = \omega(H)$ với mọi đồ thị con cảm sinh $H$ của $G$.
:::

::: lean def:vcol-perfect
:::

Hợp rời của $K_4$ và $C_5$ có $\chi = \omega = 4$, nhưng nó không hoàn hảo: đồ thị con cảm sinh $C_5$ của nó có $\chi = 3$ và $\omega = 2$. Không đồ thị hoàn hảo nào chứa một chu trình lẻ $C_{2r+1}$ với $r \ge 2$ làm đồ thị con cảm sinh.

Các đồ thị hai phía là hoàn hảo, vì một đồ thị con cảm sinh $H$ là đồ thị hai phía, với $\chi(H) = \omega(H) \le 2$. Phần bù của chúng cũng hoàn hảo.

::: corollary cor:vcol-bipartite-complement (Phần bù của đồ thị hai phía) {lean="none: Mathlib has no perfect graphs; the proof needs Kőnig's theorem on edge covers"}
Nếu $H$ là đồ thị hai phía, thì $\overline{H}$ là hoàn hảo.
:::

::: proof
Một đồ thị con cảm sinh của $\overline{H}$ là phần bù của một đồ thị con cảm sinh của $H$, mà đồ thị này lại là đồ thị hai phía. Vậy chỉ cần chỉ ra $\chi(\overline{H}) = \omega(\overline{H})$ với mọi đồ thị hai phía $H$ có $n$ đỉnh.

Một clique của $\overline{H}$ là một tập độc lập của $H$, nên $\omega(\overline{H}) = \alpha(H)$. Một lớp màu của $\overline{H}$ là một clique của $H$. Vì $H$ không có tam giác, mỗi lớp là một đỉnh hoặc hai đầu mút của một cạnh của $H$. Một cách tô màu với $j$ lớp cỡ 2 dùng $n - j$ màu, và $j$ cạnh đó tạo thành một cặp ghép của $H$. Ngược lại, một cặp ghép có $j$ cạnh cho một cách tô màu như vậy. Vậy $\chi(\overline{H}) = n - \nu(H)$. Theo định lý Kőnig (@thm:konig), $\nu(H) = \beta(H)$, và theo các đẳng thức Gallai (@thm:gmat-gallai-identities), $n - \beta(H) = \alpha(H)$. Gộp lại, $\chi(\overline{H}) = \alpha(H) = \omega(\overline{H})$.
:::

Vậy định lý Kőnig là một phát biểu về một đồ thị hoàn hảo.

## Đồ thị dây cung

Một [dây cung]{.idx} của một chu trình $C$ trong $G$ là một cạnh của $G$ nối hai đỉnh của $C$ không liên tiếp trên $C$.

::: definition def:vcol-chordal (Đồ thị dây cung)
Một đồ thị là **đồ thị dây cung** nếu mọi chu trình độ dài ít nhất 4 trong nó đều có một dây cung. Một đỉnh $v$ là **đỉnh đơn hình** nếu các đỉnh kề của nó tạo thành một clique. Một **thứ tự khử hoàn hảo** của $G$ là một thứ tự $v_1, \dots, v_n$ của các đỉnh của nó trong đó mỗi $v_i$ là đỉnh đơn hình trong đồ thị con cảm sinh $G[\{v_i, \dots, v_n\}]$.
:::

::: lean def:vcol-chordal
:::

Vậy trong một thứ tự khử hoàn hảo, các đỉnh kề đứng sau của mỗi đỉnh tạo thành một clique. Mọi đồ thị con cảm sinh của một đồ thị dây cung đều là đồ thị dây cung. Cây và đồ thị đầy đủ là đồ thị dây cung, và các đồ thị khoảng của Mục 5.1 cũng vậy (@exr:vcol-interval-chordal). Chu trình $C_n$ với $n \ge 4$ không phải là đồ thị dây cung.

Cho $a$ và $b$ là hai đỉnh không kề nhau của một đồ thị liên thông. Một tập đỉnh $S$, không chứa $a$ và $b$, là một [tập tách $a$-$b$]{.idx} nếu $a$ và $b$ nằm trong hai thành phần liên thông khác nhau của $G - S$. Nó là một tập tách $a$-$b$ tối tiểu nếu không tập con thực sự nào của $S$ là một tập như vậy.

::: lemma lem:vcol-separator-clique (Tập tách tối tiểu là clique) {lean="none: Mathlib has no chordal graphs and no minimal separators; the proof is long"}
Trong một đồ thị dây cung, mọi tập tách $a$-$b$ tối tiểu đều là một clique.
:::

::: proof
Cho $S$ là một tập tách $a$-$b$ tối tiểu của một đồ thị dây cung $G$. Cho $A$ và $B$ là các thành phần liên thông của $G - S$ chứa $a$ và $b$. Mỗi $s \in S$ có một đỉnh kề trong $A$. Nếu không, $S \setminus \{s\}$ vẫn tách $a$ khỏi $b$, vì mọi đường đi từ $a$ tới $b$ qua $s$ phải đi vào $s$ từ một đỉnh của $A$, hoặc gặp $S \setminus \{s\}$ trước đó. Tương tự, mỗi $s \in S$ có một đỉnh kề trong $B$.

Giả sử $x, y \in S$ không kề nhau. Cho $P$ là một đường đi ngắn nhất từ $x$ tới $y$ với mọi đỉnh trong nằm trong $A$, và cho $Q$ là một đường đi như vậy với các đỉnh trong nằm trong $B$. Mỗi đường đi có ít nhất hai cạnh. Gộp lại chúng tạo thành một chu trình độ dài ít nhất 4. Chu trình này không có dây cung: $P$ và $Q$ ngắn nhất, không cạnh nào nối $A$ với $B$, và $xy$ không phải là một cạnh. Điều này mâu thuẫn với cách chọn $G$.
:::

::: lemma lem:vcol-dirac-simplicial (Bổ đề Dirac) {lean="none: Mathlib has no chordal graphs and no simplicial vertices; the proof is long"}
Mọi đồ thị dây cung đều có một đỉnh đơn hình. Nếu nó không đầy đủ, nó có hai đỉnh đơn hình không kề nhau.
:::

::: proof
Dùng quy nạp theo số đỉnh $n$. Trong một đồ thị đầy đủ, mọi đỉnh đều là đỉnh đơn hình. Cho $G$ là đồ thị dây cung và không đầy đủ. Nếu $G$ không liên thông, áp dụng giả thiết quy nạp cho hai thành phần liên thông. Vậy cho $G$ liên thông, với hai đỉnh không kề nhau $a$ và $b$. Cho $S$ là một tập tách $a$-$b$ tối tiểu, và cho $A$ và $B$ là các thành phần liên thông của $G - S$ chứa $a$ và $b$.

Đồ thị dây cung $G_A = G[A \cup S]$ có ít đỉnh hơn $G$. Nếu nó đầy đủ, mọi đỉnh của $A$ đều là đỉnh đơn hình trong nó. Nếu không, theo giả thiết quy nạp nó có hai đỉnh đơn hình không kề nhau. Theo @lem:vcol-separator-clique, $S$ là một clique, nên ít nhất một trong hai đỉnh đó nằm trong $A$. Mọi đỉnh kề của một đỉnh của $A$ đều nằm trong $A \cup S$. Vậy một đỉnh của $A$ là đỉnh đơn hình trong $G_A$ thì là đỉnh đơn hình trong $G$. Tương tự, $B$ chứa một đỉnh đơn hình của $G$. Không cạnh nào nối $A$ với $B$, nên hai đỉnh này không kề nhau.
:::

G. A. Dirac chứng minh bổ đề này năm 1961 [@dirac1961].

::: theorem thm:vcol-chordal-peo (Đồ thị dây cung và thứ tự khử) {lean="none: Mathlib has no chordal graphs and no perfect elimination orders; the proof is long"}
Một đồ thị là đồ thị dây cung khi và chỉ khi nó có một thứ tự khử hoàn hảo.
:::

::: proof
Cho $G$ là đồ thị dây cung. Theo @lem:vcol-dirac-simplicial, $G$ có một đỉnh đơn hình $v_1$. Đồ thị $G - v_1$ là đồ thị dây cung, và theo giả thiết quy nạp nó có một thứ tự khử hoàn hảo $v_2, \dots, v_n$. Khi đó $v_1, \dots, v_n$ là một thứ tự khử hoàn hảo của $G$.

Ngược lại, cho $v_1, \dots, v_n$ là một thứ tự khử hoàn hảo, và cho $C$ là một chu trình độ dài ít nhất 4. Cho $v_i$ là đỉnh của $C$ đứng đầu tiên trong thứ tự. Hai đỉnh kề của nó trên $C$ đứng sau, nên chúng kề nhau. Chúng không liên tiếp trên $C$, vì $C$ có độ dài ít nhất 4. Vậy cạnh nối chúng là một dây cung của $C$.
:::

::: theorem thm:vcol-chordal-perfect (Đồ thị dây cung là hoàn hảo) {lean="none: Mathlib has no perfect graphs and no greedy coloring in a given order"}
Cho $v_1, \dots, v_n$ là một thứ tự khử hoàn hảo của $G$. Tô màu tham lam theo thứ tự $v_n, v_{n-1}, \dots, v_1$ dùng $\omega(G)$ màu. Đặc biệt, mọi đồ thị dây cung đều hoàn hảo.
:::

::: proof
Khi thuật toán tham lam tô $v_i$, các đỉnh kề đã được tô của $v_i$ là các đỉnh kề đứng sau nó trong thứ tự khử. Chúng cùng với $v_i$ tạo thành một clique, nên có nhiều nhất $\omega(G) - 1$ đỉnh như vậy. Vậy có một màu trong $1, \dots, \omega(G)$ còn trống cho $v_i$. Do đó $\chi(G) \le \omega(G)$, và dấu bằng xảy ra. Mọi đồ thị con cảm sinh của một đồ thị dây cung đều là đồ thị dây cung, nên điều tương tự đúng với nó.
:::

## Tìm kiếm theo chiều rộng theo thứ tự từ điển

Để tìm nhanh một thứ tự khử hoàn hảo, D. J. Rose, R. E. Tarjan và G. S. Lueker dùng một phép tìm kiếm theo chiều rộng với một quy tắc phá thế hòa [@rose1976].

::: algorithm alg:vcol-lexbfs (Tìm kiếm theo chiều rộng theo thứ tự từ điển)
**Đầu vào:** một đồ thị $G$ có $n$ đỉnh.

**Đầu ra:** một thứ tự $\sigma_1, \dots, \sigma_n$ của các đỉnh.

1. Cho mọi đỉnh nhãn rỗng.
2. Với $i = n, n - 1, \dots, 1$: chọn một đỉnh $v$ chưa được chọn có nhãn lớn nhất theo thứ tự từ điển. Cho $\sigma_{n+1-i} = v$. Thêm số $i$ vào cuối nhãn của mỗi đỉnh kề của $v$ chưa được chọn.
:::

Một nhãn là một danh sách số giảm dần. Một đỉnh có các đỉnh kề được chọn sớm hơn có nhãn lớn hơn, nên phép tìm kiếm thăm các đỉnh giống như một phép tìm kiếm theo chiều rộng.

```go file=examples/D3/coloring/coloring.go region=lexbfs
n := g.N()
label := make([][]int, n)
done := make([]bool, n)
order := make([]int, 0, n)
for i := n; i > 0; i-- {
    best := -1 // a vertex left with the largest label
    for v := 0; v < n; v++ {
        if !done[v] && (best < 0 || slices.Compare(label[v], label[best]) > 0) {
            best = v
        }
    }
    done[best] = true
    order = append(order, best)
    for _, w := range g.Neighbors(best) {
        if !done[w] {
            label[w] = append(label[w], i)
        }
    }
}
return order
```

::: theorem thm:vcol-lexbfs (Rose, Tarjan và Lueker) {lean="none: a statement about the output of the LexBFS algorithm, and Mathlib has no model of it"}
Một đồ thị $G$ là đồ thị dây cung khi và chỉ khi đảo ngược của thứ tự từ @alg:vcol-lexbfs là một thứ tự khử hoàn hảo.
:::

Chiều “khi” là @thm:vcol-chordal-peo, và ta bỏ qua chiều kia. Với một cấu trúc dữ liệu tốt hơn, phép tìm kiếm và phép kiểm tra thứ tự mất thời gian $O(n + m)$. Chương trình mất thời gian $O(n^2)$. Hàm `Chordal` chạy phép tìm kiếm và kiểm tra thứ tự, còn `ChordalColor` tô màu tham lam theo thứ tự tìm kiếm, như trong @fig:vcol-chordal.

::: figure fig:vcol-chordal {fig=d3-vcol-chordal width=1.0}
Một đồ thị dây cung có tám đỉnh. (a) Các số cho một thứ tự khử hoàn hảo, đảo ngược của thứ tự từ @alg:vcol-lexbfs. Các đỉnh kề đứng sau của mỗi đỉnh tạo thành một clique. (b) Tô màu tham lam theo thứ tự tìm kiếm dùng bốn màu, bằng số đỉnh của clique ở giữa.
:::

## Các định lý về đồ thị hoàn hảo

Ta phát biểu hai định lý mà không chứng minh. Năm 1961 C. Berge đã đưa ra giả thuyết về cả hai [@berge1961].

::: theorem thm:vcol-perfect-graph (Định lý đồ thị hoàn hảo) {lean="none: the perfect graph theorem is not in Mathlib; the proof is long"}
Một đồ thị là hoàn hảo khi và chỉ khi phần bù của nó hoàn hảo.
:::

L. Lovász chứng minh điều này năm 1972 [@lovasz1972b]. Một chu trình lẻ cảm sinh $C_{2r+1}$ với $r \ge 2$ được gọi là một [lỗ lẻ]{.idx}, và phần bù của một lỗ lẻ là một [phản lỗ lẻ]{.idx}. Một đồ thị hoàn hảo không chứa cái nào trong hai loại này, theo nhận xét sau @def:vcol-perfect và theo định lý đồ thị hoàn hảo.

::: theorem thm:vcol-strong-perfect (Định lý đồ thị hoàn hảo mạnh) {lean="none: the strong perfect graph theorem is not in Mathlib; its proof has about 150 pages"}
Một đồ thị là hoàn hảo khi và chỉ khi nó không chứa lỗ lẻ và không chứa phản lỗ lẻ.
:::

M. Chudnovsky, N. Robertson, P. Seymour và R. Thomas chứng minh điều này năm 2006, trong một bài báo dài 179 trang [@chudnovsky2006].

::: check chk:vcol-perfect
1. Bánh xe $W_5$ có hoàn hảo không? $W_6$, với vành gồm sáu đỉnh, có hoàn hảo không?
2. Những đỉnh nào của một cây là đỉnh đơn hình? Hãy mô tả một thứ tự khử hoàn hảo của một cây.
3. Chỉ ra rằng một đồ thị trong đó mọi đỉnh đều là đỉnh đơn hình là một hợp rời của các đồ thị đầy đủ.
:::
