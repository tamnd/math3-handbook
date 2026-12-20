---
title: Nội suy
source: content/A4-rings/07-chinese-remainder-rings/04-rcrt-interpolation.md
source_hash: "e03e2f0e"
translator: agent
reviewed_by: ""
---

Các tập ở cấp phổ thông tìm một đa thức đi qua các điểm cho trước (S17), và A2, Chương 3 dựng cơ sở Lagrange cho việc đó (@def:dual-lagrange-basis). Mục này cho thấy rằng nội suy là định lý phần dư Trung Hoa trong vành $F[x]$. Số dư của $f$ modulo $x - a$ là giá trị $f(a)$, nên một hệ các số dư là một danh sách các giá trị. Các iđêan $(x - a)^m$ cho nhiều hơn: chúng cố định cả các giá trị của các đạo hàm.

## Nội suy Lagrange

Cho $F$ là một trường, và cho $a_0, a_1, \dots, a_n$ là các phần tử phân biệt của $F$. Các iđêan $(x - a_i)$ đôi một nguyên tố cùng nhau theo @ex:rcrt-coprime-poly, và tích của chúng là $(m)$ với
$$ m = (x - a_0)(x - a_1) \cdots (x - a_n) . $$
Theo @prop:pring-factor-theorem, phép lấy giá trị tại $a_i$ cho $F[x]/(x - a_i) \cong F$, và lớp của $f$ được biến thành $f(a_i)$. Vậy @thm:rcrt-crt cho một đẳng cấu
$$ F[x]/(m) \;\cong\; F^{n+1}, \qquad f \mapsto (f(a_0), f(a_1), \dots, f(a_n)) . $$ {#eq:rcrt-values}
Phép chia cho $m$ (@thm:pring-division) cho mỗi lớp modulo $m$ đúng một đại diện bằng $0$ hoặc có bậc không quá $n$. Hai sự kiện này cùng nhau cho định lý.

::: theorem thm:rcrt-interpolation (Nội suy)
Cho $F$ là một trường, cho $a_0, \dots, a_n$ là các phần tử phân biệt của $F$, và cho $b_0, \dots, b_n$ là các phần tử bất kỳ của $F$. Có đúng một đa thức $f$ trong $F[x]$ bằng $0$ hoặc có bậc không quá $n$, với $f(a_i) = b_i$ với mỗi $i$. Đó là
$$ f = \sum_{i=0}^{n} b_i \, l_i, \qquad l_i = \prod_{j \neq i} \frac{x - a_j}{a_i - a_j} . $$
:::

::: proof
Theo @eq:rcrt-values có một lớp modulo $m$ với các giá trị $b_0, \dots, b_n$, và chỉ một lớp. Số dư của nó khi chia cho $m$ là $f$ duy nhất có bậc không quá $n$ trong lớp đó. Hai đa thức bậc không quá $n$ có cùng các giá trị nằm trong cùng một lớp, vì hiệu của chúng có $n + 1$ nghiệm $a_i$ và do đó là một bội của $m$ (@thm:pring-roots). Bậc của hiệu không quá $n$, nên nó bằng $0$.

Với công thức, theo chứng minh của @thm:rcrt-crt. Phần tử $e_i$ phải nằm trong tích của các iđêan $(x - a_j)$ với $j \neq i$, và nó phải bằng $1$ modulo $x - a_i$. Đa thức $l_i$ là một bội của mỗi $x - a_j$ với $j \neq i$, và $l_i(a_i) = 1$. Vậy $e_i = l_i$ thỏa mãn, và $f = \sum b_i l_i$ có các giá trị $b_i$. Mỗi $l_i$ có bậc $n$, nên $f$ bằng $0$ hoặc có bậc không quá $n$.
:::

::: lean thm:rcrt-interpolation
:::

Các $l_i$ là cơ sở Lagrange của A2, và định lý là @prop:dual-lagrange. Các phương trình @eq:rcrt-idempotents trở thành các đồng nhất thức
$$ l_i \, l_j \equiv 0 \ (i \neq j), \qquad l_i^2 \equiv l_i, \qquad l_0 + l_1 + \dots + l_n \equiv 1 \pmod m . $$
Đồng nhất thức cuối là một đẳng thức của các đa thức, không chỉ là một đồng dư. Hai vế có bậc không quá $n$ và có cùng các giá trị tại $n + 1$ nút.

::: example ex:rcrt-three-points (Ba điểm)
Tìm $f$ trong $\mathbb{Q}[x]$ có bậc không quá $2$ với $f(0) = 1$, $f(1) = 3$ và $f(3) = 2$. Cơ sở Lagrange cho các nút $0$, $1$, $3$ là
$$ l_0 = \frac{(x - 1)(x - 3)}{3}, \qquad l_1 = -\frac{x(x - 3)}{2}, \qquad l_2 = \frac{x(x - 1)}{6} . $$
Vậy
$$ f = l_0 + 3 l_1 + 2 l_2 = \frac{-5x^2 + 17x + 6}{6} . $$
Kiểm tra: $f(1) = 18/6 = 3$ và $f(3) = 12/6 = 2$.
:::

@fig:rcrt-interpolation vẽ ba đa thức cơ sở và tổ hợp của chúng.

::: figure fig:rcrt-interpolation {fig=a4-rcrt-interpolation width=0.95}
(a) Các đa thức cơ sở Lagrange $l_0$, $l_1$ và $l_2$ cho các nút $0$, $1$ và $3$. Mỗi đa thức có giá trị $1$ tại nút của chính nó, được đánh dấu bằng một điểm, và giá trị $0$ tại hai nút còn lại. (b) Đa thức $f = l_0 + 3 l_1 + 2 l_2$ đi qua các điểm $(0, 1)$, $(1, 3)$ và $(3, 2)$.
:::

Trên trường hữu hạn $\mathbb{F}_p$ cùng phương pháp này dùng được cho tối đa $p$ nút, vì các nút phải là các phần tử phân biệt của $\mathbb{F}_p$. Trên một vành không phải trường nó có thể thất bại. Trong $\mathbb{Z}[x]$ các iđêan $(x)$ và $(x - 2)$ không nguyên tố cùng nhau (@ex:rcrt-coprime-poly), và thật vậy đa thức với $f(0) = 0$ và $f(2) = 1$ là $x/2$, không nằm trong $\mathbb{Z}[x]$.

::: algorithm alg:rcrt-polynomials (Nội suy trên một trường nguyên tố)
1. $m \gets (x - a_0)(x - a_1) \cdots (x - a_n)$, $f \gets 0$
2. với $i = 0, \dots, n$
3. | $m_i \gets m / (x - a_i)$, bằng phép chia có dư
4. | $v \gets m_i(a_i)$; nếu $v = 0$, dừng: hai nút bằng nhau
5. | $e_i \gets v^{-1} m_i$
6. | $f \gets f + b_i e_i$
7. trả về $f$
:::

Bước 3 thay tích $\prod_{j \neq i}(x - a_j)$ bằng một phép chia, và bước 5 nhân nó với một hằng số để giá trị của nó tại $a_i$ bằng $1$. Gói `crt` dùng gói `fpoly` của Chương 2 cho các đa thức trên $\mathbb{F}_p$:

```go file=examples/A4/crt/crt.go region=polynomials
m := fpoly.New(p, 1) // m = (x - a_0)(x - a_1) ... (x - a_n)
for _, a := range xs {
    m = m.Mul(fpoly.New(p, -a, 1))
}
f := fpoly.Zero(p)
for i, a := range xs {
    mi, r := m.DivMod(fpoly.New(p, -a, 1)) // m_i = m / (x - a_i)
    if !r.IsZero() {
        panic("crt: impossible remainder")
    }
    v := mi.Eval(a) // m_i(a_i), not 0 when the nodes are distinct
    if v == 0 {
        panic("crt: two nodes are equal modulo p")
    }
    e := mi.Scale(fpoly.InvMod(v, p)) // e_i(a_i) = 1, e_i(a_j) = 0
    f = f.Add(e.Scale(ys[i]))
}
return f
```

## Nội suy Hermite

Bây giờ thay $x - a$ bằng một lũy thừa $(x - a)^m$. Viết $f$ theo các lũy thừa của $x - a$, bằng cách đặt $x = (x - a) + a$ và khai triển:
$$ f = c_0 + c_1 (x - a) + c_2 (x - a)^2 + \cdots . $$
Khi đó $f \bmod (x - a)^m$ là $c_0 + c_1(x - a) + \dots + c_{m-1}(x - a)^{m-1}$. Với $F = \mathbb{Q}$, $\mathbb{R}$ hoặc $\mathbb{C}$, lấy đạo hàm $j$ lần và đặt $x = a$ để được $f^{(j)}(a) = j! \, c_j$. Vậy lớp của $f$ modulo $(x - a)^m$ được cố định bởi các giá trị $f(a), f'(a), \dots, f^{(m-1)}(a)$, và mọi giá trị đều có thể xảy ra.

::: corollary cor:rcrt-hermite (Nội suy Hermite)
Cho $F$ là $\mathbb{Q}$, $\mathbb{R}$ hoặc $\mathbb{C}$. Cho $a_1, \dots, a_k$ là các phần tử phân biệt của $F$, và cho $m_1, \dots, m_k \geq 1$ với $N = m_1 + \dots + m_k$. Với mọi giá trị $b_{ij}$ trong $F$ có đúng một đa thức $f$ bằng $0$ hoặc có bậc nhỏ hơn $N$, với
$$ f^{(j)}(a_i) = b_{ij} \qquad \text{với } 1 \leq i \leq k \text{ và } 0 \leq j < m_i . $$
:::

::: proof
Các iđêan $(x - a_i)$ đôi một nguyên tố cùng nhau, nên các iđêan $(x - a_i)^{m_i}$ đôi một nguyên tố cùng nhau theo @lem:rcrt-coprime-product. Tích của chúng là $(h)$ với $h = \prod (x - a_i)^{m_i}$, có bậc $N$. Theo @thm:rcrt-crt,
$$ F[x]/(h) \cong F[x]/(x - a_1)^{m_1} \times \dots \times F[x]/(x - a_k)^{m_k} . $$
Theo nhận xét trước hệ quả, các giá trị $b_{ij}$ cố định một lớp trong mỗi nhân tử. Vậy chúng cố định một lớp modulo $h$, và số dư của lớp đó khi chia cho $h$ là $f$ duy nhất có bậc nhỏ hơn $N$.
:::

Với một điểm, hệ quả là công thức Taylor cho đa thức. Với $m_i = 1$ nó là @thm:rcrt-interpolation.

::: example ex:rcrt-hermite (Giá trị và hệ số góc tại hai điểm)
Tìm $f$ có bậc không quá $3$ với $f(0) = 0$, $f'(0) = 1$, $f(1) = 1$ và $f'(1) = 0$. Hai điều kiện đầu nói rằng $f \equiv x \pmod{x^2}$, nên $f = x + x^2 (c + dx)$. Khi đó $f(1) = 1 + c + d = 1$ và $f'(1) = 1 + 2(c + d) + d = 0$. Vậy $d = -1$, $c = 1$, và
$$ f = x + x^2 - x^3 . $$
@fig:rcrt-hermite cho thấy đồ thị cùng hai tiếp tuyến của nó.
:::

::: figure fig:rcrt-hermite {fig=a4-rcrt-hermite width=0.7}
Đa thức bậc ba $f = x + x^2 - x^3$ với $f(0) = 0$ và $f'(0) = 1$, và với $f(1) = 1$ và $f'(1) = 0$. Các đoạn thẳng ngắn là các tiếp tuyến tại $0$ và tại $1$, với hệ số góc $1$ và $0$.
:::

::: check chk:rcrt-interpolation
1. Tìm $f$ trong $\mathbb{Q}[x]$ có bậc không quá $2$ với $f(-1) = 4$, $f(0) = 1$ và $f(1) = 0$.
2. Tìm đa thức $f$ có bậc không quá $2$ trên $\mathbb{F}_5$ với $f(1) = 1$, $f(2) = 0$ và $f(3) = 0$.
3. Tìm $f$ có bậc không quá $2$ với $f(0) = 1$, $f'(0) = 2$ và $f(1) = 0$.
:::
