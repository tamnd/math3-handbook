---
title: "Thuật toán Buchberger"
source: content/A7-commutative-algebra/13-groebner-bases/05-grob-buchberger.md
source_hash: "c46032c9"
translator: agent
reviewed_by: ""
---

Làm thế nào ta có thể kiểm tra một cơ sở Gröbner, khi $\operatorname{in}(I)$ liên quan đến vô hạn phần tử của $I$? Một tổ hợp của các phần tử sinh chỉ có đơn thức cao nhất bất ngờ khi các hạng tử cao nhất triệt tiêu nhau. Buchberger đã chứng minh rằng chỉ cần kiểm tra một sự triệt tiêu cho mỗi cặp phần tử sinh.

## S-đa thức

::: definition def:grob-s-polynomial (S-đa thức)
Cố định một thứ tự đơn thức. Cho $f, g \in P$ khác không, và cho $L$ là bội chung nhỏ nhất của $\mathrm{LM}(f)$ và $\mathrm{LM}(g)$. **S-đa thức** của $f$ và $g$ là
$$ S(f, g) = \frac{L}{\mathrm{LT}(f)}\, f - \frac{L}{\mathrm{LT}(g)}\, g . $$ {#eq:grob-s-polynomial}
:::

::: lean def:grob-s-polynomial
:::

Cả hai tích đều có hạng tử cao nhất $L$, với hệ số $1$. Vậy $S(f, g)$ bằng $0$, hoặc đơn thức cao nhất của nó nhỏ hơn $L$. Nó nằm trong $(f, g)$, và $S(g, f) = -S(f, g)$. Với $f = x^3 - y^2$ và $g = xy^2 - x$ theo grlex, ta có $L = x^3y^2$ và
$$ S(f, g) = y^2(x^3 - y^2) - x^2(xy^2 - x) = x^3 - y^4 , $$
như trong @fig:grob-s-polynomial.

::: figure fig:grob-s-polynomial {fig=a7-grob-s-polynomial width=0.7}
S-đa thức của $f = x^3 - y^2$ và $g = xy^2 - x$, với $x^ay^b$ tại $(a, b)$. Phép nhân với $y^2$ dời hai hạng tử của $f$ lên trên, và phép nhân với $x^2$ dời hai hạng tử của $g$ sang phải. Các hạng tử cao nhất gặp nhau tại $L = x^3y^2$ và triệt tiêu. Các điểm có vòng tròn, $y^4$ và $x^3$, còn lại. Điểm $x^3$ cũng là một hạng tử của $f$.
:::

::: lemma lem:grob-cancellation (Triệt tiêu)
Cố định một thứ tự đơn thức, và cho $x^\delta$ là một đơn thức.

1. Cho $p_1, \dots, p_e \in P$ khác không sao cho $\mathrm{LM}(p_j) = x^\delta$ với mọi $j$, và cho $c_1, \dots, c_e \in k$. Giả sử $\sum_j c_j p_j$ bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn $x^\delta$. Khi đó $\sum_j c_j p_j$ là một tổ hợp tuyến tính trên $k$ của $S(p_1, p_e), \dots, S(p_{e - 1}, p_e)$. Mỗi S-đa thức này bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn $x^\delta$.
2. Cho $f, g \in P$ khác không, và cho $u, v$ là các đơn thức với $u\,\mathrm{LM}(f) = v\,\mathrm{LM}(g) = x^\delta$. Khi đó bội chung nhỏ nhất $L$ của $\mathrm{LM}(f)$ và $\mathrm{LM}(g)$ chia hết $x^\delta$, và $S(uf, vg) = (x^\delta/L)\, S(f, g)$.
:::

::: proof
*Phần 1.* Bội chung nhỏ nhất của $x^\delta$ và $x^\delta$ là $x^\delta$. Vậy $S(p_j, p_e) = p_j/\mathrm{LC}(p_j) - p_e/\mathrm{LC}(p_e)$, và $x^\delta$ triệt tiêu. Đặt $d_j = c_j\,\mathrm{LC}(p_j)$. Hệ số của $x^\delta$ trong $\sum_j c_j p_j$ là $d_1 + \dots + d_e$, và theo giả thiết nó bằng $0$. Do đó
$$ \sum_{j < e} d_j\, S(p_j, p_e) = \sum_{j < e} c_j p_j - \Bigl(\sum_{j < e} d_j\Bigr) \frac{p_e}{\mathrm{LC}(p_e)} = \sum_{j < e} c_j p_j + \frac{d_e}{\mathrm{LC}(p_e)}\, p_e = \sum_{j \le e} c_j p_j . $$

*Phần 2.* Đơn thức $x^\delta$ là một bội chung của $\mathrm{LM}(f)$ và $\mathrm{LM}(g)$, nên $L$ chia hết nó. Vì $\mathrm{LT}(uf) = u\,\mathrm{LT}(f)$ và $\mathrm{LT}(vg) = v\,\mathrm{LT}(g)$,
$$ S(uf, vg) = \frac{x^\delta}{\mathrm{LT}(f)}\, f - \frac{x^\delta}{\mathrm{LT}(g)}\, g = \frac{x^\delta}{L}\, S(f, g) . $$
:::

::: lean lem:grob-cancellation
:::

## Tiêu chuẩn

::: theorem thm:grob-criterion (Tiêu chuẩn Buchberger)
Cố định một thứ tự đơn thức. Cho $g_1, \dots, g_s \in P$ khác không, và cho $I = (g_1, \dots, g_s)$. Các điều sau tương đương.

1. Tập $\{g_1, \dots, g_s\}$ là một cơ sở Gröbner của $I$.
2. Với mọi $i < j$, phần dư của $S(g_i, g_j)$ khi chia cho danh sách $g_1, \dots, g_s$ bằng $0$.
3. Với mọi $i < j$, đa thức $S(g_i, g_j)$ có một biểu diễn chuẩn theo $g_1, \dots, g_s$.
:::

::: proof
*(1) kéo theo (2).* Vì $S(g_i, g_j) \in I$, đây là @cor:grob-membership.

*(2) kéo theo (3).* Một phép chia có phần dư $0$ cho một biểu diễn chuẩn, theo tính chất 2 của @thm:grob-division.

*(3) kéo theo (1).* Cho $f \in I$ khác không. Ta chứng minh rằng có một $\mathrm{LM}(g_i)$ chia hết $\mathrm{LM}(f)$. Viết
$$ f = h_1 g_1 + \dots + h_s g_s , $$ {#eq:grob-representation}
và cho $x^\delta$ là đơn thức lớn nhất trong các đơn thức $\mathrm{LM}(h_i g_i)$ với $h_i \ne 0$. Có nhiều đẳng thức như vậy. Theo @prop:grob-well-ordered, ta có thể chọn một đẳng thức mà $x^\delta$ là nhỏ nhất. Khi đó $\mathrm{LM}(f) \le x^\delta$. Nếu chúng bằng nhau, thì $\mathrm{LM}(f) = \mathrm{LM}(h_i)\,\mathrm{LM}(g_i)$ với một $i$ nào đó, và ta đã chứng minh xong.

Giả sử $\mathrm{LM}(f) < x^\delta$. Ta tìm một đẳng thức mà đơn thức lớn nhất của nó nhỏ hơn, và đó là một mâu thuẫn. Cho $J$ là tập các $i$ với $\mathrm{LM}(h_i g_i) = x^\delta$. Với $i \in J$, viết $\mathrm{LT}(h_i) = c_i u_i$ với $c_i \in k$ và một đơn thức $u_i$, và đặt $p_i = u_i g_i$. Khi đó $\mathrm{LM}(p_i) = x^\delta$, và
$$ f = \sum_{i \in J} c_i p_i + \sum_{i \in J} \bigl(h_i - \mathrm{LT}(h_i)\bigr) g_i + \sum_{i \notin J} h_i g_i . $$ {#eq:grob-split}
Mọi tích trong hai tổng cuối bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn $x^\delta$. Điều tương tự đúng với $f$, và do đó đúng với $\sum_{i \in J} c_i p_i$. Cho $e$ là chỉ số lớn nhất trong $J$. Theo phần 1 của @lem:grob-cancellation, có các $b_j \in k$ với
$$ \sum_{i \in J} c_i p_i = \sum_{j \in J,\ j \ne e} b_j\, S(p_j, p_e) . $$
Theo phần 2, $S(p_j, p_e) = v_j\, S(g_j, g_e)$ với một đơn thức $v_j$. Theo (3), $S(g_j, g_e) = \sum_l a_{jl}\, g_l$ là một biểu diễn chuẩn. Vậy với $a_{jl} \ne 0$
$$ \mathrm{LM}(v_j a_{jl} g_l) \le v_j\,\mathrm{LM}\bigl(S(g_j, g_e)\bigr) = \mathrm{LM}\bigl(S(p_j, p_e)\bigr) < x^\delta . $$
Thay tổng thứ nhất trong @eq:grob-split bằng $\sum_j \sum_l b_j v_j a_{jl}\, g_l$, và gom các bội của mỗi $g_l$ lại. Kết quả là một đẳng thức có dạng @eq:grob-representation, trong đó mọi tích bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn $x^\delta$. Điều này mâu thuẫn với cách chọn $x^\delta$.
:::

::: lean thm:grob-criterion
:::

Ta gọi định lý này là **tiêu chuẩn Buchberger**. Nó biến một phép kiểm tra vô hạn thành một phép kiểm tra hữu hạn. Điều kiện 3 dễ dùng hơn trong các chứng minh, vì một biểu diễn chuẩn vẫn là biểu diễn chuẩn khi danh sách dài thêm.

Trong ứng dụng đầu tiên, ta chứng minh khẳng định về cầu thang. Cho $g_1 = x^3 - y^2$, $g_2 = xy^2 - x$ và $g_3 = y^4 - y^2$, theo grlex. Khi đó
$$ S(g_1, g_2) = x^3 - y^4 = g_1 - g_3 , \qquad S(g_1, g_3) = x^3y^2 - y^6 = y^2 g_1 - y^2 g_3 , \qquad S(g_2, g_3) = 0 . $$
Trong hai đẳng thức đầu, không tích nào có đơn thức cao nhất lớn hơn đơn thức cao nhất của vế trái. Vậy chúng là các biểu diễn chuẩn, và $\{g_1, g_2, g_3\}$ là một cơ sở Gröbner.

## Thuật toán

Nếu một phần dư nào đó khác $0$, ta thêm nó vào danh sách. Đây là thuật toán của @fig:grob-flow.

::: figure fig:grob-flow {fig=a7-grob-flow width=0.75}
Thuật toán Buchberger. Một phần dư $r \ne 0$ được thêm vào danh sách $G$ và mang theo các cặp mới. Thuật toán kết thúc khi không còn cặp nào.
:::

::: theorem thm:grob-algorithm (Thuật toán Buchberger)
Cố định một thứ tự đơn thức, và cho $f_1, \dots, f_s \in P$. Cho $G$ là danh sách các $f_i$ khác $0$. Duyệt qua mọi cặp phần tử của $G$, theo thứ tự bất kỳ. Với mỗi cặp, tính phần dư $r$ của S-đa thức của nó khi chia cho $G$. Nếu $r \ne 0$, thêm $r$ vào cuối $G$, và khi đó các cặp của $r$ với các phần tử trước nó cũng phải được xử lý. Thủ tục này dừng, và khi kết thúc, $G$ là một cơ sở Gröbner của $(f_1, \dots, f_s)$.
:::

::: proof
*Thủ tục dừng.* Giả sử $r \ne 0$ được thêm vào $G$. Không $\mathrm{LM}(g)$ nào với $g \in G$ chia hết $\mathrm{LM}(r)$, nên $\mathrm{LM}(r)$ không nằm trong iđêan sinh bởi các $\mathrm{LM}(g)$ này. Vậy iđêan đơn thức này lớn lên thực sự với mỗi phần tử mới. Vành $P$ là vành Noether (A4, @cor:noeth-polynomials), nên các iđêan trong $P$ thỏa mãn điều kiện dây chuyền tăng. Do đó chỉ có hữu hạn phần tử được thêm vào, và chỉ có hữu hạn cặp.

*Thủ tục đúng.* Mọi S-đa thức và mọi phần dư nằm trong $I = (f_1, \dots, f_s)$, nên $G$ luôn sinh ra $I$. Cho $g, g'$ là một cặp trong danh sách cuối cùng. Khi cặp này được xử lý, phép chia cho $S(g, g') = \sum_i q_i g_i + r$ với các phần tử $g_i$ của danh sách tại thời điểm đó. Nếu $r = 0$, đây là một biểu diễn chuẩn. Nếu $r \ne 0$, thì $r$ nằm trong danh sách cuối cùng và $\mathrm{LM}(r) \le \mathrm{LM}(S(g, g'))$, nên đây cũng là một biểu diễn chuẩn. Theo @thm:grob-criterion, $G$ là một cơ sở Gröbner của $I$.
:::

::: lean thm:grob-algorithm
:::

**Thuật toán Buchberger** ở dạng này xử lý mọi cặp. Một số cặp có thể bỏ qua, chẳng hạn khi $\mathrm{LM}(g)$ và $\mathrm{LM}(g')$ không có biến chung (@exr:grob-buchberger-thesis).

## Cơ sở rút gọn

Một cơ sở Gröbner không phải là duy nhất, vì ta có thể thêm vào bất kỳ phần tử khác không nào khác của $I$. Trong số đó, có một cơ sở được xác định bởi $I$ và thứ tự.

::: definition def:grob-reduced (Cơ sở Gröbner rút gọn)
Một cơ sở Gröbner $G$ là một **cơ sở Gröbner rút gọn** khi $\mathrm{LC}(g) = 1$ với mọi $g \in G$, và không hạng tử nào của $g$ chia hết cho $\mathrm{LM}(g')$ với bất kỳ $g' \in G$ nào mà $g' \ne g$.
:::

::: lean def:grob-reduced
:::

::: theorem thm:grob-reduced (Sự tồn tại và tính duy nhất của cơ sở rút gọn)
Cố định một thứ tự đơn thức. Mọi iđêan $I$ của $P$ có đúng một cơ sở Gröbner rút gọn.
:::

::: proof
Cho $M$ là tập các đơn thức trong $\operatorname{in}(I)$ mà không đơn thức nào khác của $\operatorname{in}(I)$ chia hết. Mọi đơn thức của $\operatorname{in}(I)$ có một ước trong $M$, đó là một ước trong $\operatorname{in}(I)$ có bậc nhỏ nhất. Vậy $M$ sinh ra $\operatorname{in}(I)$. Ngược lại, một tập các đơn thức sinh ra $\operatorname{in}(I)$ thì chứa $M$, theo A4, @lem:noeth-monomial-membership. Vậy $M$ hữu hạn, theo bổ đề Dickson. Viết $M = \{m_1, \dots, m_s\}$.

*Sự tồn tại.* Cho $r_i$ là phần dư của $m_i$ modulo $I$, và cho $g_i = m_i - r_i \in I$. Không hạng tử nào của $r_i$ nằm trong $\operatorname{in}(I)$, nhưng $m_i$ thì có. Vậy $m_i$ xuất hiện trong $g_i$ với hệ số $1$, và $g_i \ne 0$. Đơn thức cao nhất của $g_i$ nằm trong $\operatorname{in}(I)$, và $m_i$ là đơn thức duy nhất của $g_i$ nằm trong đó. Vậy $\mathrm{LT}(g_i) = m_i$, và $\{g_1, \dots, g_s\}$ là một cơ sở Gröbner. Nó rút gọn, vì không $m_j$ nào chia hết một hạng tử của $r_i$, và không $m_j$ nào với $j \ne i$ chia hết $m_i$.

*Tính duy nhất.* Cho $G$ là một cơ sở Gröbner rút gọn của $I$. Các đơn thức cao nhất của nó sinh ra $\operatorname{in}(I)$, nên chúng bao gồm $m_1, \dots, m_s$. Mọi đơn thức cao nhất của $G$ là bội của một $m_i$ nào đó. Theo định nghĩa, không $\mathrm{LM}(g)$ nào chia hết cho $\mathrm{LM}(g')$ với một $g' \in G$ khác. Vậy $G$ có đúng $s$ phần tử, với các hạng tử cao nhất $m_1, \dots, m_s$. Cho $g \in G$ có hạng tử cao nhất $m_i$, và viết $g = m_i - r$. Các hạng tử của $r$ nhỏ hơn $m_i$, nên $m_i$ không chia hết hạng tử nào trong số đó. Các $m_j$ khác cũng không chia hết hạng tử nào trong số đó, vì $G$ rút gọn. Vậy không hạng tử nào của $r$ nằm trong $\operatorname{in}(I)$, và $m_i - r = g \in I$. Theo @prop:grob-unique-remainder, $r = r_i$ và $g = g_i$.
:::

::: lean thm:grob-reduced
:::

Vậy hai iđêan bằng nhau đúng khi các cơ sở Gröbner rút gọn của chúng theo cùng một thứ tự bằng nhau. Nói riêng, $I = P$ đúng khi cơ sở rút gọn là $\{1\}$.

::: algorithm alg:grob-buchberger (Cơ sở Gröbner rút gọn)
Đầu vào: một danh sách `fs` các đa thức với hệ số hữu tỉ, các hạng tử của mỗi đa thức theo thứ tự bất kỳ. Đầu ra của `Buchberger`: cơ sở Gröbner của @thm:grob-algorithm. Đầu ra của `Reduced`: cơ sở rút gọn, theo chứng minh sự tồn tại của @thm:grob-reduced, với phần tử có đơn thức cao nhất lớn nhất đứng trước. Hàm `minimal` kiểm tra xem $\mathrm{LM}(g_i)$ có phải là một trong các $m_j$ hay không, và chọn một phần tử cho mỗi $m_j$.

```go file=examples/A7/groebner/groebner.go region=buchberger
// sorted returns a copy of f with its terms sorted by o.
func (o Order) sorted(f Poly) Poly {
    g := slices.Clone(f)
    slices.SortFunc(g, func(s, t Term) int { return o(t.E, s.E) })
    return g
}

// Buchberger returns a Gröbner basis of the ideal generated by fs. It sorts
// a copy of each generator, so the terms of fs may come in any order.
func (o Order) Buchberger(fs []Poly) []Poly {
    var g []Poly
    for _, f := range fs {
        if len(f) > 0 {
            g = append(g, o.sorted(f))
        }
    }
    for j := 1; j < len(g); j++ {
        for i := 0; i < j; i++ {
            if _, r := o.Divide(o.SPoly(g[i], g[j]), g); len(r) > 0 {
                g = append(g, r)
            }
        }
    }
    return g
}

// Reduced returns the reduced Gröbner basis of the ideal generated by fs.
func (o Order) Reduced(fs []Poly) []Poly {
    g := o.Buchberger(fs)
    var out []Poly
    for i := range g {
        if !minimal(g, i) {
            continue
        }
        m := Poly{{big.NewRat(1, 1), g[i][0].E}}
        _, r := o.Divide(m, g)
        out = append(out, o.sub(m, Term{m[0].C, make([]int, len(m[0].E))}, r))
    }
    slices.SortFunc(out, func(f, h Poly) int { return o(h[0].E, f[0].E) })
    return out
}
```
:::

## Một lần chạy bằng tay

Cho $I = (y - x^2, z - x^3)$ trong $k[x, y, z]$ với lex, $x > y > z$. Ta viết các phần tử sinh với hệ số cao nhất $1$, thành $g_1 = x^2 - y$ và $g_2 = x^3 - z$. S-đa thức đầu tiên là
$$ S(g_1, g_2) = x(x^2 - y) - (x^3 - z) = -xy + z . $$
Không đơn thức cao nhất nào chia hết $xy$ hay $z$, nên phần dư là mới, và sai khác dấu thì nó là $g_3 = xy - z$. Danh sách các cặp tăng từ một lên ba. @fig:grob-buchberger cho thấy toàn bộ lần chạy. Các phần tử mới là $g_4 = xz - y^2$ và $g_5 = y^3 - z^2$, và mọi cặp có $g_5$ đều cho phần dư $0$.

::: figure fig:grob-buchberger {fig=a7-grob-buchberger width=0.9}
Thuật toán Buchberger cho $g_1 = x^2 - y$ và $g_2 = x^3 - z$ theo lex. Mười cặp, cùng với các S-đa thức và các phần dư. Các hàng có màu nhấn thêm một phần tử, đó là phần dư với dấu được chọn sao cho hệ số cao nhất là $1$.
:::

Các đơn thức cao nhất là $x^2, x^3, xy, xz, y^3$. Vì $x^2$ chia hết $x^3$, ta bỏ $g_2$. Các phần tử khác thỏa mãn @def:grob-reduced, nên cơ sở Gröbner rút gọn là
$$ x^2 - y, \qquad xy - z, \qquad xz - y^2, \qquad y^3 - z^2 . $$ {#eq:grob-cubic-lex}

::: check chk:grob-buchberger
1. Tính $S(f, g)$ với $f = 2x^2y - z$ và $g = 3xy^2 + 1$ theo lex.
2. Kiểm tra các hàng $(2, 4)$ và $(3, 4)$ của @fig:grob-buchberger bằng tay.
3. Tìm cơ sở Gröbner rút gọn của $(2x + 4y,\ x + y)$ theo lex. Thuật toán làm gì với các đa thức bậc $1$?
:::
