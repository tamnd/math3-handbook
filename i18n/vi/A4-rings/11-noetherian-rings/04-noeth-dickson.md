---
title: Iđêan đơn thức và bổ đề Dickson
source: content/A4-rings/11-noetherian-rings/04-noeth-dickson.md
source_hash: "d8c3d0fa"
translator: agent
reviewed_by: ""
---

## Đơn thức như các vectơ

Cho $F$ là một trường. Một *đơn thức* trong $F[x_1, \dots, x_n]$ là một tích $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ với $\alpha = (\alpha_1, \dots, \alpha_n)$ trong $\mathbb{N}^n$. Một *hạng tử* là $c x^\alpha$ với $c \in F$ khác không. Mọi đa thức là tổng của các hạng tử với các đơn thức khác nhau, theo một cách duy nhất. Đơn thức $x^\alpha$ chia hết $x^\beta$ khi và chỉ khi $\alpha_i \leq \beta_i$ với mọi $i$. Ta viết $\alpha \leq \beta$ cho thứ tự này trên $\mathbb{N}^n$. Nó là một thứ tự bộ phận: $(2, 0)$ và $(0, 1)$ không so sánh được.

::: definition def:noeth-monomial-ideal (Iđêan đơn thức)
Một **iđêan đơn thức** của $F[x_1, \dots, x_n]$ là một iđêan sinh bởi một tập các đơn thức. Tập này có thể vô hạn.
:::

::: lean def:noeth-monomial-ideal
:::

Vậy $(x^2, xy^3)$ và $(x^k y^{10-k} : 0 \leq k \leq 10)$ là các iđêan đơn thức của $F[x, y]$, còn $(x + y)$ thì không, như bổ đề dưới đây cho thấy. Câu hỏi một đa thức có nằm trong một iđêan đơn thức hay không là một câu hỏi về các vectơ.

::: lemma lem:noeth-monomial-membership (Thuộc một iđêan đơn thức)
Cho $I$ là iđêan sinh bởi một tập $M$ các đơn thức.

1. Một đơn thức $x^\beta$ nằm trong $I$ khi và chỉ khi có một $x^\alpha \in M$ chia hết nó.
2. Một đa thức $f$ nằm trong $I$ khi và chỉ khi mỗi hạng tử của $f$ nằm trong $I$.
:::

::: proof
Cho $f \in I$. Khi đó $f = h_1 x^{\alpha(1)} + \dots + h_k x^{\alpha(k)}$ với $h_j \in F[x_1, \dots, x_n]$ và $x^{\alpha(j)} \in M$. Viết mỗi $h_j$ thành tổng các hạng tử và nhân ra. Mỗi hạng tử ở vế phải là bội của một $x^{\alpha(j)}$ nào đó. Hệ số của $x^\beta$ trong $f$ là tổng các hệ số của những hạng tử có đơn thức $x^\beta$. Nếu nó khác $0$, thì có một hạng tử có đơn thức $x^\beta$, nên $x^\beta$ là bội của một $x^{\alpha(j)}$ nào đó. Điều này chứng minh một chiều của cả hai phần. Các chiều còn lại đúng vì $I$ là một iđêan.
:::

::: lean lem:noeth-monomial-membership
:::

Theo bổ đề, $x + y \notin (x^2, xy^3)$, và $(x + y)$ không phải là một iđêan đơn thức: nếu nó là iđêan đơn thức, bổ đề sẽ đặt hạng tử $x$ vào trong nó.

## Bổ đề Dickson

Các đơn thức của một iđêan đơn thức của $F[x, y]$ là các điểm của $\mathbb{N}^2$ nằm phía trên và bên phải một phần tử sinh. Hợp của chúng có biên dạng hình bậc thang, và các phần tử sinh cần thiết nằm ở các góc, như trong @fig:noeth-opening. Định lý tiếp theo nói rằng chỉ có hữu hạn góc.

::: theorem thm:noeth-dickson (Bổ đề Dickson)
1. Cho $I$ là iđêan của $F[x_1, \dots, x_n]$ sinh bởi một tập $M$ các đơn thức. Khi đó hữu hạn đơn thức của $M$ sinh ra $I$.
2. Với mọi dãy vô hạn $\alpha(1), \alpha(2), \dots$ trong $\mathbb{N}^n$, có các chỉ số $i < j$ với $\alpha(i) \leq \alpha(j)$.
:::

::: proof
1. Theo @cor:noeth-polynomials, iđêan $I$ hữu hạn sinh, chẳng hạn $I = (f_1, \dots, f_k)$. Mỗi hạng tử của $f_j$ nằm trong $I$ theo @lem:noeth-monomial-membership, nên có một đơn thức của $M$ chia hết nó. Cho $M_0$ là một tập hữu hạn các đơn thức của $M$ chứa một ước như vậy cho mỗi hạng tử của mỗi $f_j$. Khi đó mỗi $f_j$ nằm trong $(M_0)$, và $I \subseteq (M_0) \subseteq I$.
2. Các iđêan $I_k = (x^{\alpha(1)}, \dots, x^{\alpha(k)})$ tạo thành một dây chuyền tăng, dây chuyền này dừng theo @cor:noeth-polynomials. Vậy $I_N = I_{N+1}$ với một $N$ nào đó. Khi đó $x^{\alpha(N+1)} \in I_N$, và theo @lem:noeth-monomial-membership có một $x^{\alpha(i)}$ với $i \leq N$ chia hết nó. Lấy $j = N + 1$.
:::

::: lean thm:noeth-dickson
:::

Chứng minh này dùng định lý cơ sở. Bổ đề Dickson cũng có một chứng minh trực tiếp bằng quy nạp theo $n$, hoàn toàn không dùng đến vành (@exr:noeth-dickson-induction). Với chứng minh trực tiếp đó, lập luận ở cuối mục này cho một chứng minh thứ hai của định lý cơ sở trên một trường.

Phần 2 nói rằng $\mathbb{N}^n$ không có phản xích vô hạn và không có dây chuyền giảm thực sự vô hạn: một thứ tự có tính chất này là một *tựa thứ tự tốt*. Một dãy hữu hạn có thể tránh được một cặp như vậy. Trong $\mathbb{N}^2$, $11$ vectơ $(k, 10 - k)$ tạo thành một phản xích. Nhưng một dãy vô hạn thì không thể, và @fig:noeth-dickson theo dõi một dãy cho đến khi cặp đó xuất hiện.

::: figure fig:noeth-dickson {fig=a4-noeth-dickson width=0.6}
Dãy $(1, 6), (2, 4), (4, 3), (5, 1), (0, 7), (7, 0), (3, 5)$ trong $\mathbb{N}^2$. Mỗi điểm được đánh số theo vị trí của nó trong dãy, và miền tô đậm chứa các vectơ nằm phía trên một trong sáu điểm đầu. Điểm thứ bảy $(3, 5)$ là điểm đầu tiên rơi vào miền đó: nó nằm phía trên điểm thứ hai $(2, 4)$, nên $x^2 y^4$ chia hết $x^3 y^5$.
:::

## Phần tử sinh tối tiểu

Một iđêan đơn thức $I$ có một tập phần tử sinh tốt nhất. Gọi một đơn thức của $I$ là *tối tiểu* nếu không đơn thức nào khác của $I$ chia hết nó. Theo @thm:noeth-dickson, hữu hạn đơn thức của $I$ sinh ra nó. Một đơn thức tối tiểu là bội của một trong số chúng, nên nó là một trong số chúng, và có hữu hạn đơn thức tối tiểu. Chúng sinh ra $I$: một đơn thức của $I$ có một ước trong $I$ với bậc nhỏ nhất, và ước đó là tối tiểu. Mọi tập phần tử sinh đơn thức của $I$ phải chứa mỗi đơn thức tối tiểu $m$: có một phần tử sinh chia hết $m$, và nó chỉ có thể là chính $m$. Vậy các đơn thức tối tiểu tạo thành tập phần tử sinh đơn thức nhỏ nhất duy nhất. Trong $F[x, y]$, chúng là các góc của hình bậc thang.

Để tìm chúng từ một danh sách hữu hạn các phần tử sinh, ta bỏ mỗi phần tử sinh bị một phần tử sinh khác chia hết.

::: algorithm alg:noeth-minimal-generators (Các phần tử sinh đơn thức tối tiểu)
1. với mỗi phần tử sinh $g$ trong danh sách
2. | bỏ $g$ nếu có một phần tử sinh khác $h$ chia hết $g$, trừ khi $h = g$ và $h$ đứng sau trong danh sách
3. trả về các phần tử sinh còn lại, theo thứ tự
:::

Gói `monomial` lưu một đơn thức dưới dạng vectơ số mũ của nó, một slice các `int`. Trong hai phần tử sinh bằng nhau, nó giữ cái đầu tiên, và nó sắp xếp kết quả:

```go file=examples/A4/monomial/monomial.go region=minimal
// MinimalGenerators returns the minimal generators of the ideal generated by
// gens: the generators that no other generator divides, each once. Every
// set of monomial generators of the ideal contains them, so the answer does
// not depend on the list it starts from. The result is sorted.
func MinimalGenerators(gens []Monomial) []Monomial {
    var min []Monomial
    for i, g := range gens {
        keep := true
        for j, h := range gens {
            if j == i || !Divides(h, g) {
                continue
            }
            // h divides g. Drop g, unless h = g and h comes later:
            // of equal generators we keep the first.
            if !slices.Equal(h, g) || j < i {
                keep = false
                break
            }
        }
        if keep {
            min = append(min, slices.Clone(g))
        }
    }
    slices.SortFunc(min, slices.Compare)
    return min
}
```

Với $I = (x^3, x^2 y, y^4, x y^3, x^2 y^2)$, phần tử sinh $x^2 y^2$ là bội của $x^2 y$, và các phần tử sinh tối tiểu là $y^4$, $x y^3$, $x^2 y$ và $x^3$.

## Các đơn thức dưới hình bậc thang

Các đơn thức không nằm trong $I$ nằm dưới hình bậc thang. Chúng là các *đơn thức chuẩn* của $I$.

::: proposition prop:noeth-standard-basis (Các đơn thức chuẩn là một cơ sở)
Cho $I$ là một iđêan đơn thức của $F[x_1, \dots, x_n]$. Các lớp của các đơn thức chuẩn của $I$ tạo thành một cơ sở của $F$-không gian vectơ $F[x_1, \dots, x_n] / I$. Không gian này có số chiều hữu hạn khi và chỉ khi với mỗi $i$, có một lũy thừa của $x_i$ nằm trong $I$.
:::

::: proof
Các lớp của mọi đơn thức sinh ra thương, và lớp của một đơn thức của $I$ bằng $0$. Vậy các lớp của các đơn thức chuẩn sinh ra thương. Giả sử $\sum c_\beta x^\beta \in I$, một tổng hữu hạn trên các đơn thức chuẩn. Theo @lem:noeth-monomial-membership, mỗi hạng tử $c_\beta x^\beta$ với $c_\beta \neq 0$ nằm trong $I$, nhưng $x^\beta \notin I$. Vậy mọi $c_\beta$ bằng $0$, và các lớp độc lập tuyến tính.

Nếu $x_i^{b_i} \in I$ với mỗi $i$, thì một đơn thức chuẩn $x^\beta$ có $\beta_i < b_i$ với mỗi $i$. Có không quá $b_1 b_2 \cdots b_n$ đơn thức như vậy. Nếu không lũy thừa nào của $x_i$ nằm trong $I$, thì $1, x_i, x_i^2, \dots$ là vô hạn đơn thức chuẩn.
:::

Trong @fig:noeth-opening, iđêan $(x^5, x^3 y, x y^2, y^4)$ có $10$ đơn thức chuẩn, nên thương có số chiều $10$. Với ba biến, các đơn thức chuẩn là các khối lập phương, xếp chồng vào một góc, như trong @fig:noeth-staircase-3d.

::: figure fig:noeth-staircase-3d {fig=a4-noeth-staircase-3d width=0.6}
Các đơn thức chuẩn của $I = (x^3, y^2, z^2, xyz)$ trong $F[x, y, z]$, với đơn thức $x^a y^b z^c$ được vẽ thành khối lập phương đơn vị có góc tại $(a, b, c)$. Có $10$ khối lập phương. Khối lập phương của $xyz$ bị thiếu, và khối lập phương của $x^2 y z$ bên cạnh nó cũng vậy.
:::

Thuật toán thứ hai liệt kê các đơn thức chuẩn. Nó tìm một cận $b_i$ cho mỗi biến từ các lũy thừa thuần túy trong số các phần tử sinh, rồi kiểm tra mỗi vectơ của hộp $0 \leq \beta_i < b_i$.

::: algorithm alg:noeth-standard-monomials (Các đơn thức chuẩn)
1. với mỗi biến $x_i$
2. | gọi $b_i$ là số $e$ nhỏ nhất sao cho $x_i^e$ là một phần tử sinh; nếu không có, báo rằng danh sách là vô hạn
3. với mỗi $\beta$ thỏa $0 \leq \beta_i < b_i$ với mọi $i$
4. | giữ $x^\beta$ nếu không phần tử sinh nào chia hết nó
5. trả về các đơn thức đã giữ
:::

Nếu $I$ chứa một lũy thừa của $x_i$, thì có một phần tử sinh là lũy thừa của $x_i$, theo @lem:noeth-monomial-membership. Vậy bước 2 không bỏ sót cận nào. Việc duyệt hộp là một phép đệ quy theo các biến:

```go file=examples/A4/monomial/monomial.go region=standard
// StandardMonomials returns the monomials that are not in the ideal, the
// cells under the staircase. Their classes form a basis of the quotient
// F[x_1, ..., x_n] / I, so their number is its dimension. The list is finite
// exactly when, for each variable x_i, some power of x_i lies in the ideal;
// otherwise the function returns false. The monomials come in the order of
// their exponent vectors.
func StandardMonomials(gens []Monomial, n int) ([]Monomial, bool) {
    bound := make([]int, n) // the least b with x_i^b in the ideal
    for i := range bound {
        bound[i] = -1
        for _, g := range gens {
            if pure(g, i) && (bound[i] < 0 || g[i] < bound[i]) {
                bound[i] = g[i]
            }
        }
        if bound[i] < 0 {
            return nil, false
        }
    }
    var out []Monomial
    m := make(Monomial, n)
    var walk func(i int)
    walk = func(i int) {
        if i == n {
            if !In(gens, m) {
                out = append(out, slices.Clone(m))
            }
            return
        }
        for e := 0; e < bound[i]; e++ {
            m[i] = e
            walk(i + 1)
        }
        m[i] = 0
    }
    walk(0)
    return out, true
}

// pure reports whether g is a power x_i^e with e >= 0.
func pure(g Monomial, i int) bool {
    for j, e := range g {
        if j != i && e != 0 {
            return false
        }
    }
    return true
}
```

Các bài kiểm thử của gói kiểm tra rằng số đơn thức chuẩn trong một hộp khớp với phép đếm bằng bao hàm và loại trừ trên các bội chung nhỏ nhất của các phần tử sinh. Chúng cũng kiểm thử phần 2 của @thm:noeth-dickson trên các dãy ngẫu nhiên. Một dãy trong hộp $\{0, \dots, b - 1\}^n$ có độ dài $b^n + 1$ lặp lại một vectơ, nên nó phải có một cặp, và phép tìm kiếm tìm ra cặp đầu tiên:

```go file=examples/A4/monomial/monomial.go region=dickson
// DicksonPair returns the first j, and an i < j, such that seq[i] divides
// seq[j]. Dickson's lemma says that every infinite sequence of monomials has
// such a pair, so a long enough sequence has one; the function reports false
// when the given finite sequence has none.
func DicksonPair(seq []Monomial) (i, j int, ok bool) {
    for j = range seq {
        for i = 0; i < j; i++ {
            if Divides(seq[i], seq[j]) {
                return i, j, true
            }
        }
    }
    return 0, 0, false
}
```

## Chứng minh thứ hai của định lý cơ sở

Hạng tử cao nhất cũng dùng được với nhiều biến, khi ta đã sắp thứ tự các đơn thức. *Thứ tự từ điển* đặt $x^\alpha > x^\beta$ khi phần tử khác không đầu tiên của $\alpha - \beta$ là dương. Vậy $x > y^{100}$ và $x^2 y > x^2 > x y^5$ trong $F[x, y]$. Thứ tự này là toàn phần, và $x^\alpha > x^\beta$ cho $x^{\alpha + \gamma} > x^{\beta + \gamma}$. Nó cũng là một thứ tự tốt: trong một tập khác rỗng các vectơ, lấy các vectơ có phần tử đầu nhỏ nhất, trong số đó lấy các vectơ có phần tử thứ hai nhỏ nhất, và cứ thế. *Hạng tử cao nhất* của $f \neq 0$ là hạng tử có đơn thức lớn nhất của nó, và ta gọi đơn thức đó là $\mathrm{LM}(f)$.

::: proposition prop:noeth-leading-terms (Đơn thức cao nhất và phần tử sinh)
Cho $I$ là một iđêan khác không của $F[x_1, \dots, x_n]$, và cho $\mathrm{LM}(I)$ là iđêan đơn thức sinh bởi các đơn thức $\mathrm{LM}(f)$ với $f \in I$ khác không. Nếu $g_1, \dots, g_k \in I$ và các đơn thức $\mathrm{LM}(g_j)$ sinh ra $\mathrm{LM}(I)$, thì $I = (g_1, \dots, g_k)$.
:::

::: proof
Giả sử không phải vậy. Trong số các $f \in I$ khác không không nằm trong $(g_1, \dots, g_k)$, chọn một phần tử có $\mathrm{LM}(f)$ nhỏ nhất, điều mà thứ tự tốt cho phép. Theo @lem:noeth-monomial-membership, có một $\mathrm{LM}(g_j)$ chia hết $\mathrm{LM}(f)$, chẳng hạn $\mathrm{LM}(f) = x^\gamma \mathrm{LM}(g_j)$. Cho $c$ là tỉ số các hệ số cao nhất của $f$ và $g_j$, và đặt $f' = f - c x^\gamma g_j$. Các hạng tử cao nhất triệt tiêu nhau, và mọi đơn thức khác của $f$ và của $x^\gamma g_j$ đều nhỏ hơn $\mathrm{LM}(f)$. Vậy $f' \in I$ bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn. Trong cả hai trường hợp, $f' \in (g_1, \dots, g_k)$, và khi đó $f$ cũng nằm trong đó, mâu thuẫn.
:::

Bây giờ hãy chứng minh trực tiếp @thm:noeth-dickson, như trong @exr:noeth-dickson-induction. Khi đó $\mathrm{LM}(I)$ được sinh bởi hữu hạn đơn thức $\mathrm{LM}(g_1), \dots, \mathrm{LM}(g_k)$ với $g_j \in I$, và mệnh đề cho thấy $I = (g_1, \dots, g_k)$. Điều này chứng minh @cor:noeth-polynomials cho một trường $F$ mà không cần @thm:noeth-hilbert-basis. Một tập $g_1, \dots, g_k$ như trong mệnh đề là một *cơ sở Gröbner* của $I$. Kệ tính toán tìm các tập như vậy bằng thuật toán Buchberger và dùng chúng để quyết định tính thuộc $I$.

::: check chk:noeth-dickson
1. $x^3 y^2 - x y^5$ có nằm trong $(x^2 y, y^4)$ không? Còn $x^3 y^2 - x y^3$ thì sao?
2. Tìm các phần tử sinh tối tiểu của $(x^4, x^2 y, x^3 y^2, y^3, x y^3)$ và số đơn thức chuẩn của nó.
3. Sắp xếp các đơn thức $y^3$, $x y$, $x^2$ và $x y^4$ của $F[x, y]$ theo thứ tự từ điển.
:::
