---
title: "Định lý không điểm yếu"
source: content/A7-commutative-algebra/06-nullstellensatz/03-nlst-weak.md
source_hash: "bfc83d64"
translator: agent
reviewed_by: ""
---

Cho $P = k[x_1, \dots, x_n]$. Với một điểm $a = (a_1, \dots, a_n) \in k^n$, đặt
$$ \mathfrak{m}_a = (x_1 - a_1, \dots, x_n - a_n) . $$ {#eq:nlst-point-ideal}
Đây là iđêan gồm mọi đa thức triệt tiêu tại $a$. Thật vậy, hãy viết lại $f$ thành một đa thức theo các hiệu $x_i - a_i$. Hạng tử tự do của nó là $f(a)$, còn các hạng tử khác nằm trong $\mathfrak{m}_a$. Vậy $\mathfrak{m}_a$ là hạt nhân của phép tính giá trị $P \to k$ tại $a$, và nó là một iđêan tối đại với trường thặng dư $k$. Điều này đúng trên mọi trường. Ta tìm lại được điểm từ iđêan, vì $V(\mathfrak{m}_a) = \{a\}$.

Dạng yếu của **định lý không điểm Hilbert** nói rằng trên một trường đóng đại số không có iđêan tối đại nào khác.

::: theorem thm:nlst-weak (Định lý không điểm yếu)
Cho $k$ là một trường đóng đại số và $P = k[x_1, \dots, x_n]$.

1. Ánh xạ $a \mapsto \mathfrak{m}_a$ là một song ánh từ $k^n$ lên tập các iđêan tối đại của $P$.
2. Mọi iđêan thực sự $J$ của $P$ đều có một không điểm, tức là $V(J) \neq \emptyset$.
3. Các đa thức $f_1, \dots, f_m \in P$ không có không điểm chung trong $k^n$ đúng khi có $g_1, \dots, g_m \in P$ với $1 = g_1 f_1 + \dots + g_m f_m$.
:::

::: proof
1. Cho $\mathfrak{m}$ là một iđêan tối đại của $P$. Theo phần 1 của @prop:nlst-residue-fields, ánh xạ $k \to P/\mathfrak{m}$ là một đẳng cấu. Vậy với mỗi $i$ có $a_i \in k$ với $x_i - a_i \in \mathfrak{m}$. Do đó $\mathfrak{m}_a \subseteq \mathfrak{m}$, và hai iđêan bằng nhau vì $\mathfrak{m}_a$ tối đại. Điểm $a$ là duy nhất, vì $V(\mathfrak{m}_a) = \{a\}$.
2. Iđêan thực sự $J$ nằm trong một iđêan tối đại, và iđêan này là $\mathfrak{m}_a$ với một $a$ nào đó. Mọi $f \in J$ đều nằm trong $\mathfrak{m}_a$, nên $f(a) = 0$ và $a \in V(J)$.
3. Một chứng chỉ loại trừ mọi không điểm chung, như @sec:nlst-opening đã chỉ ra. Nếu không có không điểm chung nào thì iđêan $J = (f_1, \dots, f_m)$ có $V(J) = \emptyset$. Theo phần 2, nó không phải là iđêan thực sự, nên $1 \in J$.
:::

::: lean thm:nlst-weak
:::

@fig:nlst-maximal minh họa song ánh này cho mặt phẳng.

::: figure fig:nlst-maximal {fig=a7-nlst-maximal width=0.85}
Các điểm và các iđêan tối đại của $k[x, y]$ với một trường đóng đại số $k$. Mỗi điểm $(a, b)$ của mặt phẳng, bên trái, được ghép với iđêan $(x - a, y - b)$ gồm các đa thức triệt tiêu tại đó, bên phải. Không có iđêan tối đại nào khác.
:::

Định lý này trả lời câu hỏi của A4, @sec:noeth-varieties, về việc những iđêan nào có không điểm.

## Các trường khác

Với một trường $k$ không đóng đại số, các không điểm xuất hiện trong bao đóng đại số $\overline{k}$ (A5, @thm:aclo-existence).

::: corollary cor:nlst-any-field (Không điểm trên bao đóng đại số)
Cho $k$ là một trường bất kỳ, $\overline{k}$ là một bao đóng đại số của $k$, và $P = k[x_1, \dots, x_n]$.

1. Mọi iđêan tối đại của $P$ đều là tập gồm mọi $f \in P$ với $f(a) = 0$, với một điểm $a \in \overline{k}^n$ nào đó. Ngược lại, với mọi $a \in \overline{k}^n$, tập này là một iđêan tối đại.
2. Mọi iđêan thực sự của $P$ đều có một không điểm trong $\overline{k}^n$.
3. Nếu $f_1, \dots, f_m \in P$ không có không điểm chung trong $\overline{k}^n$ thì $1 = g_1 f_1 + \dots + g_m f_m$ với các $g_i \in P$.
:::

::: proof
1. Cho $\mathfrak{m}$ là tối đại. Theo @prop:nlst-residue-fields, $P/\mathfrak{m}$ là một mở rộng hữu hạn của $k$. Theo A5, @thm:aclo-uniqueness, có một đồng cấu $\tau : P/\mathfrak{m} \to \overline{k}$ trên $k$. Cho $a_i$ là ảnh qua $\tau$ của lớp của $x_i$. Khi đó $f(a_1, \dots, a_n)$ là ảnh của lớp của $f$. Vì $\tau$ là đơn ánh nên giá trị này bằng $0$ đúng khi $f \in \mathfrak{m}$. Ngược lại, phép tính giá trị $f \mapsto f(a)$ có ảnh là $k[a_1, \dots, a_n]$. Đây là một miền nguyên nguyên trên $k$, nên nó là một trường theo @prop:intx-field, và hạt nhân là tối đại.
2. Một iđêan thực sự nằm trong một iđêan tối đại, nên phần 1 cho một không điểm.
3. Theo phần 2, iđêan $(f_1, \dots, f_m)$ của $P$ không phải là iđêan thực sự.
:::

::: lean cor:nlst-any-field
:::

Nếu các đa thức hệ số hữu tỉ không có không điểm phức chung thì phần 3 cho một chứng chỉ với hệ số hữu tỉ.

::: example ex:nlst-real-plane (Các iđêan tối đại của $\mathbb{R}[x, y]$)
Theo hệ quả, một iđêan tối đại $\mathfrak{m}$ của $\mathbb{R}[x, y]$ là tập các đa thức thực triệt tiêu tại một điểm $a \in \mathbb{C}^2$. Một đa thức thực triệt tiêu tại $a$ thì cũng triệt tiêu tại điểm liên hợp $\bar{a}$. Vậy $a$ và $\bar{a}$ cho cùng một iđêan.

Ngược lại, giả sử $a$ và $b$ cho cùng một iđêan $\mathfrak{m}$. Khi đó $x \mapsto a_1$, $y \mapsto a_2$ và $x \mapsto b_1$, $y \mapsto b_2$ xác định hai đồng cấu $\mathbb{R}[x, y]/\mathfrak{m} \to \mathbb{C}$ trên $\mathbb{R}$. Nếu trường thặng dư là $\mathbb{R}$ thì hai đồng cấu này trùng nhau. Nếu không, trường thặng dư đẳng cấu với $\mathbb{C}$, và các tự đẳng cấu duy nhất của trường này trên $\mathbb{R}$ là ánh xạ đồng nhất và phép liên hợp. Vậy $b = a$ hoặc $b = \bar{a}$.

Do đó các iđêan tối đại của $\mathbb{R}[x, y]$ ứng với các điểm thực và các cặp $\{a, \bar{a}\}$ gồm hai điểm phức liên hợp. Đường cong $x^2 + y^2 + 1 = 0$ không có điểm nào thuộc loại thứ nhất. Cặp $\{(i, 0), (-i, 0)\}$ nằm trên nó và cho iđêan tối đại $(x^2 + 1, y)$, iđêan này chứa $x^2 + y^2 + 1$.
:::

## Tìm một chứng chỉ

Nếu các $g_i$ có bậc không quá $N$ thì @eq:nlst-certificate là một hệ phương trình tuyến tính cho các hệ số của chúng. Vậy ta có thể lần lượt thử $N = 0, 1, 2, \dots$.

::: algorithm alg:nlst-certificate (Một chứng chỉ có bậc bị chặn)
Đầu vào: các đa thức $f, g, h \in \mathbb{Q}[x_1, \dots, x_n]$ với $n \leq 4$, và một cận $N$. Đầu ra: các đa thức $u, v$ có bậc toàn phần không quá $N$ với $h = uf + vg$, hoặc câu trả lời rằng không có. Với $h = 1$, đây là một chứng chỉ cho thấy $f$ và $g$ không có không điểm chung.

```go file=examples/A7/nullstellensatz/nullstellensatz.go region=certificate
mons := Monomials(vars(f, g, h), N) // the monomials of total degree at most N
var cols []Poly                     // the products (monomial)*f, then (monomial)*g
for _, p := range []Poly{f, g} {
    for _, m := range mons {
        cols = append(cols, p.Shift(m))
    }
}
c, ok := solve(cols, h) // one linear equation for each monomial that occurs
if !ok {
    return nil, nil, false // no u and v of degree at most N
}
u, v = make(Poly), make(Poly)
for i, m := range mons {
    u.add(m, c[i])
    v.add(m, c[len(mons)+i])
}
return u, v, true
```
:::

Các bài kiểm thử trong `examples/A7/nullstellensatz` tìm được $u = -1$ và $v = y$ cho $xy - 1$ và $x$ với $N = 1$, và không tìm được gì với $N = 0$. Theo phần 3 của hệ quả, việc tìm kiếm dừng lại với mọi cặp không có không điểm chung trong $\overline{\mathbb{Q}}^n$. Với các cặp khác, nó chạy mãi, trừ khi biết trước một cận cho $N$ (@sec:nlst-effective).

::: check chk:nlst-weak
1. Điểm nào của $\mathbb{C}^2$ ứng với iđêan tối đại $(x + y - 3, x - y - 1)$ của $\mathbb{C}[x, y]$?
2. Những điểm nào của $\mathbb{C}^2$ cho iđêan tối đại $(x^2 - 2, y^2 - 3)$ của $\mathbb{Q}[x, y]$?
3. Tìm các phần tử sinh của iđêan tối đại của $\mathbb{R}[x, y]$ ứng với cặp $(1 + i, i)$, $(1 - i, -i)$.
:::
