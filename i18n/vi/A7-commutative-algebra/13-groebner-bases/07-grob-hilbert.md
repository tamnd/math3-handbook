---
title: "Hàm Hilbert từ iđêan khởi đầu"
source: content/A7-commutative-algebra/13-groebner-bases/07-grob-hilbert.md
source_hash: "c235d4b0"
translator: agent
reviewed_by: ""
---

Một cơ sở Gröbner thay các câu hỏi về $I$ bằng các câu hỏi về iđêan đơn thức $\operatorname{in}(I)$. Bây giờ ta đếm.

::: definition def:grob-standard-monomial (Đơn thức chuẩn)
Cố định một thứ tự đơn thức, và cho $I$ là một iđêan của $P$. Một **đơn thức chuẩn** của $I$ là một đơn thức của $P$ không nằm trong $\operatorname{in}(I)$.
:::

::: lean def:grob-standard-monomial
:::

Với một cơ sở Gröbner $G$, đây là các đơn thức mà không $\mathrm{LM}(g)$ nào với $g \in G$ chia hết. Theo @prop:grob-unique-remainder, mọi phần dư modulo $I$ là một tổ hợp tuyến tính của các đơn thức chuẩn.

Một iđêan là thuần nhất khi nó sinh bởi các đa thức thuần nhất, hay tương đương, khi nó chứa các phần thuần nhất của các phần tử của nó (@def:hsam-homogeneous). Khi đó $P/I$ được phân bậc, và hàm Hilbert $H_{P/I}(d)$ của nó là số chiều trên $k$ của phần bậc $d$. Trong mục này, $d$ là bậc, vì $n$ đếm số biến. Chương 9 viết $n$ cho bậc.

::: proposition prop:grob-macaulay (Các đơn thức chuẩn tạo thành một cơ sở)
Cố định một thứ tự đơn thức bất kỳ, và cho $I$ là một iđêan của $P$.

1. Các lớp của các đơn thức chuẩn của $I$ tạo thành một cơ sở của $k$-không gian vectơ $P/I$.
2. Nếu $I$ thuần nhất, thì $H_{P/I}(d) = H_{P/\operatorname{in}(I)}(d)$ với mọi $d \ge 0$. Cả hai đều đếm số đơn thức chuẩn bậc $d$.
:::

::: proof
*Phần 1.* Cho $f \in P$ có phần dư $r$ modulo $I$. Khi đó $f$ và $r$ có cùng lớp, và $r$ là một tổ hợp của các đơn thức chuẩn. Vậy các lớp của chúng sinh ra $P/I$. Cho $h \ne 0$ là một tổ hợp của các đơn thức chuẩn với hệ số trong $k$. Nếu $h \in I$, thì $\mathrm{LM}(h) \in \operatorname{in}(I)$, nhưng $\mathrm{LM}(h)$ là đơn thức chuẩn. Vậy $h \notin I$, và các lớp độc lập tuyến tính.

*Phần 2.* Cho $f$ thuần nhất bậc $d$ với phần dư $r$, và cho $r_d$ là phần bậc $d$ của $r$. Phần bậc $d$ của $f - r \in I$ là $f - r_d$, và nó nằm trong $I$ vì $I$ thuần nhất. Các hạng tử của $r_d$ là các hạng tử của $r$. Theo @prop:grob-unique-remainder, $r = r_d$. Vậy các đơn thức chuẩn bậc $d$ sinh ra phần bậc $d$ của $P/I$, và theo phần 1 chúng độc lập. Số các đơn thức này là $H_{P/I}(d)$. Các đơn thức nằm ngoài iđêan đơn thức $\operatorname{in}(I)$ cho một cơ sở của $P/\operatorname{in}(I)$ (A4, @prop:noeth-standard-basis). Vậy số các đơn thức ấy ở bậc $d$ cũng là $H_{P/\operatorname{in}(I)}(d)$.
:::

::: lean prop:grob-macaulay
:::

Thứ tự không cần phải phân bậc: lex được phép dùng trong phần 2. Với cầu thang của @fig:grob-staircase, phần 1 cho $\dim_k P/I = 8$. Trong Chương 9, một phép so sánh các hạng tử ở cùng một bậc đã cho phần 2 (@sec:hsam-hilbert). Ở đó ta phải biết mọi đơn thức cao nhất trong $I$. Bây giờ một cơ sở Gröbner tìm ra chúng.

Nếu $I$ không thuần nhất nhưng thứ tự là phân bậc, thì có một phát biểu yếu hơn. Các đơn thức chuẩn có bậc không quá $d$ cho một cơ sở của ảnh trong $P/I$ của các đa thức có bậc không quá $d$. Thật vậy, khi đó phần dư của $f$ có bậc không quá $\deg f$. Theo lex, điều này có thể sai. Với $I = (x - y^2)$ trong $k[x, y]$, các đơn thức chuẩn có bậc không quá $1$ là $1, y$, nhưng các lớp của $1, x, y$ độc lập.

## Đường bậc ba xoắn

Cho $I = (f_1, f_2, f_3)$ trong $k[x, y, z, w]$ với
$$ f_1 = y^2 - xz , \qquad f_2 = yz - xw , \qquad f_3 = z^2 - yw , $$
như trong Chương 9, và lấy grevlex với $x > y > z > w$. Biến cuối cùng có lũy thừa khác nhau trong $xz$ và $y^2$ là $z$, và $y^2$ có lũy thừa nhỏ hơn. Vậy $\mathrm{LM}(f_1) = y^2$, và tương tự $\mathrm{LM}(f_2) = yz$ và $\mathrm{LM}(f_3) = z^2$. Các S-đa thức là
$$ S(f_1, f_2) = -xz^2 + xyw = -x f_3 , \qquad S(f_2, f_3) = y^2w - xzw = w f_1 , $$
$$ S(f_1, f_3) = y^3w - xz^3 = yw f_1 - xz f_3 . $$
Cả ba đều là các biểu diễn chuẩn. Trong biểu diễn cuối cùng, $y^3w$ và $xz^3$ đều không vượt quá $\mathrm{LM}(S(f_1, f_3)) = xz^3$. Vậy ba phần tử sinh tạo thành một cơ sở Gröbner, và $\operatorname{in}(I) = (y^2, yz, z^2)$.

Các đơn thức chuẩn là $x^a w^b$, $x^a y w^b$ và $x^a z w^b$. Ở bậc $d$ có $d + 1$ đơn thức thuộc loại thứ nhất và $d$ đơn thức thuộc mỗi loại còn lại. Vậy
$$ H_{P/I}(d) = (d + 1) + d + d = 3d + 1 \qquad \text{với mọi } d \ge 0 , $$ {#eq:grob-cubic-count}
và @fig:grob-twisted-cubic cho thấy phép đếm này.

::: figure fig:grob-twisted-cubic {fig=a7-grob-twisted-cubic width=0.85}
Bên trái, các lũy thừa của $y$ và $z$. Miền tô đậm thuộc về $(y^2, yz, z^2)$, và chỉ có $1$, $y$ và $z$ nằm ngoài. Bên phải, các đơn thức chuẩn bậc $3$. Mỗi hàng chứa một trong $1, y, z$ nhân với các đơn thức theo $x$ và $w$, nên có $4 + 3 + 3 = 10$ đơn thức.
:::

Theo lex, cùng các phần tử sinh ấy có các đơn thức cao nhất $xz$, $xw$, $yw$, và chúng lại tạo thành một cơ sở Gröbner. Thật vậy, $S(f_2, f_3) = xz^2 - y^2z = -z f_1$ và $S(f_1, f_3) = xz^3 - y^3w = -z^2 f_1 + y^2 f_3$ là các biểu diễn chuẩn, và @chk:grob-hilbert xử lý cặp $f_1, f_2$. Bây giờ một đơn thức chuẩn chỉ chứa $x, y$, hoặc chỉ chứa $y, z$, hoặc chỉ chứa $z, w$. Với $d \ge 1$, mỗi cặp biến cho $d + 1$ đơn thức, và $y^d$ cùng $z^d$ được đếm hai lần. Vậy số đơn thức lại là $3(d + 1) - 2 = 3d + 1$. Iđêan khởi đầu phụ thuộc vào thứ tự, nhưng hàm Hilbert của nó thì không.

::: algorithm alg:grob-hilbert (Hàm Hilbert bằng một cơ sở Gröbner)
Đầu vào: số biến $n \ge 1$, các đa thức thuần nhất `fs` với hệ số hữu tỉ sinh ra $I$, có các hạng tử theo thứ tự bất kỳ, và một bậc $d \ge 0$. Đầu ra: $H_{P/I}(d)$, theo phần 2 của @prop:grob-macaulay và phép đếm của @alg:hsam-monomial.

```go file=examples/A7/groebner/groebner.go region=hilbert
// Hilbert returns the dimension in degree d >= 0 of the quotient of the
// polynomial ring in n >= 1 variables by the ideal of the forms fs.
func (o Order) Hilbert(n int, fs []Poly, d int) int {
    var lead []hilbert.Monomial
    for _, g := range o.Reduced(fs) {
        lead = append(lead, g[0].E)
    }
    return hilbert.Function(n, lead, d)
}
```
:::

::: check chk:grob-hilbert
1. Tìm $\dim_k k[x, y]/(xy - 1, y^2 - 1)$ từ cơ sở Gröbner $\{x - y, y^2 - 1\}$ theo lex.
2. Cho $f \ne 0$ thuần nhất bậc $e$ trong $k[x, y]$. Dùng $\operatorname{in}((f))$ để tìm $H_{P/(f)}(d)$ với mọi $d$.
3. Kiểm tra theo lex rằng $S(f, g)$ có một biểu diễn chuẩn với $f = xz - y^2$ và $g = xw - yz$.
:::
