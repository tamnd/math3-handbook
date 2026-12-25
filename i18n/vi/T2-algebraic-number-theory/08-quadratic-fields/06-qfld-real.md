---
title: "Trường bậc hai thực"
source: content/T2-algebraic-number-theory/08-quadratic-fields/06-qfld-real.md
source_hash: "0b10741a"
translator: agent
reviewed_by: ""
---

Với $d > 0$ có vô hạn phần tử khả nghịch, và các dạng nhận giá trị thuộc cả hai dấu. Cả hai sự kiện làm việc đếm các lớp khó hơn. Chúng cũng giúp đỡ nhau: các dạng rút gọn đi thành chu trình, và một vòng quanh một chu trình là một phần tử khả nghịch.

## Các phần tử khả nghịch

::: proposition prop:qfld-units (Các phần tử khả nghịch của một trường bậc hai thực) {lean="none: thư viện này chỉ có các nghiệm của phương trình Pell, không có các đơn vị của vành các số nguyên"}
Cho $d > 0$ là một biệt thức cơ bản. Có một phần tử khả nghịch nhỏ nhất $\varepsilon > 1$ trong $\mathcal{O}_K$, và mọi phần tử khả nghịch là $\pm\varepsilon^k$ với đúng một $k \in \mathbb{Z}$. Ta có $\varepsilon = (x + y\sqrt d)/2$, trong đó $y$ là số nguyên dương nhỏ nhất mà $dy^2 - 4$ hoặc $dy^2 + 4$ là một bình phương $x^2$. Nếu cả hai đều là bình phương, điều chỉ xảy ra với $d = 5$, thì $x^2 = dy^2 - 4$.
:::

::: proof
Theo @thm:pell-existence có các số nguyên dương với $x^2 - dy^2 = 1$, nên có một phần tử khả nghịch $x + y\sqrt d > 1$. Cho $\eta = (x + y\sqrt d)/2$ là một phần tử khả nghịch bất kỳ $> 1$. Khi đó $\eta' = \pm\eta^{-1}$, nên $\lvert \eta' \rvert < 1$. Do đó $x = \eta + \eta' > 0$ và $y\sqrt d = \eta - \eta' > 0$. Vậy $x, y \geq 1$, và dưới mỗi cận chỉ có hữu hạn phần tử khả nghịch như vậy. Cho $\varepsilon$ là phần tử nhỏ nhất.

Cho $\eta > 0$ là một phần tử khả nghịch, và cho $\varepsilon^k \leq \eta < \varepsilon^{k + 1}$. Khi đó $\eta\varepsilon^{-k}$ là một phần tử khả nghịch trong khoảng $[1, \varepsilon)$, nên nó bằng $1$. Với $\eta < 0$ ta lấy $-\eta$.

Theo @eq:qfld-integers, các phần tử khả nghịch $> 1$ là các số $(x + y\sqrt d)/2$ với $x, y \geq 1$ và $x^2 - dy^2 = \pm 4$. Điều kiện chẵn lẻ được thỏa mãn, vì $x^2 \equiv dy^2 \pmod 4$. Cho $\varepsilon^k = (x_k + y_k\sqrt d)/2$. Khi đó $y_{k+1} = (x_1y_k + y_1x_k)/2$. Với $x_1 \geq 2$ điều này cho $y_{k+1} > y_k$, nên $\varepsilon$ có $y$ nhỏ nhất. Nếu $x_1 = 1$ thì $dy_1^2 = 5$, nên $d = 5$ và $\varepsilon = (1 + \sqrt 5)/2$. Nếu $dy^2 + 4$ và $dy^2 - 4$ đều là bình phương thì chúng hơn kém nhau $8$, nên chúng là $9$ và $1$, và lại được $d = 5$.
:::

Kết quả này nhiều hơn @thm:pell-all-solutions, vốn chỉ xét chuẩn $1$ và chỉ xét $\mathbb{Z}[\sqrt d]$. Ta gọi $\varepsilon$ là *phần tử khả nghịch cơ bản* của $K$. Với $d = 5, 8, 12, 13$ nó là
$$ \frac{1 + \sqrt 5}{2}, \qquad 1 + \sqrt 2, \qquad 2 + \sqrt 3, \qquad \frac{3 + \sqrt{13}}{2}, $$
với các chuẩn $-1, -1, 1, -1$. Với $d = 40$ nó là $3 + \sqrt{10}$ có chuẩn $-1$. Với $d = 61$ nó là $\varepsilon = (39 + 5\sqrt{61})/2$ có chuẩn $-1$. Ở đây $\varepsilon^3 = 29718 + 3805\sqrt{61}$ là lũy thừa đầu tiên nằm trong $\mathbb{Z}[\sqrt{61}]$.

Cho $\eta$ là phần tử khả nghịch nhỏ nhất $> 1$ có chuẩn $1$. Nó là $\varepsilon$ hoặc $\varepsilon^2$, và các phần tử khả nghịch dương có chuẩn $1$ là các lũy thừa của $\eta$.

## Các dạng rút gọn và các cơ sở rút gọn

Với $d > 0$, một dạng $[a, b, c]$ có biệt thức $d$ là *rút gọn* nếu
$$ ac < 0 \quad\text{và}\quad b > \lvert a + c \rvert . $$ {#eq:qfld-reduced-real}
Có hữu hạn dạng như vậy, vì $b^2 + 4\lvert ac \rvert = d$. Ta chuyển điều kiện này sang các nghiệm $\theta = (b + \sqrt d)/(2a)$ và $\theta' = (b - \sqrt d)/(2a)$ của @eq:qfld-root.

::: lemma lem:qfld-reduced-real (Các dạng rút gọn qua các nghiệm của chúng) {lean="none: Mathlib không mô tả các dạng rút gọn không xác định qua các nghiệm của chúng, và chứng minh là một chuỗi bất đẳng thức dài"}
Một dạng $[a, b, c]$ có biệt thức $d > 0$ là rút gọn khi và chỉ khi $\theta\theta' < 0$ và $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$, và cũng khi và chỉ khi $0 < \sqrt d - b < 2\lvert a \rvert < \sqrt d + b$.
:::

::: proof
Ta có $\theta\theta' = c/a$, nên $ac < 0$ có nghĩa là $\theta\theta' < 0$, và cũng có nghĩa là $\lvert b \rvert < \sqrt d$. Giả sử điều này đúng. Khi đó $\lvert \theta \rvert = (\sqrt d + b)/(2\lvert a \rvert)$ và $\lvert \theta' \rvert = (\sqrt d - b)/(2\lvert a \rvert)$, nên các bất đẳng thức $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$ trở thành $0 < \sqrt d - b < 2\lvert a \rvert < \sqrt d + b$. Ngược lại, các bất đẳng thức cuối này cho $b < \sqrt d$ và $b > 0$. Vậy $b^2 < d$ và $ac < 0$, và cùng các giá trị đó của $\lvert \theta \rvert$ và $\lvert \theta' \rvert$ cho sự tương đương thứ hai. Với sự tương đương thứ nhất, ta tính
$$ (\lvert \theta \rvert - 1)(1 - \lvert \theta' \rvert) = \lvert \theta \rvert + \lvert \theta' \rvert - 1 - \lvert \theta\theta' \rvert = \frac{\sqrt d - \lvert a \rvert - \lvert c \rvert}{\lvert a \rvert} . $$
Vậy $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$ có nghĩa là $\lvert \theta \rvert > \lvert \theta' \rvert$ và $\sqrt d > \lvert a \rvert + \lvert c \rvert$. Điều kiện thứ nhất là $b > 0$. Điều kiện thứ hai là $b^2 - 4ac > (a - c)^2$, tức là $b^2 > (a + c)^2$. Kết hợp lại, chúng nói rằng $b > \lvert a + c \rvert$.
:::

Cố định một iđêan phân khác không $\mathfrak{a}$. Ta gọi một cơ sở $(u, v)$ của $\mathfrak{a}$ là một *cơ sở rút gọn* nếu
$$ 0 < u < v, \qquad \lvert u' \rvert > \lvert v' \rvert, \qquad u'v' < 0 . $$ {#eq:qfld-reduced-basis}
Cho $\sigma = \pm 1$ là dấu của $u'$. Khi đó $(u, \sigma v)$ là định hướng, vì $\sigma(u'v - uv') > 0$. Dạng của nó có $\theta = \sigma v/u$, nên theo bổ đề nó là rút gọn. Nó có $a = \operatorname{N}(u)/\operatorname{N}\mathfrak{a}$ và $c = \operatorname{N}(v)/\operatorname{N}\mathfrak{a}$. Ngược lại, cho $(\alpha, \beta)$ là một cơ sở định hướng có dạng rút gọn, và cho $\alpha > 0$ sau khi đổi cả hai dấu nếu cần. Khi đó $\theta = \beta/\alpha$ có dấu của $a$, tức là dấu của $\alpha'$, nên $(\alpha, \lvert \beta \rvert)$ là một cơ sở rút gọn. Vậy các dạng rút gọn trong lớp của $\mathfrak{a}$ là các dạng của các cơ sở rút gọn của $\mathfrak{a}$.

::: theorem thm:qfld-cycles (Các chu trình dạng rút gọn) {lean="none: Mathlib không có lý thuyết về các chu trình của các dạng rút gọn không xác định"}
Cho $d > 0$ là một biệt thức cơ bản. Mọi lớp các dạng có biệt thức $d$ chứa một dạng rút gọn. Với một dạng rút gọn $[a, b, c]$, có đúng một dạng rút gọn $[c, b', c']$ có biệt thức $d$ với $b' \equiv -b \pmod{2c}$, gọi là *dạng kề phải* của nó. Bước đi tới dạng kề phải hoán vị các dạng rút gọn của mỗi lớp thành một chu trình, và số các dạng trong chu trình là chẵn. Vậy số $h^+(d)$ là hữu hạn, và nó là số các chu trình.
:::

::: proof
*Sự tồn tại.* Trong số các hệ số thứ nhất của các dạng trong lớp, cho $a$ có giá trị tuyệt đối nhỏ nhất. Một phép dịch cho một dạng $[a, b, c]$ với $\lvert b \rvert \leq \lvert a \rvert$, và $\lvert c \rvert \geq \lvert a \rvert$ theo cách chọn $a$. Nếu $ac > 0$ thì $d \leq a^2 - 4a^2 < 0$, điều này sai. Vậy $d = b^2 + 4\lvert ac \rvert \geq 4a^2$. Bây giờ ta dịch lần nữa để $\sqrt d - 2\lvert a \rvert < b < \sqrt d$. Khi đó $b > 0$ và $2\lvert a \rvert \leq \sqrt d < \sqrt d + b$. Theo @lem:qfld-reduced-real, dạng này là rút gọn.

*Các dạng kề.* Với một dạng rút gọn $[c, b', c']$, bổ đề cho $\sqrt d - 2\lvert c \rvert < b' < \sqrt d$. Trong khoảng này có đúng một số thuộc lớp của $-b$ modulo $2c$. Vậy có nhiều nhất một dạng kề phải. Để tìm nó, cho $(u, v)$ là một cơ sở rút gọn có dạng $[a, b, c]$. Đặt
$$ w = u + kv, \qquad k = \Bigl\lfloor \frac{\lvert u' \rvert}{\lvert v' \rvert} \Bigr\rfloor \geq 1 . $$ {#eq:qfld-successor}
Khi đó $w > v$. Vì $u'$ và $v'$ trái dấu, $w' = u' + kv'$ có giá trị tuyệt đối $\lvert u' \rvert - k\lvert v' \rvert$, nằm giữa $0$ và $\lvert v' \rvert$, và nó có dấu của $u'$. Nó khác $0$, vì $w \neq 0$. Vậy $(v, w)$ là một cơ sở rút gọn. Dạng của nó tương đương với $[a, b, c]$ và có hệ số thứ nhất $c$. Cơ sở định hướng $(v, -\sigma w)$, sai khác dấu chung $\sigma$, là cơ sở $(\sigma v, -u - kv)$. Đây là phép đổi chỗ $(\alpha, \beta) \mapsto (\beta, -\alpha)$ và một phép dịch, nên hệ số giữa bằng $-b$ modulo $2c$.

*Chỉ có một phần tử kế sau và một phần tử kế trước.* Nếu $(v, w)$ là một cơ sở rút gọn bất kỳ với $v$ đã cho thì $w = \pm u + kv$ với $k \in \mathbb{Z}$. Với dấu $-$, số $w' = -u' + kv'$ chỉ trái dấu với $v'$ khi $k < 0$, và khi đó $w < 0$. Vậy dấu là $+$, và $0 < \lvert u' \rvert - k\lvert v' \rvert < \lvert v' \rvert$ cho số $k$ của @eq:qfld-successor. Tương tự, $(u, v)$ có đúng một cơ sở kế trước $(t, u)$, với $t = v - \lfloor v/u \rfloor u$. Vậy có một xích $\dots, e_{-1}, e_0, e_1, \dots$ các số dương mà mọi $(e_j, e_{j+1})$ là cơ sở rút gọn của $\mathfrak{a}$. Từ $e_{j+2} \geq e_j + e_{j+1} > 2e_j$ ta thấy $e_j \to \infty$ khi $j \to \infty$ và $e_j \to 0$ khi $j \to -\infty$.

*Chỉ có một xích.* Ta khẳng định: nếu $(u, v)$ là một cơ sở rút gọn và $\xi \in \mathfrak{a}$ khác $0$ với $\lvert \xi \rvert < v$ thì $\lvert \xi' \rvert \geq \lvert u' \rvert$. Cho $\xi = xu + yv$. Nếu $y = 0$ thì điều này đúng. Nếu $y \neq 0$ thì $x$ và $y$ trái dấu, vì nếu không thì $\lvert \xi \rvert \geq v$. Vì $u'$ và $v'$ cũng trái dấu, $\lvert \xi' \rvert = \lvert x \rvert\lvert u' \rvert + \lvert y \rvert\lvert v' \rvert > \lvert u' \rvert$.

Bây giờ cho $(u, v)$ là một cơ sở rút gọn bất kỳ của $\mathfrak{a}$, và cho $e_j \leq u < e_{j+1}$. Khẳng định cho $(e_j, e_{j+1})$ và $\xi = u$ cho $\lvert u' \rvert \geq \lvert e_j' \rvert$. Khẳng định cho $(u, v)$ và $\xi = e_j < v$ cho $\lvert e_j' \rvert \geq \lvert u' \rvert$. Vậy $u' = \pm e_j'$, do đó $u = \pm e_j$, và $u = e_j$ vì cả hai đều dương. Theo tính duy nhất của phần tử kế sau, $v = e_{j+1}$.

*Chu trình.* Khi nào hai cơ sở rút gọn $(u, v)$ và $(u_1, v_1)$ của $\mathfrak{a}$ có cùng dạng? Khi đó $v/u = v_1/u_1$, nên $(u_1, v_1) = (\lambda u, \lambda v)$ với $\lambda > 0$. Từ $\lambda\mathfrak{a} = \mathfrak{a}$ ta thấy $\lambda$ là một phần tử khả nghịch, và $\operatorname{N}(u_1) = \operatorname{N}(u)$ cho $\operatorname{N}(\lambda) = 1$. Ngược lại, mọi phần tử khả nghịch dương có chuẩn $1$ đều giữ nguyên dạng. Phép nhân với $\eta$ đưa xích vào chính nó và giữ thứ tự, nên có $n \geq 1$ với $\eta e_j = e_{j+n}$ với mọi $j$. Mọi phần tử khả nghịch dương có chuẩn $1$ là lũy thừa của $\eta$. Vậy các dạng của $(e_0, e_1), \dots, (e_{n-1}, e_n)$ đôi một khác nhau, và sau đó chúng lặp lại. Chúng là tất cả các dạng rút gọn của lớp. Dấu của $e_j'$ đổi ở mỗi bước, và $\eta' > 0$, nên $n$ là chẵn.
:::

Các dạng rút gọn của một lớp cùng với bước đi tới dạng kề là một **chu trình các dạng rút gọn**. Chứng minh cũng cho thấy một vòng làm gì: nó nhân cơ sở với $\eta$. Vì $e_{j+1}/e_j = \lvert \theta_j \rvert$ với nghiệm $\theta_j$ của dạng thứ $j$, ta được
$$ \eta = \prod_{j=1}^{n} \frac{b_j + \sqrt d}{2\lvert a_j \rvert} $$ {#eq:qfld-unit-product}
cho $n$ dạng $[a_j, b_j, c_j]$ của một chu trình bất kỳ. Ngoài ra, $e_{j+2}/e_{j+1} = k_j + e_j/e_{j+1}$ với các số $k_j$ của @eq:qfld-successor. Vậy dãy tuần hoàn $(k_j)$ là liên phân số của các nghiệm, đọc ngược. Đây là chứng minh thứ hai rằng một chu kỳ của một liên phân số cho một phần tử khả nghịch, như trong @thm:pell-from-cf.

::: algorithm alg:qfld-cycles (Các chu trình dạng rút gọn) {lean="none: thuật toán tính các chu trình của các dạng rút gọn không xác định, mà Mathlib không có"}
Đầu vào: một biệt thức cơ bản $d > 0$; đối với hàm thứ nhất còn có một dạng rút gọn. Đầu ra: dạng kề phải của dạng đó; danh sách mọi chu trình, có độ dài là $h^+(d)$.

```go file=examples/T2/quadratic/quadratic.go region=cycles
// Next returns the right neighbor of the reduced form f of discriminant d > 0.
func Next(f Form, d int64) Form {
    s, m := isqrt(d), 2*abs(f.C)
    b := s - mod(s+f.B, m) // the largest b <= s with b = -f.B mod 2c
    return Form{f.C, b, (b*b - d) / (4 * f.C)}
}

// Cycles returns the cycles of the reduced forms of the fundamental
// discriminant d > 0. Their number is the narrow class number.
func Cycles(d int64) [][]Form {
    var cycles [][]Form
    seen := map[Form]bool{}
    for b := mod(d, 2); b*b < d; b += 2 {
        n := (d - b*b) / 4 // a and c have opposite signs, and |ac| = n
        for a := int64(1); a <= n; a++ {
            for _, f := range []Form{{a, b, -n / a}, {-a, b, n / a}} {
                if n%a != 0 || b <= abs(f.A+f.C) || seen[f] {
                    continue
                }
                var cycle []Form
                for g := f; !seen[g]; g = Next(g, d) {
                    seen[g] = true
                    cycle = append(cycle, g)
                }
                cycles = append(cycles, cycle)
            }
        }
    }
    return cycles
}
```
:::

## Số lớp và số lớp hẹp

::: proposition prop:qfld-narrow (Số lớp và số lớp hẹp) {lean="none: chứng minh rằng số lớp hẹp bằng số lớp hoặc gấp đôi số lớp, theo dấu của chuẩn của phần tử khả nghịch cơ bản, cần dãy khớp của nhóm lớp hẹp, mà Mathlib không có"}
Cho $d > 0$ là một biệt thức cơ bản. Nếu $\operatorname{N}(\varepsilon) = -1$ thì $h^+(d) = h(d)$. Nếu $\operatorname{N}(\varepsilon) = 1$ thì $h^+(d) = 2h(d)$.
:::

Chứng minh là @exr:qfld-narrow. Nó dùng lớp của $\sqrt d\,\mathcal{O}_K$, có dạng là $-f$ với $f$ là dạng chính. Với $\operatorname{N}(\varepsilon) = -1$, các dạng $[1, b, c]$ và $[-1, b, -c]$ nằm trong cùng một chu trình.

::: example ex:qfld-cycles (Các biệt thức 40, 12 và 229)
Với $d = 40$ có tám dạng rút gọn, trong hai chu trình (@fig:qfld-cycles):
$$ \begin{gathered} [1, 6, -1], [-1, 6, 1]; \\ [2, 4, -3], [-3, 2, 3], [3, 4, -2], [-2, 4, 3], [3, 2, -3], [-3, 4, 2] . \end{gathered} $$
Vậy $h^+(40) = 2$. Chu trình thứ nhất có phần tử khả nghịch $\bigl(\frac{6 + \sqrt{40}}{2}\bigr)^2 = (3 + \sqrt{10})^2 = 19 + 6\sqrt{10} = \eta$. Vì $\operatorname{N}(3 + \sqrt{10}) = -1$, ta cũng có $h(40) = 2$.

Với $d = 12$, các chu trình là $[1, 2, -2], [-2, 2, 1]$ và $[-1, 2, 2], [2, 2, -1]$. Ở đây $\varepsilon = 2 + \sqrt 3$ có chuẩn $1$. Vậy $h^+(12) = 2$ và $h(12) = 1$. Mọi iđêan của $\mathbb{Z}[\sqrt 3]$ là iđêan chính, nhưng $\sqrt 3\,\mathbb{Z}[\sqrt 3]$ không có phần tử sinh nào có chuẩn dương.

Với $d = 229$ có $14$ dạng rút gọn trong ba chu trình, với $2$, $6$ và $6$ dạng. Vì $\varepsilon = (15 + \sqrt{229})/2$ có chuẩn $-1$, ta có $h(229) = h^+(229) = 3$.
:::

::: figure fig:qfld-cycles {fig=t2-qfld-cycles width=0.95}
Hai chu trình dạng rút gọn với $d = 40$. Một mũi tên đi từ một dạng tới dạng kề phải của nó. Các hệ số thứ nhất đổi dấu ở mỗi bước.
:::

## Nghiệm của các phương trình chuẩn

Trong T1, các nghiệm của $x^2 - dy^2 = n$ chia thành hữu hạn họ dưới phép nhân với các phần tử khả nghịch (@prop:pell-general-classes). Các iđêan cho biết có bao nhiêu họ. Hai phần tử của $\mathcal{O}_K$ có cùng chuẩn $n \neq 0$ sinh ra cùng một iđêan khi và chỉ khi thương của chúng là một phần tử khả nghịch có chuẩn $1$. Vậy các họ phần tử có chuẩn $n$, dưới các phần tử khả nghịch có chuẩn $1$, tương ứng với các iđêan có chuẩn $\lvert n \rvert$ có một phần tử sinh với chuẩn $n$.

Chẳng hạn cho $x^2 - 2y^2 = 7$ trong $\mathbb{Z}[\sqrt 2]$. Có hai iđêan có chuẩn $7$, là hai nguyên tố trên $7$, và mọi iđêan của vành này đều là iđêan chính. Phần tử khả nghịch $1 + \sqrt 2$ có chuẩn $-1$, nên mỗi iđêan đó có một phần tử sinh với chuẩn $7$. Đây là hai họ của @ex:pell-general-7.

::: check chk:qfld-real
1. Tìm các phần tử khả nghịch cơ bản với $d = 24$ và $d = 60$ từ @prop:qfld-units.
2. Tìm mọi dạng rút gọn có biệt thức $13$ và chu trình của chúng. Kiểm tra @eq:qfld-unit-product.
3. Phương trình $x^2 - 10y^2 = 2$ có nghiệm nguyên không? Dùng các chu trình với $d = 40$ để quyết định điều tương tự cho $x^2 - 10y^2 = -1$ và cho $2x^2 + 4xy - 3y^2 = 3$.
:::
