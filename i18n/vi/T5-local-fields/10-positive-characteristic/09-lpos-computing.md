---
title: "Tính toán ở cột bên phải"
source: content/T5-local-fields/10-positive-characteristic/09-lpos-computing.md
source_hash: "510e4ddc"
translator: agent
reviewed_by: ""
---

Tính toán chính xác trong $\mathbb{F}_q[t]$ dễ hơn trong $\mathbb{Z}$, vì không có số nhớ và các hệ số không lớn lên. Mục này có hai thuật toán: dạng rút gọn của @sec:lpos-artin-schreier và hàm L của @sec:lpos-zeta. Các chương trình được viết cho $q = p$. Với $q = p^f$, chỉ có các phép toán trên hằng số là thay đổi.

## Dạng rút gọn

::: algorithm alg:lpos-reduce (Dạng rút gọn của một vế phải)
Đầu vào: $a \in \mathbb{F}_q((t))$ có cực điểm cấp không vượt quá $N$. Đầu ra: phần tử rút gọn thuộc lớp của $a$ trong $K/\wp(K)$.

1. Bỏ mọi số hạng có lũy thừa dương của $t$.
2. Với $i = N, N - 1, \dots, 1$: nếu $p \mid i$ thì cộng $c$ với $c^p = a_{-i}$ vào hệ số của $t^{-i/p}$, và đặt $a_{-i} = 0$. Với $q = p^f$, ta có $c = a_{-i}^{p^{f - 1}}$.
3. Thay hằng số $a_0$ bằng $\operatorname{Tr}(a_0)c_0$.
:::

Thuật toán này chính là chứng minh của @thm:lpos-artin-schreier. Vòng lặp đi từ $i$ lớn đến $i$ nhỏ, nên một số hạng được chuyển từ $i$ tới $\frac ip$ sẽ được xét lại. Với $q = p$, ta có $c = a_{-i}$ và $\operatorname{Tr}(a_0) = a_0$.

```go file=examples/T5/funcfield/funcfield.go region=reduce
// Reduce returns the reduced element in the class of a modulo z^p - z over
// F_p((t)). The entry i of a and of the result is the coefficient of t^(-i).
// The terms with positive powers of t do not change the class.
func Reduce(p int, a []int) []int {
    r := append([]int{0}, a...)[1:]
    for i := len(r) - 1; i > 0; i-- {
        if i%p == 0 {
            r[i/p] = (r[i/p] + r[i]) % p
            r[i] = 0
        }
    }
    return trim(r)
}

// Break returns the break m of y^p - y = a and the exponent of the different.
// It returns -1, 0 for an unramified extension of degree p, and ok = false if
// the equation has its roots in F_p((t)).
func Break(p int, a []int) (m, d int, ok bool) {
    r := Reduce(p, a)
    switch len(r) {
    case 0:
        return 0, 0, false
    case 1:
        return -1, 0, true
    }
    m = len(r) - 1
    return m, (p - 1) * (m + 1), true
}
```

Điểm nhảy bằng $-1$ đối với một mở rộng không phân nhánh, vì khi đó điểm nhảy đầu tiên của nhóm $G_{-1} = G$ là $-1$. Nếu dạng rút gọn bằng $0$ thì phương trình có các nghiệm trong $K$, và không có mở rộng nào.

## Các ký hiệu và hàm L

@cor:lpos-jacobi cho một thuật toán tính $\left(\frac ab\right)$ mà không bao giờ phải phân tích một đa thức thành nhân tử. Đó là thuật toán tìm ước chung lớn nhất có kèm theo dấu.

::: example ex:lpos-symbol-steps (Các bước để tính một ký hiệu)
Cho $q = 5$, $a = t^3 + 2$ và $b = t^4 + t + 1$. Ở đây $\frac{q - 1}2 = 2$ chẵn, nên luật thuận nghịch không cho dấu nào. Chỉ có hệ số cao nhất là quan trọng, và chỉ khi thành phần dưới có bậc lẻ.

1. Bậc của $a$ nhỏ hơn bậc của $b$, và $a$ là đa thức monic. Vậy $\left(\frac ab\right) = \left(\frac ba\right)$. Modulo $a$, ta có $t^4 = t \cdot t^3 \equiv -2t$. Vậy $b \equiv -t + 1 = -(t - 1)$.
2. Thành phần dưới $a$ có bậc lẻ $3$, và $\chi(-1) = 1$. Vậy $\left(\frac ba\right) = \left(\frac{t - 1}{t^3 + 2}\right) = \left(\frac{t^3 + 2}{t - 1}\right)$.
3. Tại $t = 1$, giá trị của $t^3 + 2$ là $3$, và $\chi(3) = -1$.

Vậy $\left(\frac ab\right) = -1$. Ta không cần biết $b$ có bất khả quy hay không. Nếu $b$ bất khả quy thì $a$ không phải là bình phương modulo $b$. Nếu $b$ khả quy thì điều này cũng đúng, vì ký hiệu bằng $-1$ với một nhân tử nguyên tố nào đó của $b$.
:::

::: algorithm alg:lpos-l-function (Tính hàm L bằng cách đếm)
Đầu vào: một số $q$ lẻ và một đa thức $g \in \mathbb{F}_q[t]$ không có nhân tử bình phương, có bậc $n \geq 1$. Đầu ra: các hệ số $a_0, \dots, a_{n - 1}$ của $L(u, g)$.

1. Với $m = 0, \dots, n - 1$, duyệt qua $q^m$ đa thức monic $a$ bậc $m$.
2. Tính $\left(\frac ga\right)$: chia thành phần trên cho thành phần dưới, tách hệ số cao nhất theo @eq:lpos-constant, hoán đổi hai thành phần theo @cor:lpos-jacobi, và lặp lại cho đến khi thành phần dưới bằng $1$. Nếu một số dư bằng $0$ thì ký hiệu bằng $0$.
3. Hệ số $a_m$ là tổng của các ký hiệu này.
:::

```go file=examples/T5/funcfield/funcfield.go region=symbol
// Chi returns 1, -1 or 0 if c is a nonzero square, no square, or 0 in F_p.
func Chi(p, c int) int {
    if c = power(p, c, (p-1)/2); c == p-1 {
        return -1
    }
    return c
}

// Symbol returns the quadratic symbol (a/b) for a monic polynomial b.
func Symbol(p int, a, b Poly) int {
    s := 1
    for b.Deg() > 0 {
        a = Rem(p, a, b)
        if len(a) == 0 {
            return 0
        }
        c := a[len(a)-1]
        if b.Deg()%2 == 1 {
            s *= Chi(p, c)
        }
        if (p-1)/2%2 == 1 && a.Deg()%2 == 1 && b.Deg()%2 == 1 {
            s = -s
        }
        a, b = b, Mul(p, a, Poly{inverse(p, c)})
    }
    return s
}
```

```go file=examples/T5/funcfield/funcfield.go region=lfunction
// LFunction returns the coefficients of L(u, g) for a squarefree polynomial g
// of degree n >= 1 over F_p with odd p.
func LFunction(p int, g Poly) []int {
    l := make([]int, max(1, g.Deg()))
    for m := range l {
        Monic(p, m, func(a Poly) { l[m] += Symbol(p, g, a) })
    }
    return l
}

// Monic calls f for each monic polynomial of degree m. The argument is valid
// only during the call.
func Monic(p, m int, f func(Poly)) {
    a := make(Poly, m+1)
    a[m] = 1
    for {
        f(a)
        i := 0
        for i < m && a[i] == p-1 {
            a[i] = 0
            i++
        }
        if i == m {
            return
        }
        a[i]++
    }
}
```

Theo @prop:lpos-zeta, các hệ số từ $n$ trở đi đều bằng $0$, nên tổng là hữu hạn và chính xác. Số bước vào khoảng $q^{n - 1}$. Đối với một đường cong $y^2 = g(x)$ trên một trường lớn, cách này quá chậm. Có những cách nhanh hơn nhiều, và T4 sẽ trở lại với chúng.

::: example ex:lpos-all-cubics (Mọi đa thức bậc ba)
Trên $\mathbb{F}_3$ có $27 - 9 = 18$ đa thức monic bậc $3$ không có nhân tử bình phương, và trên $\mathbb{F}_5$ có $125 - 25 = 100$ đa thức như vậy. Trong mọi trường hợp, $a_2 = q$. Bảng sau cho biết mỗi giá trị $a_1$ xuất hiện bao nhiêu lần.

| $a_1$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| trên $\mathbb{F}_3$ | $0$ | $1$ | $3$ | $3$ | $4$ | $3$ | $3$ | $1$ | $0$ |
| trên $\mathbb{F}_5$ | $5$ | $10$ | $15$ | $10$ | $20$ | $10$ | $15$ | $10$ | $5$ |

Bảng này đối xứng. Nếu $c$ không phải là bình phương và $g$ là đa thức monic bậc $3$ thì $g^*(x) = c^3g(\frac xc)$ cũng là đa thức monic, và $\chi(g^*(x)) = -\chi(g(\frac xc))$. Vậy $a_1$ đổi dấu.

Một đa thức bậc hai $1 + a_1u + qu^2$ có cả hai nghiệm trên đường tròn bán kính $q^{-1/2}$ khi và chỉ khi $a_1^2 \leq 4q$. Điều này có nghĩa là $\lvert a_1 \rvert \leq 3$ với $q = 3$ và $\lvert a_1 \rvert \leq 4$ với $q = 5$. Bảng này đạt tới cả hai cận, và không bao giờ vượt qua chúng.
:::

## Các đa thức Carlitz

Gói chương trình cũng có một hàm tính $C_a(x)$. Một đa thức $\sum g_ix^{q^i}$ là một danh sách các đa thức $g_i$ theo $t$. Để hợp thành, ta chỉ cần quy tắc $(gx^{q^j})^{q^i} = g^{q^i}x^{q^{i + j}}$.

```go file=examples/T5/funcfield/funcfield.go region=carlitz
// Carlitz returns the coefficients of C_a(x) over F_p[t]. The entry i belongs
// to x^(p^i).
func Carlitz(p int, a Poly) []Poly {
    sum := make([]Poly, len(a))
    pow := []Poly{{1}} // C_1(x) = x
    for i, c := range a {
        for j, g := range pow {
            sum[j] = Add(p, sum[j], Mul(p, Poly{c}, g))
        }
        if i < a.Deg() {
            pow = Compose(p, []Poly{{0, 1}, {1}}, pow)
        }
    }
    return sum
}

// Compose returns f(g(x)) for two polynomials in x, x^p, x^(p^2), ...
func Compose(p int, f, g []Poly) []Poly {
    r := make([]Poly, len(f)+len(g)-1)
    for i, a := range f {
        for j, b := range g {
            for range i {
                b = Frobenius(p, b)
            }
            r[i+j] = Add(p, r[i+j], Mul(p, a, b))
        }
    }
    return r
}

// Frobenius returns a^p.
func Frobenius(p int, a Poly) Poly {
    if len(a) == 0 {
        return nil
    }
    r := make(Poly, p*a.Deg()+1)
    for i, c := range a {
        r[p*i] = c
    }
    return r
}
```

Các phép thử kiểm tra luật thuận nghịch cho mọi cặp đa thức bất khả quy monic có bậc không vượt quá $3$ trên $\mathbb{F}_3$ và $\mathbb{F}_5$. Ở đó các ký hiệu được tính theo tiêu chuẩn Euler. Các phép thử cũng kiểm tra $C_{ab}(x) = C_a(C_b(x))$ với mọi đa thức monic $a$ và $b$ có bậc không vượt quá $2$ trên $\mathbb{F}_2$ và $\mathbb{F}_3$. Chúng còn kiểm tra phần 3 của @lem:lpos-carlitz đến bậc $4$. Một phép thử nữa duyệt qua mọi lớp thặng dư modulo $16$ trong dạng $h$ của Terjanian.

::: check chk:lpos-computing
1. Trên $\mathbb{F}_2$, @alg:lpos-reduce cho kết quả gì với $t^{-8} + t^{-6} + t^{-5} + t^{-4}$? Hãy tìm điểm nhảy và số mũ của iđêan sai phân.
2. Hãy tính $\left(\frac{t^2 + t + 2}{t^3 + 2t + 1}\right)$ trên $\mathbb{F}_3$ theo các bước của @alg:lpos-l-function.
3. Dùng bảng trên, hãy tìm số nghiệm lớn nhất và số nghiệm nhỏ nhất của $y^2 = g(x)$ trong $\mathbb{F}_5^2$ khi $g$ là đa thức monic bậc $3$ không có nhân tử bình phương.
:::
