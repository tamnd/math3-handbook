---
title: "Lời giải"
source: content/G26-convex-geometry/04-face-numbers/solutions.md
source_hash: "5fff3c8d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fltc-opening

1. Hình chóp đáy vuông có các đỉnh là $4$ góc của hình vuông và đỉnh chóp, có các cạnh là $4$ cạnh của hình vuông và $4$ cạnh đi tới đỉnh chóp, và có các mặt tối đa là hình vuông cùng $4$ tam giác. Vậy $f = (5, 8, 5)$, và $5 - 8 + 5 = 2$.
2. Một mặt có số chiều $k$ của $[0, 1]^5$ để tự do $k$ tọa độ, và cố định mỗi tọa độ trong $5 - k$ tọa độ còn lại tại $0$ hoặc tại $1$. Vậy $f_k = \binom{5}{k} 2^{5 - k}$, với $f_0 = 32$ và $f_4 = 10$.
3. Mỗi tập gồm $j$ đỉnh trong $5$ đỉnh sinh ra một mặt, nên $f_{j-1} = \binom{5}{j}$, và từ $f_{-1}$ tới $f_4$ ta có $f = (1, 5, 10, 10, 5, 1)$. Tổng đan dấu là $1 - 5 + 10 - 10 + 5 - 1 = 0$.
:::

::: answer chk:fltc-lattice

1. Dàn này gồm $\varnothing$, $4$ đỉnh, $4$ cạnh và hình vuông, nên có $10$ phần tử. Các đoạn có độ dài $2$ là $[\varnothing, E]$ với $4$ cạnh $E$ và $[\{v\}, P]$ với $4$ đỉnh $v$, nên có $8$ đoạn như vậy. Mỗi đoạn có $4$ phần tử.
2. Đoạn này gồm $\{0\}$, hai cạnh $[0, e_1]$ và $[0, e_2]$, và chính $G$.
3. Ở đây $Q$ có số chiều $3 - 1 - 1 = 1$, nên nó là một đoạn thẳng. Hai đỉnh của nó ứng với hai hình vuông của hình lập phương chứa $E$.
:::

::: answer chk:fltc-shelling

1. Các hàng là $\pm x_1 \le 1$ và $\pm x_2 \le 1$, nên các vectơ $a_i$ là $\pm e_1$ và $\pm e_2$. Với $c = (2, 1)$, các số là $t(x_+) = 2$, $t(y_+) = 1$, $t(y_-) = -1$ và $t(x_-) = -2$. Các số này khác nhau và khác $0$, và thứ tự bóc vỏ theo đường thẳng là $x_+, y_+, y_-, x_-$.
2. Không. Các cạnh $x_+$ và $x_-$ không cắt nhau, nên cạnh thứ hai không cắt cạnh thứ nhất tại đầu mút nào.
3. Mặt tối đa $y_-$ cắt mỗi mặt $z_+$, $x_+$ và $x_-$ theo một cạnh, và nó không cắt $y_+$. Ba cạnh này là cạnh trên và hai cạnh bên của hình vuông $y_-$, và chúng tạo thành một đường gấp khúc. Theo thứ tự cạnh trên, một cạnh bên, cạnh bên kia, cạnh dưới, mỗi cạnh cắt các cạnh trước nó tại các đầu mút. Vậy thứ tự này là một thứ tự bóc vỏ của hình vuông, và hợp của ba cạnh là phần đầu của thứ tự đó, với $r_5 = 3$.
:::

::: answer chk:fltc-euler

1. Theo @thm:fltc-euler, $V - E + F = 2$, nên $F = 2 - 10 + 15 = 7$.
2. Theo @lem:fltc-pyramid-prism với $f(Q) = (8, 12, 6)$ và $f_{-1}(Q) = f_3(Q) = 1$, hình chóp có $f = (9, 20, 18, 7)$ và hình lăng trụ có $f = (16, 32, 24, 8)$. Các tổng đan dấu là $9 - 20 + 18 - 7 = 0$ và $16 - 32 + 24 - 8 = 0$, và $1 - (-1)^4 = 0$.
3. Các nút là hình vuông và $4$ tam giác. Hình vuông có chung một cạnh với mỗi tam giác, và mỗi tam giác có chung một cạnh với hai tam giác bên cạnh nó. Đồ thị này liên thông, như @cor:fltc-facet-graph đã nói.
:::

::: answer chk:fltc-h-vector

1. Với $d = 3$, các phương trình là $f_3 = h_0$, $f_2 = 3 h_0 + h_1$, $f_1 = 3 h_0 + 2 h_1 + h_2$ và $f_0 = h_0 + h_1 + h_2 + h_3$, trong đó $f_3 = 1$. Vậy $h_0 = 1$, $h_1 = 5 - 3 = 2$, $h_2 = 9 - 3 - 4 = 2$ và $h_3 = 6 - 5 = 1$, tức là $h = (1, 2, 2, 1)$.
2. Đó là đỉnh $(1, 1, 1)$. Tại một đỉnh $x$, cạnh theo hướng $\pm e_k$ đi xuống nếu $x_k = 1$, vì khi đó nó đi tới $x - e_k$.
3. Theo công thức của @sec:fltc-h-vector, $f_0 = \binom{4}{1} h_0 + h_1 = 6$ và $f_3 = h_0 + \dots + h_4 = 9$.
:::

::: answer chk:fltc-steinitz

1. Với $(7, 12, 7)$, ta có $7 - 12 + 7 = 2$, và hai lần $24 \ge 21$, nên câu trả lời là có. Với $(5, 7, 4)$, ta có $2E = 14 < 15 = 3V$, nên câu trả lời là không.
2. Ở đây $V = F = 6$ và $m = 2V - F - 1 = 5$, với $F - V = 0$ lần đặt hình chóp. Vậy chứng minh cho hình chóp trên một ngũ giác, với $f = (6, 10, 6)$.
3. Hệ thức Euler cho $E = 8 + 6 - 2 = 12$. Khi đó $2E = 24 = 4F$, và tổng của $8$ bậc là $24$, trong đó mỗi bậc ít nhất bằng $3$. Vậy mỗi đỉnh có bậc $3$, và đa diện lồi này có kiểu đều $(4, 3)$ của hình lập phương.
:::

::: answer chk:fltc-cyclic

1. Với $S = \{1, 2, 4, 5\}$, các số nằm ngoài $S$ là $3, 6, 7$. Giữa $3$ và $6$ có $4, 5$, giữa $3$ và $7$ có $4, 5$, và giữa $6$ và $7$ không có số nào. Mọi số đếm đều chẵn, nên $S$ là một mặt tối đa. Với $S = \{1, 3, 4, 6\}$, các số $5$ và $7$ nằm ngoài $S$, và giữa chúng chỉ có một số $6$. Vậy $S$ không phải là mặt tối đa.
2. Với $d = 4$, số này là $n(n - 3)/2 = 10 \cdot 7 / 2 = 35$.
3. Theo @prop:fltc-neighborly, mỗi tập gồm nhiều nhất $d/2 = 2$ đỉnh sinh ra một mặt. Mặt $[v_2, v_9]$ có số chiều $1$, nên nó là một cạnh.
:::

::: answer chk:fltc-upper-bound

1. Ở đây $n = 8$ và $d = 4$. Theo phần 1 và phần 2, $(k + 1) h_{k+1} + (4 - k) h_k = \sum_F h_k(F) \le 8 h_k$, nên $(k + 1) h_{k+1} \le (4 + k) h_k$. Với $h_0 = 1$, ta được $h_1 \le 4$ và $2 h_2 \le 5 h_1 \le 20$, nên $h_2 \le 10$.
2. Theo @thm:fltc-upper-bound, $f_1 \le f_1(C(9, 4)) = \binom{9}{2} = 36$, vì $C(9, 4)$ là đa diện láng giềng.
3. Ta có $g_0 = 1$, $g_1 = 4 - 1 = 3$ và $g_2 = 10 - 4 = 6$, nên $g = (1, 3, 6)$. Với $k = 2$, đẳng thức $6 = \binom{4}{2}$ cho $\partial^2(6) = \binom{3}{1} = 3 \le g_1 = 3$. Điều kiện được thỏa mãn, với dấu bằng.
:::

::: answer chk:fltc-graphs

1. Ta có $f^{O_\ell} = 1 \cdot 1 + 4 \cdot 2 + 4 \cdot 4 + 1 \cdot 8 = 33$. Hình lăng trụ có $f = (10, 15, 7)$ và có chính mặt $P$, nên nó có $10 + 15 + 7 + 1 = 33$ mặt khác rỗng, như @thm:fltc-kalai đã nói.
2. Đó là ba đỉnh kề với $0$, tức là $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Sau khi bỏ chúng đi, không có liên kết nào nối $0$ với bốn đỉnh còn lại.
3. Một đồ thị liên thông trong đó mỗi nút có bậc $1$ có đúng hai nút và một liên kết. Vậy các tập cần tìm là các cặp đầu mút của $12$ cạnh.
:::

## Bài tập

::: solution exr:fltc-prisms
Cho $G$ là một đa giác có $m$ đỉnh trong $\mathbb{R}^2$. Theo @thm:fltc-euler, một đa giác có số cạnh bằng số đỉnh, nên $f(G) = (m, m)$. Theo @lem:fltc-pyramid-prism với $f_{-1}(G) = f_2(G) = 1$, hình chóp có $f = (m + 1, m + m, m + 1) = (m + 1, 2m, m + 1)$, và hình lăng trụ $G \times [0, 1]$ có $f = (2m, 2m + m, 2 + m) = (2m, 3m, m + 2)$.

Với song chóp, cho $G'$ là một đa giác có $m$ đỉnh với $0 \in \operatorname{int} G'$, và đặt $B = \operatorname{conv}((G' \times \{0\}) \cup \{ \pm e_3 \})$. Theo @prop:pltp-polar-faces, đa diện cực $G = G'^{\circ}$ là một đa giác có $m$ đỉnh, và theo @thm:pltp-polar, phần 1, $G = \{ y : \langle v, y \rangle \le 1 \}$ với $v$ chạy trên các đỉnh của $G'$. Vậy $G \times [-1, 1]$ có các hàng $\langle (v, 0), x \rangle \le 1$ và $\pm x_3 \le 1$, và $0$ là một điểm trong. Theo @thm:pltp-polar, phần 3, đa diện cực của nó là $B$. Hình lăng trụ $G \times [-1, 1]$ là ảnh của $G \times [0, 1]$ qua một ánh xạ afin, nên @prop:pltp-polar-faces cho $f(B) = (m + 2, 3m, 2m)$.

Hệ thức Euler đúng trong cả ba trường hợp: $(m + 1) - 2m + (m + 1) = 2$, $2m - 3m + (m + 2) = 2$ và $(m + 2) - 3m + 2m = 2$. Chương trình của chúng tôi tìm được các vectơ này với $m = 3, \dots, 7$.
:::

::: solution exr:fltc-cube-euler
Dùng quy nạp theo $d$. Với $d = 1$, đoạn thẳng có $f_0 = 2 = \binom{1}{0} 2^1$. Với $d \ge 2$, ta có $[0, 1]^d = [0, 1]^{d-1} \times [0, 1]$. Theo @lem:fltc-pyramid-prism, phần 2, $f_0 = 2 \cdot 2^{d-1} = 2^d$, và với $1 \le k \le d - 1$,
$$ f_k = 2 \binom{d - 1}{k} 2^{d - 1 - k} + \binom{d - 1}{k - 1} 2^{d - k} = 2^{d - k} \Bigl( \binom{d - 1}{k} + \binom{d - 1}{k - 1} \Bigr) = \binom{d}{k} 2^{d - k}, $$
theo quy tắc Pascal (@def:binomial-coefficient). Với $k = d - 1$, số hạng thứ nhất dùng $f_{d-1}([0, 1]^{d-1}) = 1$, và số này khớp với công thức $\binom{d - 1}{d - 1} 2^0$.

Theo @thm:binomial-theorem, $\sum_{k=0}^{d} (-1)^k \binom{d}{k} 2^{d - k} = (2 - 1)^d = 1$. Số hạng với $k = d$ là $(-1)^d$, nên $\sum_{k=0}^{d-1} (-1)^k f_k = 1 - (-1)^d$, như @thm:fltc-euler đã nói. Với $d = 3$, đẳng thức này là $8 - 12 + 6 = 2$.
:::

::: solution exr:fltc-cube-h
Các hàng của hình lập phương là $x_k \le 1$ và $-x_k \le 0$. Tại một đỉnh $x$, với mỗi $k$, đúng một trong hai hàng ứng với $k$ là tích cực. Vậy $x$ nằm trong đúng $d$ mặt tối đa, và hình lập phương là đa diện đơn. Trong @lem:fltc-simple-vertex, hàng tích cực ứng với $k$ là $\langle e_k, x \rangle \le 1$ nếu $x_k = 1$, với $w_k = -e_k$, và là $\langle -e_k, x \rangle \le 0$ nếu $x_k = 0$, với $w_k = e_k$. Vậy $\ell(w_k) = -1$ nếu $x_k = 1$ và $\ell(w_k) = 1$ nếu $x_k = 0$. Do đó $\ell$ là hàm tổng quát, và $\delta(x)$ là số tọa độ của $x$ bằng $1$. Có $\binom{d}{i}$ đỉnh như vậy với $\delta = i$, nên $h_i = \binom{d}{i}$. Với $d = 3$, ta được $(1, 3, 3, 1)$, như trong @sec:fltc-h-vector.
:::

::: solution exr:fltc-edges
Câu trả lời là $E = 6$ và mọi $E \ge 8$. Tứ diện có $6$ cạnh, và Mục 4.6 chứng minh rằng không có đa diện lồi nào có số chiều $3$ với $7$ cạnh. Với $E = 2m$ và $m \ge 4$, hình chóp trên một đa giác có $m$ đỉnh có $f = (m + 1, 2m, m + 1)$ (@exr:fltc-prisms). Với $E = 2m + 3$ và $m \ge 3$, lấy $(V, E, F) = (m + 2, 2m + 3, m + 3)$. Bộ ba này có $V - E + F = 2$, có $2E = 4m + 6 \ge 3m + 9 = 3F$ vì $m \ge 3$, và có $2E \ge 3m + 6 = 3V$. Vậy @thm:fltc-three-vectors cho một đa diện lồi. Chứng minh của định lý đó cho một hình chóp đặt trên một tam giác của hình chóp trên một đa giác có $m$ đỉnh. Chương trình của chúng tôi dựng các đa diện lồi này với $E = 6, 8, 9, \dots, 15$.
:::

::: solution exr:fltc-gale-six
Một *khối liền* của $S$ là một tập lớn nhất gồm các số liên tiếp nằm trong $S$. Điều kiện chẵn Gale nói rằng mỗi khối liền nằm ngặt giữa hai số ngoài $S$ có độ dài chẵn, vì số đếm giữa hai số ngoài $S$ là tổng của các độ dài như vậy. Các khối liền chứa $1$ hoặc $6$ có thể có độ dài bất kỳ. Cho $|S| = 3$.

- Nếu $1, 6 \notin S$, thì mọi khối liền đều có độ dài chẵn, nhưng tổng $3$ là số lẻ. Vậy không có tập $S$ nào như vậy là mặt tối đa.
- Nếu $1 \in S$ và $6 \notin S$, thì khối liền của $1$ có độ dài lẻ, bằng $1$ hoặc $3$. Trường hợp này cho $\{1, 2, 3\}$, $\{1, 3, 4\}$ và $\{1, 4, 5\}$.
- Nếu $6 \in S$ và $1 \notin S$, thì tương tự ta được $\{4, 5, 6\}$, $\{3, 4, 6\}$ và $\{2, 3, 6\}$.
- Nếu $1, 6 \in S$, thì số thứ ba phải đứng sát $1$ hoặc sát $6$. Trường hợp này cho $\{1, 2, 6\}$ và $\{1, 5, 6\}$.

Vậy $C(6, 3)$ có $8$ mặt tối đa nêu trên, phù hợp với $f(C(6, 3)) = (6, 12, 8)$. Chương trình của chúng tôi tìm được đúng $8$ tập này từ các tọa độ.
:::

::: solution exr:fltc-compute-gale
Một chương trình duyệt qua $\binom{n}{d}$ tập $S$. Với mỗi cặp $i < j$ các số nằm ngoài $S$, chương trình đếm các phần tử của $S$ nằm giữa chúng, và giữ lại $S$ nếu mọi số đếm đều chẵn. Hàm `Gale` dưới đây đi qua $1, \dots, n$ một lần, và đếm các phần tử của $S$ kể từ số cuối cùng nằm ngoài $S$. Chỉ cần kiểm tra mỗi cặp gồm hai số ngoài $S$ đứng kế tiếp nhau, tức là giữa chúng không có số nào khác nằm ngoài $S$, vì mỗi số đếm giữa hai số ngoài $S$ là tổng của các số đếm như vậy.

```go file=examples/G26/faces/faces.go region=gale
// Gale reports whether the set S of numbers in 1, ..., n satisfies Gale's
// evenness condition: between any two numbers outside S lies an even
// number of elements of S.
func Gale(n int, S Set) bool {
    in := make([]bool, n+1)
    for _, s := range S {
        in[s] = true
    }
    last, count := 0, 0
    for i := 1; i <= n; i++ {
        switch {
        case in[i]:
            count++
        case last > 0 && count%2 == 1:
            return false
        default:
            last, count = i, 0
        }
    }
    return true
}

// GaleFacets lists the sets of d numbers in 1, ..., n that satisfy Gale's
// condition. By Gale's theorem they are the facets of C(n, d).
func GaleFacets(n, d int) []Set {
    var out []Set
    subsets(n, d, func(S Set) {
        if Gale(n, S) {
            out = append(out, append(Set{}, S...))
        }
    })
    return out
}
```

Theo công thức trong @thm:fltc-upper-bound với $j = d$, tổng các thành phần của $H$ là $f_{d-1}(C(n, d))$. Kiểm thử `TestGaleCounts` trong `examples/G26/faces` dùng `UpperBoundF` cho công thức đó và so sánh hai số với $2 \le d \le 8$ và $d + 1 \le n \le 14$. Hai số bằng nhau trong cả $63$ trường hợp. Chẳng hạn, $C(12, 6)$ có $112$ mặt tối đa và $C(11, 5)$ có $56$ mặt tối đa. Cả hai số đếm này cũng khớp với các công thức tường minh của @exr:fltc-facet-count.
:::

::: solution exr:fltc-small-facet
Giả sử rằng mỗi mặt tối đa có ít nhất $6$ cạnh. Theo @prop:pltp-ridge, mỗi cạnh nằm trong đúng hai mặt tối đa, nên $2E \ge 6F$. Như trong Mục 4.6, mỗi đỉnh nằm trên ít nhất $3$ cạnh, nên $2E \ge 3V$. Khi đó $V - E + F \le \frac{2}{3} E - E + \frac{1}{3} E = 0$, điều này mâu thuẫn với @thm:fltc-euler. Khối mười hai mặt cho thấy không thể thay $5$ bởi $4$.
:::

::: solution exr:fltc-vertex-figure
Cho $P$ là một đa diện đơn có số chiều $d$ và $v$ là một đỉnh. Một hình đỉnh $Q$ tại $v$ có số chiều $d - 1$, và các đỉnh của nó ứng với các cạnh của $P$ tại $v$ (Mục 4.2). Theo @lem:fltc-simple-vertex, phần 3, có đúng $d$ cạnh như vậy. Một đa diện lồi là bao lồi của các đỉnh của nó (@prop:pltp-faces, phần 4), nên $d$ điểm này sinh ra một không gian afin có số chiều $d - 1$. Do đó chúng độc lập afin, và $Q$ là một đơn hình.

Bây giờ cho $d = 3$, và cho mỗi đỉnh có bậc $3$. Một hình đỉnh $Q$ tại $v$ là một đa giác có $3$ đỉnh, nên theo @thm:fltc-euler nó có $3$ cạnh. Các cạnh của $Q$ là các mặt tối đa của nó, và chúng ứng với các mặt tối đa của $P$ chứa $v$. Vậy $v$ nằm trong đúng $3$ mặt tối đa, và $P$ là đa diện đơn.
:::

::: solution exr:fltc-lean-h-to-f
Theo @thm:fltc-h-vector và @thm:binomial-theorem,
$$ \sum_{k=0}^{d} f_k y^k = \sum_{i=0}^{d} h_i \sum_{k} \binom{d - i}{k} y^k = \sum_{i=0}^{d} h_i (1 + y)^{d - i}. $$
Đặt $y = x - 1$. Khi đó $\sum_k f_k (x - 1)^k = \sum_i h_i x^{d - i}$. Khai triển $(x - 1)^k$ theo @thm:binomial-theorem và so sánh các hệ số của $x^{d - i}$, ta được
$$ h_i = \sum_{k \ge d - i} (-1)^{k - d + i} \binom{k}{d - i} f_k. $$
Với $d = 3$, các công thức này là $h_0 = f_3$, $h_1 = f_2 - 3 f_3$, $h_2 = f_1 - 2 f_2 + 3 f_3$ và $h_3 = f_0 - f_1 + f_2 - f_3$. Hình lập phương với $f = (8, 12, 6, 1)$ cho $h = (1, 3, 3, 1)$.

Trong Lean, ta phát biểu ánh xạ từ $h$ sang $f$ với $d = 3$ dưới dạng bốn giả thiết, và chứng minh bốn công thức. Lệnh `subst` thế các giả thiết vào, và lệnh `ring` kiểm tra mỗi đồng nhất thức đa thức. Đoạn mã dưới đây chạy được trên máy thử của chúng tôi với Mathlib.

```lean
import Mathlib.Tactic.Ring

theorem h_of_f (h₀ h₁ h₂ h₃ f₀ f₁ f₂ f₃ : ℤ)
    (e₀ : f₀ = h₀ + h₁ + h₂ + h₃) (e₁ : f₁ = 3 * h₀ + 2 * h₁ + h₂)
    (e₂ : f₂ = 3 * h₀ + h₁) (e₃ : f₃ = h₀) :
    h₀ = f₃ ∧ h₁ = f₂ - 3 * f₃ ∧ h₂ = f₁ - 2 * f₂ + 3 * f₃ ∧
      h₃ = f₀ - f₁ + f₂ - f₃ := by
  subst e₀ e₁ e₂ e₃
  exact ⟨by ring, by ring, by ring, by ring⟩

theorem f_of_h (h₀ h₁ h₂ h₃ f₀ f₁ f₂ f₃ : ℤ)
    (e₀ : h₀ = f₃) (e₁ : h₁ = f₂ - 3 * f₃) (e₂ : h₂ = f₁ - 2 * f₂ + 3 * f₃)
    (e₃ : h₃ = f₀ - f₁ + f₂ - f₃) :
    f₀ = h₀ + h₁ + h₂ + h₃ ∧ f₁ = 3 * h₀ + 2 * h₁ + h₂ ∧
      f₂ = 3 * h₀ + h₁ ∧ f₃ = h₀ := by
  subst e₀ e₁ e₂ e₃
  exact ⟨by ring, by ring, by ring, by ring⟩
```

Hai định lý này nói rằng hai ánh xạ là ngược của nhau.
:::

::: solution exr:fltc-simplicial-four
Mỗi mặt tối đa là một đơn hình có số chiều $3$ với $4$ mặt tối đa có số chiều $2$. Theo @lem:fltc-faces-of-face, các mặt này là các mặt của $P$, và theo @prop:pltp-ridge, mỗi mặt có số chiều $2$ của $P$ nằm trong đúng hai mặt tối đa. Đếm các cặp gồm một mặt có số chiều $2$ và một mặt tối đa chứa nó, ta được $4 f_3 = 2 f_2$. Với $d = 4$, hệ thức Euler là $f_0 - f_1 + f_2 - f_3 = 0$. Cùng với $f_2 = 2 f_3$, hệ thức này cho $f_3 = f_1 - f_0$ và $f_2 = 2 (f_1 - f_0)$. Với $C(7, 4)$, ta được $f_3 = 21 - 7 = 14$ và $f_2 = 28$. Chương trình của chúng tôi kiểm tra quy tắc này trên $C(6, 4)$, $C(7, 4)$, $C(8, 4)$ và trên đa diện chữ thập với $f = (8, 24, 32, 16)$.
:::

::: solution exr:fltc-permutahedron-h
Theo @prop:pltp-permutahedron, phần 2, một đỉnh $x$ là phân hoạch có thứ tự thành các tập một phần tử $\{p_1\}, \dots, \{p_n\}$, trong đó $p_k$ là vị trí của giá trị $k$ trong $x$. Mặt của $(B_1, \dots, B_r)$ chứa $x$ khi và chỉ khi $B_k = \{ p_j : s_{k-1} < j \le s_k \}$ với mọi $k$. Các mặt tối đa tại $x$ là $(\{p_1, \dots, p_s\}, \{p_{s+1}, \dots, p_n\})$ với $s = 1, \dots, n - 1$. Vậy $x$ nằm trong đúng $n - 1 = \dim \Pi_n$ mặt tối đa, và $\Pi_n$ là đa diện đơn. Các cạnh tại $x$ có một khối $\{p_k, p_{k+1}\}$, nên cạnh tại $x$ ứng với $k$ đi tới đỉnh $x'$ có được từ $x$ bằng cách đổi chỗ hai giá trị $k$ và $k + 1$.

Như trong Mục 4.3, hãy chuyển $\operatorname{aff} \Pi_n$ lên $\mathbb{R}^{n-1}$ bằng một song ánh afin $\varphi$. Song ánh này giữ nguyên các mặt, và $\ell \circ \varphi^{-1}$ là một hàm tuyến tính cộng với một hằng số, có các hiệu dọc theo các cạnh giống như của $\ell$. Lấy $\ell(x) = \sum_i i x_i$. Khi đó $\ell(x') - \ell(x) = p_k (k + 1) + p_{k+1} k - p_k k - p_{k+1} (k + 1) = p_k - p_{k+1}$. Hiệu này khác $0$, nên $\ell$ là hàm tổng quát, và cạnh đó đi xuống khi và chỉ khi $p_k < p_{k+1}$. Vậy $\delta(x)$ là số vị trí tăng của từ $p_1 \dots p_n$. Khi $x$ chạy qua mọi hoán vị, từ này cũng chạy qua mọi hoán vị, và việc đảo ngược từ biến các vị trí tăng thành các vị trí giảm. Do đó $h_i$ là số các hoán vị có $i$ vị trí giảm.

Với $n = 4$, chỉ có $1234$ không có vị trí giảm nào, và chỉ có $4321$ có $3$ vị trí giảm. Theo @thm:fltc-dehn-sommerville, $h_1 = h_2$, và tổng bằng $24$, nên $h = (1, 11, 11, 1)$. Chương trình của chúng tôi tìm được $h(\Pi_5) = (1, 26, 66, 26, 1)$ bằng cách đếm, và kiểm tra rằng khi đó @thm:fltc-h-vector cho f-vectơ của các phân hoạch có thứ tự.
:::

::: solution exr:fltc-octahedron
Hình lập phương $[-1, 1]^3$ là tập $\{ \pm x_k \le 1 \}$, và cũng là bao lồi của $8$ vectơ dấu $s \in \{\pm 1\}^3$. Theo @thm:pltp-polar, phần 1 và phần 3, đa diện cực của nó là khối bát diện $P = \{ x : \langle s, x \rangle \le 1 \text{ với mọi } s \}$. Đây là dạng chuẩn tại $0$, với các mặt tối đa $F_s = \operatorname{conv}\{ s_1 e_1, s_2 e_2, s_3 e_3 \}$ và $t_s = \langle s, c \rangle$.

Với $c = (4, 2, 1)$, các số $t_s = 4 s_1 + 2 s_2 + s_3$ là $\pm 1, \pm 3, \pm 5, \pm 7$. Chúng khác nhau và khác $0$. Thứ tự theo $t_s$ giảm dần là $+++$, $++-$, $+-+$, $+--$, $-++$, $-+-$, $--+$, $---$, và theo @thm:fltc-line-shelling, đó là một thứ tự bóc vỏ. Với $c = (1, 2, 4)$, thứ tự là $+++$, $-++$, $+-+$, $--+$, $++-$, $-+-$, $+--$, $---$, và đó là một thứ tự bóc vỏ thứ hai.

Một thứ tự bắt đầu bằng $F_{+++}$ và $F_{---}$ không phải là thứ tự bóc vỏ. Thật vậy, một điểm nằm trong cả hai mặt sẽ có $\langle s, x \rangle = 1$ và $\langle -s, x \rangle = 1$. Vậy $F_{---} \cap F_{+++} = \varnothing$, nhưng trong @def:fltc-shelling vế phải khác rỗng, vì $r_2 \ge 1$.
:::

::: solution exr:fltc-eight
Với $k \ge 3$, gọi $V_k$ là số các đỉnh có bậc $k$ và $F_k$ là số các mặt tối đa có $k$ cạnh. Mỗi cạnh có hai đầu mút và nằm trong hai mặt tối đa (@prop:pltp-ridge), nên $\sum_k k V_k = 2E = \sum_k k F_k$. Khi đó theo @thm:fltc-euler,
$$ 8 = 4V - 4E + 4F = \sum_k (4 - k) V_k + \sum_k (4 - k) F_k. $$
Vậy $V_3 + F_3 = 8 + \sum_{k \ge 5} (k - 4)(V_k + F_k) \ge 8$. Hình lập phương cho $8 + 0$, khối bát diện cho $0 + 8$, và hình chóp đáy vuông cho $4 + 4$.
:::

::: solution exr:fltc-only-ds
Đặt $e = \lfloor d/2 \rfloor$, và gọi $L$ là tập các vectơ $h \in \mathbb{R}^{d+1}$ với $h_0 = 1$ và $h_i = h_{d-i}$ với mọi $i$. Theo @thm:fltc-dehn-sommerville, mỗi h-vectơ của một đa diện đơn nằm trong $L$. Một vectơ trong $L$ được xác định bởi $h_1, \dots, h_e$, nên $L$ là một không gian con afin có số chiều $e$.

Với $n = d + 1, \dots, d + 1 + e$, đặt $0$ vào phần trong của $C(n, d)$. Theo @prop:pltp-simple-simplicial, đa diện cực của nó là đa diện đơn, và theo chứng minh của @thm:fltc-upper-bound, nó có $h_i = \binom{n - d - 1 + i}{i}$ với $i \le e$. Với $m = n - d - 1$, số này là $p_i(m) = \binom{m + i}{i}$, một đa thức bậc $i$ theo $m$. Giả sử $\sum_{i=0}^{e} \lambda_i p_i(m) = 0$ với $m = 0, \dots, e$. Một đa thức có bậc nhiều nhất là $e$ với $e + 1$ nghiệm thì bằng $0$. Hệ số của $m^e$ cho $\lambda_e = 0$, rồi $\lambda_{e-1} = 0$, và cứ thế tiếp tục. Vậy ma trận vuông $(p_i(m))$ khả nghịch, và $e + 1$ hàng của nó độc lập tuyến tính. Thành phần đầu tiên của mỗi hàng bằng $1$, nên bao afin của các hàng có số chiều $e$. Do đó các h-vectơ của các đa diện đơn có bao afin là $L$.

Cho $\varphi(h) = \langle c, h \rangle - c_0$ triệt tiêu tại mọi h-vectơ này. Khi đó $\varphi = 0$ trên $L$. Viết $L = \{ h : M h = b \}$ với $M$ là ma trận của các hệ thức $h_0 = 1$ và $h_i - h_{d-i} = 0$. Khi đó $c$ trực giao với hạt nhân của $M$, nên $c = M^{\mathsf{T}} \lambda$ với một vectơ $\lambda$ nào đó, và $c_0 = \langle c, h \rangle = \langle \lambda, b \rangle$ với $h \in L$. Vậy $\varphi(h) = \langle \lambda, M h - b \rangle$ là một tổ hợp của các hệ thức. Chương trình của chúng tôi kiểm tra rằng ma trận đó có hạng $e + 1$ với $d \le 10$.
:::

::: solution exr:fltc-stacked
Một đơn hình $\Delta$ có số chiều $d$ có $f_{j-1} = \binom{d+1}{j}$, vì mỗi tập các đỉnh sinh ra một mặt. Theo @thm:binomial-theorem,
$$ \sum_{j=0}^{d} \binom{d + 1}{j} (x - 1)^{d - j} = \frac{x^{d+1} - 1}{x - 1} = 1 + x + \dots + x^d, $$
nên công thức của @sec:fltc-h-vector cho $h(\Delta) = (1, \dots, 1)$.

Cho $P$ là một đa diện đơn hình với $0 \in \operatorname{int} P$, cho $T$ là một mặt tối đa, và cho $P'$ có được từ @lem:fltc-stacking. Mặt tối đa $T$ là một đơn hình có $d$ đỉnh, nên số các mặt của nó có $j - 1$ đỉnh là $\binom{d}{j-1}$. Các mặt mới là $\{p\}$ và các tập $\operatorname{conv}(H \cup \{p\})$, mỗi tập có nhiều hơn $H$ một đỉnh, còn $T$ mất đi. Các mặt tối đa mới $\operatorname{conv}(H \cup \{p\})$, với $H$ là các mặt tối đa của $T$, đều là đơn hình, nên $P'$ là đa diện đơn hình. Với $1 \le j \le d$, số $f_{j-1}$ tăng thêm $\binom{d}{j-1}$, rồi trừ đi $1$ khi $j = d$. Vậy
$$ \sum_{j=1}^{d} \binom{d}{j - 1} (x - 1)^{d - j} - 1 = \frac{x^d - 1}{x - 1} - 1 = x + x^2 + \dots + x^{d-1}. $$
Theo công thức của @sec:fltc-h-vector, $h_i$ tăng thêm $1$ với $1 \le i \le d - 1$, còn $h_0 = h_d = 1$ giữ nguyên. Sau $n - d - 1$ bước, ta có $n$ đỉnh và $h = (1, n - d, \dots, n - d, 1)$. Chương trình của chúng tôi kiểm tra điều này với $d = 3, 4$ và với nhiều nhất ba bước.
:::

::: solution exr:fltc-zero-one
Ta chứng minh một kết quả mạnh hơn. Nếu các đỉnh của $P$ nằm trong $\{0, 1\}^d$ và trùng nhau ở mọi tọa độ ngoài một tập $J$ gồm $k$ tọa độ, thì hai đỉnh bất kỳ có khoảng cách nhiều nhất là $k$. Ta dùng quy nạp theo $k$. Với $k = 0$, chỉ có một đỉnh. Cho $k \ge 1$, và cho $u \ne w$ là hai đỉnh.

- Nếu $u_i = w_i$ với một $i \in J$ nào đó, đặt $F = F(P, e_i)$ khi $u_i = 1$ và $F = F(P, -e_i)$ khi $u_i = 0$. Vì $0 \le x_i \le 1$ trên $P = \operatorname{conv} \operatorname{vert} P$, nên mặt $F$ chứa các đỉnh có $x_i = u_i$. Các đỉnh của $F$ trùng nhau ở mọi tọa độ ngoài $J \setminus \{i\}$, nên theo giả thiết quy nạp, có một đường đi trong $G(F)$ gồm nhiều nhất $k - 1$ liên kết nối $u$ với $w$. Đó cũng là một đường đi trong $G(P)$ (Mục 4.9).
- Nếu $u_i \ne w_i$ với mọi $i \in J$, thì theo @lem:fltc-up-edge, phần 2, $u$ có một đỉnh kề $u'$. Đỉnh này khác $u$ ở một tọa độ $i \in J$ nào đó, nên $u'_i = w_i$. Theo trường hợp thứ nhất, $u'$ và $w$ có khoảng cách nhiều nhất là $k - 1$, nên $u$ và $w$ có khoảng cách nhiều nhất là $k$.

Lấy $J = \{1, \dots, d\}$. Với hình lập phương, lời giải của @exr:fltc-cube-h và @lem:fltc-simple-vertex, phần 3, cho thấy mỗi cạnh tại $x$ có hướng $\pm e_k$ với một $k$ nào đó. Vậy hai đầu mút của một cạnh khác nhau ở đúng một tọa độ, và dọc theo một cạnh, số tọa độ bằng $0$ thay đổi $1$ đơn vị. Số này bằng $d$ tại $0$ và bằng $0$ tại $(1, \dots, 1)$, nên mỗi đường đi giữa hai đỉnh này có ít nhất $d$ liên kết. Do đó đường kính bằng $d$. Chương trình của chúng tôi kiểm tra cận này trên $54$ đa diện lồi ngẫu nhiên thuộc loại này, trong số chiều $3$ và $4$.
:::

::: solution exr:fltc-facet-count
Theo công thức của @sec:fltc-h-vector với $j = d$, số các mặt tối đa là $h_0 + \dots + h_d$, và theo chứng minh của @thm:fltc-upper-bound, $h(C(n, d)) = H$. Đặt $m = n - d$. Theo quy tắc Pascal (@def:binomial-coefficient) và quy nạp theo $r$,
$$ \sum_{i=0}^{r} \binom{m - 1 + i}{i} = \binom{m + r}{r}. $$
Với $d = 2e$, các thành phần $H_i$ với $i < e$ xuất hiện hai lần, còn $H_e$ xuất hiện một lần, nên số các mặt tối đa là
$$ 2 \binom{m + e - 1}{e - 1} + \binom{m + e - 1}{e} = \binom{n - e}{e} + \binom{n - e - 1}{e - 1} = \frac{n}{n - e} \binom{n - e}{e}, $$
vì $m + e - 1 = n - e - 1$ và $\binom{n - e - 1}{e - 1} = \frac{e}{n - e} \binom{n - e}{e}$. Với $d = 2e + 1$, mỗi $H_i$ với $i \le e$ xuất hiện hai lần, nên số các mặt tối đa là $2 \binom{m + e}{e} = 2 \binom{n - e - 1}{e}$. Chẳng hạn, $C(7, 4)$ có $\frac{7}{5} \binom{5}{2} = 14$ mặt tối đa và $C(6, 3)$ có $2 \binom{4}{1} = 8$ mặt tối đa.
:::

::: solution exr:fltc-centrally-symmetric
Lời giải này chỉ là một phác thảo. Nó lấy bất đẳng thức $g_i \ge \binom{d}{i} - \binom{d}{i-1}$ từ Định lý 17.3.9 trong [@billerabjorner2017] và không chứng minh bất đẳng thức đó. Phần còn lại là đầy đủ.

Với $1 \le i \le \lfloor d/2 \rfloor$, các số hạng của tổng triệt tiêu lẫn nhau:
$$ h_i = h_0 + \sum_{j=1}^{i} g_j \ge 1 + \sum_{j=1}^{i} \Bigl( \binom{d}{j} - \binom{d}{j - 1} \Bigr) = \binom{d}{i}. $$
Với $i > d/2$, @thm:fltc-dehn-sommerville áp dụng cho đa diện cực cho $h_i = h_{d - i} \ge \binom{d}{d - i} = \binom{d}{i}$. Theo @thm:binomial-theorem, số các mặt tối đa là $h_0 + \dots + h_d \ge \sum_i \binom{d}{i} = 2^d$. Đa diện chữ thập $\operatorname{conv}\{ \pm e_1, \dots, \pm e_d \}$ đối xứng tâm, là đa diện đơn hình và có $2^d$ mặt tối đa (@exr:pltp-cross-facets), nên cận này là tốt nhất có thể. Chương trình của chúng tôi tìm được $h = \binom{d}{i}$ cho đa diện chữ thập trong số chiều $3$ và $4$.
:::
