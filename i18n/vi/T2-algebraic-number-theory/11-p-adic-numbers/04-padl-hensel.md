---
title: "Bổ đề Hensel"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/04-padl-hensel.md
source_hash: "4c3d2dc9"
translator: agent
reviewed_by: ""
---

Trong @sec:padl-opening, mỗi chữ số mới của $\sqrt2$ đến từ một phương trình đồng dư tuyến tính. Phương pháp Newton làm cùng việc đó trong ít bước hơn.

## Phương pháp Newton trong các số nguyên p-adic

::: theorem thm:padl-hensel (Bổ đề Hensel)
Cho $f(x) \in \mathbb{Z}_p[x]$ và $a \in \mathbb{Z}_p$ với
$$ \lvert f(a) \rvert_p < \lvert f'(a) \rvert_p^2 . $$ {#eq:padl-hensel}
Khi đó có đúng một nghiệm $\xi \in \mathbb{Z}_p$ của $f(x)$ với $\lvert \xi - a \rvert_p < \lvert f'(a) \rvert_p$. Nó thỏa mãn $\lvert \xi - a \rvert_p = \lvert f(a)/f'(a) \rvert_p$ và $\lvert f'(\xi) \rvert_p = \lvert f'(a) \rvert_p$. Cho $t = \lvert f(a) \rvert_p/\lvert f'(a) \rvert_p^2 < 1$. Dãy
$$ a_0 = a , \qquad a_{n + 1} = a_n - \frac{f(a_n)}{f'(a_n)} $$ {#eq:padl-newton}
được xác định, và $\lvert \xi - a_n \rvert_p \leq \lvert f'(a) \rvert_p\, t^{2^n}$ với mọi $n$.
:::

::: lean thm:padl-hensel
:::

Đây là **bổ đề Hensel cho số nguyên p-adic**. Trường hợp thường gặp nhất là $\lvert f'(a) \rvert_p = 1$. Khi đó giả thiết nói rằng $a$ là một nghiệm modulo $p$ và $f'(a) \not\equiv 0 \pmod p$ (N3, @exr:cmpl-hensel-lemma).

::: proof
Cho $d = \lvert f'(a) \rvert_p$, nên $0 < d \leq 1$. Ta bỏ chỉ số $p$ của giá trị tuyệt đối. Với $x, h \in \mathbb{Z}_p$, khai triển của $f(x + h)$ theo các lũy thừa của $h$ có các hệ số trong $\mathbb{Z}_p$, nên
$$ f(x + h) = f(x) + f'(x)h + g h^2 , \qquad f'(x + h) = f'(x) + g_1h $$ {#eq:padl-taylor}
với $g, g_1 \in \mathbb{Z}_p$ phụ thuộc vào $x$ và $h$.

*Một bước.* Đặt $h = -f(a)/f'(a)$. Khi đó $\lvert h \rvert = td < d \leq 1$, nên $a_1 = a + h$ nằm trong $\mathbb{Z}_p$. Theo @eq:padl-taylor, $f(a_1) = gh^2$, nên $\lvert f(a_1) \rvert \leq t^2d^2$. Ngoài ra $\lvert f'(a_1) \rvert = \lvert f'(a) + g_1h \rvert = d$, vì $\lvert g_1h \rvert < d$. Vậy $a_1$ thỏa mãn giả thiết với cùng $d$ và với $t^2$ hoặc nhỏ hơn thay cho $t$.

*Mọi bước.* Theo quy nạp, dãy được xác định, $\lvert f'(a_n) \rvert = d$, $\lvert f(a_n) \rvert \leq d^2t^{2^n}$ và $\lvert a_{n + 1} - a_n \rvert \leq dt^{2^n}$. Vậy $(a_n)$ là một dãy Cauchy. Giới hạn $\xi$ của nó nằm trong $\mathbb{Z}_p$. Hàm $f$ liên tục, nên $f(\xi) = 0$ và $\lvert f'(\xi) \rvert = d$. Với $m > n$, bất đẳng thức tam giác mạnh cho $\lvert a_m - a_n \rvert \leq dt^{2^n}$, và $m \to \infty$ cho cận của $\lvert \xi - a_n \rvert$.

*Khoảng cách.* Nếu $t = 0$ thì $\xi = a$. Nếu không, $\lvert a_1 - a \rvert = td$ và $\lvert \xi - a_1 \rvert \leq dt^2 < td$. Vậy $\lvert \xi - a \rvert = td$ theo @eq:padl-isosceles, và đây là $\lvert f(a)/f'(a) \rvert$.

*Chỉ một nghiệm.* Cho $\xi$ và $\xi + h$ là các nghiệm ở khoảng cách nhỏ hơn $d$ từ $a$. Khi đó $\lvert h \rvert < d$. Theo @eq:padl-taylor tại $\xi$, ta có $f'(\xi)h = -gh^2$. Vế trái có giá trị tuyệt đối $d\lvert h \rvert$ và vế phải nhiều nhất là $\lvert h \rvert^2$. Với $h \neq 0$, điều này cho $d \leq \lvert h \rvert$, một mâu thuẫn.
:::

::: example ex:padl-newton (Số chữ số tăng gấp đôi)
Với $f(x) = x^2 - 2$ và $a = 3$ trong $\mathbb{Z}_7$, ta có $d = 1$ và $t = \frac17$. Dãy là $3$, $\frac{11}{6}$, $\frac{193}{132}, \dots$, và các sai số nhiều nhất là $7^{-1}, 7^{-2}, 7^{-4}, 7^{-8}, \dots$. Vậy $1$, $2$, $4$, $8$ chữ số đầu là đúng (@fig:padl-newton). Với các số thực, phương pháp Newton chỉ tăng gấp đôi số chữ số thập phân đúng một cách xấp xỉ. Ở đây số đếm là chính xác.
:::

::: figure fig:padl-newton {fig=t2-padl-newton width=0.95}
Các chữ số trong cơ số $7$ của các xấp xỉ Newton đầu tiên của $\sqrt2 \in \mathbb{Z}_7$, với chữ số thấp nhất ở bên trái. Các ô tô đậm là các chữ số trước sai số đầu tiên. Số ô đó là $1$, $2$, $4$, $8$.
:::

::: algorithm alg:padl-newton (Một nghiệm trong $\mathbb{Z}_p$ bằng phương pháp Newton) {lean="none: đặc tả của phép lặp Newton là sự hội tụ bậc hai modulo các lũy thừa của p, và bổ đề Hensel của Mathlib chỉ cho nghiệm"}
Đầu vào: một đa thức $f(x)$ với các hệ số nguyên, một số nguyên $a$ với @eq:padl-hensel, và $n$. Đầu ra: nghiệm $\xi$ của @thm:padl-hensel modulo $p^n$.

```go file=examples/T2/padic/padic.go region=newton
// Root returns modulo p^n the root of f that belongs to a, by Newton's
// method. The hypothesis is |f(a)| < |f'(a)|^2, else ok is false.
func Root(f []int64, a, p int64, n int) (root *big.Int, ok bool) {
    x, g := big.NewInt(a), derivative(f)
    c := val(eval(g, x), p)
    if val(eval(f, x), p) <= 2*c {
        return nil, false
    }
    pc, q := pow(p, c), pow(p, n+c)
    for {
        y, d := eval(f, x), eval(g, x)
        if val(y, p) >= n+c { // the distance to the root is at most p^-n
            return x.Mod(x, pow(p, n)), true
        }
        y.Quo(y, pc)
        d.Quo(d, pc)
        y.Mul(y, d.ModInverse(d, q))
        x.Mod(x.Sub(x, y), q)
    }
}
```
:::

Chương trình phải chia cho $f'(a_k)$, có thể chia hết cho $p^c$ với $c = v_p(f'(a))$. Vậy nó tính với nhiều hơn $c$ chữ số so với số chữ số mà nó trả về.

## Các bình phương

::: proposition prop:padl-squares (Các bình phương trong $\mathbb{Q}_p$) {lean="none: các lớp bình phương của các số p-adic cần bổ đề Hensel với việc xét các trường hợp tại 2, một chứng minh dài mà Mathlib không có"}
Cho $x = p^ku$ với $k \in \mathbb{Z}$ và một phần tử khả nghịch $u \in \mathbb{Z}_p$.

1. Với $p$ lẻ, $x$ là một bình phương trong $\mathbb{Q}_p$ khi và chỉ khi $k$ chẵn và $u$ là một bình phương modulo $p$.
2. Với $p = 2$, $x$ là một bình phương trong $\mathbb{Q}_2$ khi và chỉ khi $k$ chẵn và $u \equiv 1 \pmod 8$.

Vậy $\mathbb{Q}_p^\times$ modulo các bình phương có $4$ phần tử với $p$ lẻ và $8$ phần tử với $p = 2$.
:::

Chứng minh là @exr:padl-squares. Với $p = 2$, ta tìm nghiệm từ $a = 1$, với $f(x) = x^2 - u$. Ở đây $f'(1) = 2$ không khả nghịch, và giả thiết @eq:padl-hensel là $\lvert 1 - u \rvert_2 < \frac14$. Đây là điều kiện modulo $8$. @fig:padl-squares so sánh $\mathbb{Z}_7$ và $\mathbb{Z}_2$.

::: figure fig:padl-squares {fig=t2-padl-squares width=0.95}
Các phần tử khả nghịch của $\mathbb{Z}_7$ theo chữ số đầu của chúng, và các phần tử khả nghịch của $\mathbb{Z}_2$ theo ba chữ số đầu. Các lớp tô đậm gồm các bình phương, và các lớp khác không chứa bình phương nào. Với $p = 7$, chữ số đầu quyết định, và với $p = 2$ thì cần ba chữ số.
:::

Không trường $\mathbb{Q}_p$ nào có thứ tự. Thật vậy $1 - p^3$ là một bình phương $y^2$ theo mệnh đề. Vậy $y^2 + 1 + \dots + 1 = 0$ với $p^3 - 1$ số hạng $1$, và trong một trường có thứ tự, một tổng các bình phương khác không là dương.

::: pitfall pit:padl-mod-2
Một nghiệm modulo $p$ là không đủ khi đạo hàm triệt tiêu. Phương trình đồng dư $x^2 \equiv 3 \pmod 2$ có nghiệm $1$, nhưng $3$ không phải một bình phương trong $\mathbb{Q}_2$, vì $3 \not\equiv 1 \pmod 8$. Hãy luôn so sánh $\lvert f(a) \rvert_p$ với $\lvert f'(a) \rvert_p^2$.
:::

## Các căn của đơn vị

::: proposition prop:padl-roots-of-unity (Các căn bậc $(p - 1)$ của đơn vị) {lean="none: Mathlib không có phép nâng Teichmüller vào các số nguyên p-adic, và phép đếm các căn của đơn vị bậc p trừ 1 qua bổ đề Hensel thì dài"}
Phương trình $x^{p - 1} = 1$ có đúng $p - 1$ nghiệm trong $\mathbb{Q}_p$. Chúng khả nghịch, và có đúng một nghiệm trong mỗi lớp khác không modulo $p$.
:::

::: proof
Một nghiệm có $\lvert x \rvert_p^{p - 1} = 1$, nên nó khả nghịch. Cho $f(x) = x^{p - 1} - 1$ và $a \in \{1, \dots, p - 1\}$. Theo định lý nhỏ Fermat, $f(a) \equiv 0 \pmod p$, và $f'(a) = (p - 1)a^{p - 2}$ khả nghịch. Theo @thm:padl-hensel, có đúng một nghiệm trong lớp của $a$.
:::

Trong $\mathbb{Q}_5$, bốn nghiệm là $\pm1$ và hai căn bậc hai của $-1$. Các chữ số của căn nằm trong lớp của $2$ bắt đầu bằng $2, 1, 2, 1$.

::: check chk:padl-hensel
1. Với những số nguyên tố nào trong các số $3$, $5$, $7$, $11$ thì $x^2 = 5$ có nghiệm trong $\mathbb{Q}_p$?
2. Đa thức $f(x) = x^2 - 17$ có $f(1) = -16$. @thm:padl-hensel nói gì về nghiệm trong $\mathbb{Z}_2$ mà nó cho từ $a = 1$? Nghiệm đó nằm ở khoảng cách nào từ $1$?
3. Chứng tỏ rằng mọi phần tử khả nghịch $u \in \mathbb{Z}_3$ với $u \equiv 1 \pmod 9$ là một lập phương trong $\mathbb{Z}_3$. $4$ có phải một lập phương trong $\mathbb{Z}_3$ không?
:::
