---
title: "Các đồ thị hai phía dày"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/07-canp-dense.md
source_hash: "2783ce34"
translator: agent
reviewed_by: ""
---

@thm:canp-broder và @cor:canp-perfect-count cần một cận đa thức của $q = m_{n-1}/m_n$. Sau đây là lớp đồ thị mà Broder đã đặt câu hỏi cho nó. Một đồ thị hai phía với các phía $U$ và $W$, mỗi phía có $n$ đỉnh, là *dày* nếu mỗi đỉnh có ít nhất $n/2$ láng giềng.

::: proposition prop:canp-dense-ratio (Các đồ thị dày có ít cặp ghép gần hoàn hảo) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from the Hall theorem in Mathlib and Finset.card_le_card_of_injOn"}
Cho $G$ là một đồ thị hai phía dày với các phía $U$ và $W$, mỗi phía có $n \ge 1$ đỉnh. Khi đó $G$ có một cặp ghép hoàn hảo, và
$$
m_{n-1} \le n^2 \, m_n , \qquad \text{nên} \qquad q \le n^2 .
$$
:::

::: proof
Trước hết chúng ta kiểm tra điều kiện Hall cho $U$. Cho $\emptyset \ne S \subseteq U$. Nếu $|S| \le n/2$ thì $|N(S)| \ge n/2 \ge |S|$, vì chỉ một đỉnh của $S$ đã có $n/2$ láng giềng. Nếu $|S| > n/2$ thì mỗi $w \in W$ có ít nhất $n/2$ láng giềng trong $U$, và $|N(w)| + |S| > n$, nên $w$ có một láng giềng trong $S$. Khi đó $N(S) = W$ và $|N(S)| = n \ge |S|$. Theo định lý Hall (@thm:hall), có một cặp ghép phủ $U$, và cặp ghép đó là hoàn hảo.

Bây giờ cho $N$ là một cặp ghép gần hoàn hảo với các lỗ $u \in U$ và $v \in W$. Chúng ta định nghĩa một cặp ghép hoàn hảo $f_{u,v}(N)$.

1. Nếu $uv$ là một cạnh, cho $f_{u,v}(N) = N + uv$.
2. Nếu không, mọi láng giềng của $u$ nằm trong $W - v$ và được $N$ phủ. Cho $A$ là tập các đỉnh được ghép với chúng trong $N$. Khi đó $A \subseteq U - u$ và $|A| \ge n/2$. Mọi láng giềng của $v$ nằm trong $U - u$, và có ít nhất $n/2$ láng giềng như vậy. Vì $|U - u| = n - 1 < |A| + |N(v)|$, có một đỉnh $z \in A$ là láng giềng của $v$. Cho $w$ là láng giềng nhỏ nhất của $u$ mà đỉnh $z$ được ghép với nó trong $N$ là một láng giềng của $v$, và cho $f_{u,v}(N) = N - wz + uw + zv$.

Trong trường hợp 2, đường đi $u, w, z, v$ là luân phiên, và cặp ghép mới phủ $u$ và $v$. Vậy trong cả hai trường hợp, $f_{u,v}(N)$ là hoàn hảo. Cho trước $u$, $v$ và $M = f_{u,v}(N)$, chúng ta tìm lại được $N$: nếu $uv \in M$ thì trường hợp 1 xảy ra, vì trong trường hợp 2 cặp $uv$ không phải là một cạnh, và $N = M - uv$. Nếu không, cho $w$ là đỉnh được ghép với $u$ trong $M$ và $z$ là đỉnh được ghép với $v$, và khi đó $N = M - uw - zv + wz$. Vậy $f_{u,v}$ là đơn ánh trên $\mathcal{M}(u, v)$, và $|\mathcal{M}(u, v)| \le m_n$. Lấy tổng trên $n^2$ cặp $(u, v)$ cho $m_{n-1} \le n^2 m_n$.
:::

Ánh xạ $f_{u,v}$ trong chương trình nhận một cặp ghép gần hoàn hảo của một đồ thị hai phía và trả về cặp ghép hoàn hảo của chứng minh. Phép thử `TestDense` kiểm tra với một số đồ thị dày rằng ánh xạ đó được xác định và là đơn ánh, và rằng $q \le n^2$.

```go file=examples/D15/matchings/dense.go region=dense-extend
// DenseExtend returns the perfect matching f(s) of Section 11.7 for a
// near-perfect matching s with the holes u < v of a bipartite graph: s + uv
// if uv is an edge; else s - wz + uw + zv for the least neighbour w of u
// whose partner z in s is a neighbour of v. It reports false if there is
// no such w.
func (g *Graph) DenseExtend(s uint64) (uint64, bool) {
    h := g.Holes(s)
    if len(h) != 2 {
        return 0, false
    }
    u, v := h[0], h[1]
    if e := g.Edge(u, v); e >= 0 {
        return s | 1<<uint(e), true
    }
    for w := 0; w < g.N; w++ {
        uw := g.Edge(u, w)
        if uw < 0 {
            continue
        }
        wz := g.matchedEdge(s, w)
        if wz < 0 {
            continue
        }
        z := g.Edges[wz][0] + g.Edges[wz][1] - w
        if zv := g.Edge(z, v); zv >= 0 {
            return s&^(1<<uint(wz)) | 1<<uint(uw) | 1<<uint(zv), true
        }
    }
    return 0, false
}
```

::: example ex:canp-k44-minus (Một đồ thị dày)
Hãy xóa một cặp ghép hoàn hảo khỏi $K_{4,4}$. Mỗi đỉnh giữ lại $3 \ge 2$ láng giềng, nên đồ thị là dày. Các cặp ghép hoàn hảo của nó là các hoán vị của $4$ phần tử không có điểm bất động, nên $m_4 = 9$. Chương trình đếm được $m_3 = 44$, nên $q = \frac{44}{9} \approx 4.9$, nhỏ hơn nhiều so với $n^2 = 16$. Chương trình cũng tìm được $q = n$ với $K_{3,3}$, $K_{4,4}$ và $K_{5,5}$. Các chu trình $C_6$ và $C_8$ cũng dày, với $q = \frac92 \le 9$ và $q = 8 \le 16$.
:::

Bây giờ cho $A$ là một ma trận $n \times n$ với các phần tử trong $\{0, 1\}$. Vĩnh thức của nó
$$
\operatorname{per} A = \sum_{\sigma} \prod_{i=1}^{n} a_{i \sigma(i)} ,
$$
với tổng lấy trên mọi hoán vị $\sigma$ của $\{1, \dots, n\}$, đếm các hoán vị với $a_{i \sigma(i)} = 1$ với mọi $i$. Đây là các cặp ghép hoàn hảo của đồ thị hai phía $G_A$ với các phía $\{1, \dots, n\}$ và $\{1', \dots, n'\}$ và các cạnh $i j'$ với $a_{ij} = 1$. Vậy $\operatorname{per} A = m_n(G_A)$.

::: corollary cor:canp-dense-permanent (Các vĩnh thức dày) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Matrix.permanent"}
Có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho vĩnh thức của các ma trận $n \times n$ với các phần tử trong $\{0, 1\}$ mà trong đó mỗi tổng hàng và mỗi tổng cột ít nhất là $n/2$.
:::

::: proof
Các tổng hàng và các tổng cột là các bậc trong $G_A$, nên $G_A$ là dày. Theo @prop:canp-dense-ratio, $q \le n^2$, và @cor:canp-perfect-count với $\hat q = n^2$ cho sơ đồ. Thời gian chạy của nó là một đa thức theo $n$, $1/\varepsilon$ và $\max\{1, \ln(1/\delta)\}$, vì $m \le n^2$.
:::

Chính xích Broder cũng trộn nhanh ở đây. Theo @thm:canp-broder và $q \le n^2$, khe phổ của nó ít nhất là $1/(8 m n (1 + n^2)^2)$. Năm 1989, Jerrum và Sinclair chứng minh một cận đa thức cho các đồ thị dày, với độ dẫn ít nhất là $1/(12 n^6)$, và họ gọi đó là kết quả trộn nhanh đầu tiên mà họ biết cho một xích như vậy [@jerrumsinclair1989, Section 1 and Theorem 3.2].

Trong định nghĩa của tính dày, không thể hạ cận $n/2$ xuống $n/2 - 1$. @exr:canp-no-perfect cho một đồ thị hai phía trong đó mỗi đỉnh có ít nhất $n/2 - 1$ láng giềng và không có cặp ghép hoàn hảo nào.

::: check chk:canp-dense

1. Chu trình $C_{10}$ có dày không? Hãy so sánh tỉ số $q$ của nó với $n^2$.
2. Trong trường hợp 2 của chứng minh, tại sao mọi láng giềng của $v$ nằm trong $U - u$, và tại sao tất cả chúng đều được $N$ phủ?
:::
