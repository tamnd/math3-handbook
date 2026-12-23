---
title: "Phân tích nhân tử bằng máy tính"
source: content/T5-local-fields/03-hensels-lemma/08-lhen-computing.md
source_hash: "f5a60f86"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:lhen-factorization xác định một chữ số trong mỗi bước. Máy tính có thể nhân đôi số chữ số trong mỗi bước, nếu nó nâng cả hệ thức $ag + bh = 1$.

::: algorithm alg:lhen-lift (Nâng một phép phân tích với độ chính xác nhân đôi)
Đầu vào: $f \in \mathbb{Z}[x]$, một số nguyên tố $p$, các đa thức $g, h$ nguyên tố cùng nhau modulo $p$ với $g$ có hệ số cao nhất 1, $f \equiv gh \pmod p$ và $\deg h \leq \deg f - \deg g$, và $n \geq 1$. Đầu ra: các đa thức nâng $g, h$ của @thm:lhen-factorization modulo $p^n$.

1. Tìm $a, b$ với $ag + bh \equiv 1 \pmod p$ bằng thuật toán Euclid. Đặt $c = p$.
2. Nếu $p^n$ là ước của $c$, chuyển tới bước 4. Nếu không, tính modulo $c^2$: đặt $r = f - gh$ và chia $br = sg + u$ với $\deg u < \deg g$. Thay $g$ bằng $g + u$ và $h$ bằng $h + ar + sh$.
3. Với $g, h$ mới, đặt $\varepsilon = ag + bh - 1$ và chia $b\varepsilon = sg + u$. Thay $b$ bằng $b - u$ và $a$ bằng $a - a\varepsilon - sh$. Thay $c$ bằng $c^2$ và trở lại bước 2.
4. Trả về $g, h$ modulo $p^n$.

```go file=examples/T5/hensel/hensel.go region=lift
// Lift takes f = g h modulo the prime p with g monic and g, h coprime, and
// returns the lifted factors modulo p^n.
func Lift(f, g, h Poly, p int64, n int) (Poly, Poly) {
    q := big.NewInt(p)
    _, a, b := GCD(g, h, q) // a g + b h = 1 modulo p
    for e := 1; e < n; e *= 2 {
        q = new(big.Int).Mul(q, q)
        r := f.Add(g.Mul(h), -1)
        s, u := b.Mul(r).DivMod(g, q)
        g, h = g.Add(u, 1).Mod(q), h.Add(a.Mul(r), 1).Add(s.Mul(h), 1).Mod(q)
        d := a.Mul(g).Add(b.Mul(h), 1).Add(New(1), -1)
        s, u = b.Mul(d).DivMod(g, q)
        a, b = a.Add(a.Mul(d), -1).Add(s.Mul(h), -1).Mod(q), b.Add(u, -1).Mod(q)
    }
    q = new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
    return g.Mod(q), h.Mod(q)
}
```
:::

Vì sao bước 2 đúng modulo $c^2$? Đa thức $r$ chia hết cho $c$, và $u$ và $s$ cũng vậy, vì $g$ có hệ số cao nhất 1. Theo @eq:lhen-step, tích mới là
$$ (g + u)(h + ar + sh) = gh + (ag + bh)r + u(ar + sh) \equiv gh + r = f \pmod{c^2} . $$
Trong bước 3, hệ thức mới là
$$ (a - a\varepsilon - sh)g + (b - u)h = (1 + \varepsilon) - \varepsilon(ag + bh) = 1 - \varepsilon^2 \equiv 1 \pmod{c^2} . $$ {#eq:lhen-bezout-step}
Ở đây ta đã dùng $sg + u = b\varepsilon$. Vậy để có $n$ chữ số, ta cần khoảng $\log_2 n$ bước.

## Từ các số nguyên p-adic tới các số nguyên

Cho $f \in \mathbb{Z}[x]$ có hệ số cao nhất 1 và không có nhân tử bội. Ta muốn tìm các nhân tử của nó trên $\mathbb{Z}$. Theo bổ đề Gauss (@thm:pring-gauss-lemma), đó là các nhân tử có hệ số cao nhất 1 trên $\mathbb{Q}$. Chọn một số nguyên tố $p$ sao cho $\bar f \in \mathbb{F}_p[x]$ không có nhân tử bội, phân tích $\bar f$, rồi nâng. Mọi số nguyên tố không chia hết biệt thức của $f$ đều dùng được. Ta được
$$ f = g_1g_2 \cdots g_r \qquad \text{trong } \mathbb{Z}_p[x] , $$ {#eq:lhen-local-factors}
trong đó mỗi $g_i$ bất khả quy. Do tính phân tích duy nhất trong $\mathbb{Q}_p[x]$, mỗi nhân tử có hệ số cao nhất 1 trên $\mathbb{Z}$ là tích của một số $g_i$. Ta biết các $g_i$ modulo $p^n$. Khi nào điều này đủ để biết một hệ số nguyên?

::: lemma lem:lhen-coefficient-bound (Độ lớn các hệ số của một nhân tử) {lean="none: chứng minh cần các chặn cho nghiệm của một đa thức, mà thư viện này chưa phát biểu"}
Cho $f(x) = x^d + a_{d - 1}x^{d - 1} + \dots + a_0 \in \mathbb{Z}[x]$ và $M = \max \lvert a_i \rvert$. Khi đó mọi hệ số của mọi nhân tử có hệ số cao nhất 1 của $f$ trên $\mathbb{Z}$ có giá trị tuyệt đối nhỏ hơn $(M + 2)^d$, nếu nhân tử đó có bậc ít nhất là $1$.
:::

::: proof
Lấy $z \in \mathbb{C}$ là một nghiệm của $f$. Khi đó $\lvert z \rvert < M + 1$. Thật vậy, điều này đúng khi $\lvert z \rvert \leq 1$ và $M \geq 1$, và khi $M = 0$ thì nghiệm duy nhất là $0$. Nếu $\lvert z \rvert > 1$ thì
$$ \lvert z \rvert^d \leq M(1 + \lvert z \rvert + \dots + \lvert z \rvert^{d - 1}) = M\,\frac{\lvert z \rvert^d - 1}{\lvert z \rvert - 1} < \frac{M\lvert z \rvert^d}{\lvert z \rvert - 1} , $$
nên $\lvert z \rvert - 1 < M$. Một nhân tử $\prod_{i = 1}^m(x - z_i)$ với hệ số cao nhất 1 có các hệ số $\pm s_j$, trong đó $s_j$ là các đa thức đối xứng sơ cấp của các $z_i$. Ta có $\lvert s_j \rvert \leq \binom mj(M + 1)^j$. Tổng của các số này theo $j$ là $(M + 2)^m$, và với $m \geq 1$, tổng này có nhiều hơn một số hạng dương.
:::

Nếu $p^n > 2(M + 2)^d$ thì một hệ số nguyên là đại diện duy nhất của lớp của nó giữa $-p^n/2$ và $p^n/2$. Vậy ta thử các tích của các nhân tử đã nâng, trước hết là các tích gồm một nhân tử, rồi hai nhân tử, và cứ tiếp tục như thế. Ta đưa mỗi tích về khoảng này và kiểm tra xem nó có phải là ước của $f$ trên $\mathbb{Z}$ hay không.

::: algorithm alg:lhen-factor (Các nhân tử trên $\mathbb{Z}$)
Đầu vào: một đa thức $f \in \mathbb{Z}[x]$ có hệ số cao nhất 1 mà rút gọn modulo $p$ không có nhân tử bội, và các nhân tử modulo $q = p^n > 2(M + 2)^d$ được nâng từ các nhân tử bất khả quy của nó modulo $p$. Đầu ra: các nhân tử bất khả quy của $f$ trên $\mathbb{Z}$.

```go file=examples/T5/hensel/hensel.go region=recombine
// Recombine returns the irreducible monic factors over Z of the monic f. The
// list fs holds its factors modulo q, and q is larger than twice each
// coefficient of a factor over Z.
func Recombine(f Poly, fs []Poly, q *big.Int) (out []Poly) {
    for size := 1; 2*size <= len(fs); {
        g, rest := pick(f, fs, size, New(1), nil, q)
        if g == nil {
            size++
            continue
        }
        out, fs = append(out, g), rest
        f, _ = f.DivMod(g, nil)
    }
    return append(out, f)
}

// pick looks for size factors from fs whose product with g divides f over Z.
func pick(f Poly, fs []Poly, size int, g Poly, skipped []Poly, q *big.Int) (Poly, []Poly) {
    if size == 0 {
        g = g.Centered(q)
        if _, r := f.DivMod(g, nil); len(r) > 0 {
            return nil, nil
        }
        return g, append(append([]Poly{}, skipped...), fs...)
    }
    for i := 0; i+size <= len(fs); i++ {
        left := append(append([]Poly{}, skipped...), fs[:i]...)
        if d, rest := pick(f, fs[i+1:], size-1, g.Mul(fs[i]).Mod(q), left, q); d != nil {
            return d, rest
        }
    }
    return nil, nil
}
```
:::

::: example ex:lhen-recombine (Ba nhân tử modulo 5, hai nhân tử trên $\mathbb{Z}$)
Xét $f(x) = x^6 - x^5 + 2x^4 + x^2 - x + 2$. Modulo $5$, nó là tích của $x^2 + 2$, $x^2 + 3$ và $x^2 - x + 2$, và cả ba đều bất khả quy. Ở đây $M = 2$ và $2 \cdot 4^6 = 8192$, nên ta nâng tới $5^6 = 15625$ và được
$$ x^2 - 1068 , \qquad x^2 + 1068 , \qquad x^2 - x + 2 . $$
Hai đa thức đầu không phải là ước của $f$, vì $1068$ không chia hết hạng tử tự do $2$. Đa thức thứ ba là ước của $f$. Đối với phần còn lại $x^4 + 1$, ta đã thử hai nhân tử kia, nên $x^4 + 1$ bất khả quy trên $\mathbb{Z}$, và $f(x) = (x^4 + 1)(x^2 - x + 2)$. Số $1068$ là một căn bậc hai của $-1$ modulo $5^6$ (@fig:lhen-recombine).
:::

::: figure fig:lhen-recombine {fig=t5-lhen-recombine width=0.95}
Các nhân tử của $x^6 - x^5 + 2x^4 + x^2 - x + 2$. Trên: các nhân tử bất khả quy modulo $5$. Giữa: các nhân tử được nâng modulo $5^6$, với các hệ số có độ lớn nhỏ nhất. Dưới: các nhân tử bất khả quy trên $\mathbb{Z}$, mỗi nhân tử là một tích của các nhân tử đã nâng.
:::

Số tích phải kiểm tra có thể tăng như $2^r$. Đa thức $x^4 + 1$ bất khả quy trên $\mathbb{Z}$, nhưng nó có ít nhất hai nhân tử modulo mọi số nguyên tố (@exr:lhen-quartic-every-prime). Với mỗi $s \geq 2$, có các đa thức bất khả quy bậc $2^s$ mà các nhân tử modulo mọi số nguyên tố có bậc không vượt quá $2$. Một ví dụ là đa thức tối tiểu của tổng các căn bậc hai của $s$ số nguyên tố khác nhau. Với các đa thức này, việc tìm kiếm rất chậm. Phương pháp của Lenstra, Lenstra và Lovász tìm ra các tích đúng trong thời gian đa thức nhờ các vectơ ngắn của một dàn [@lenstralenstralovasz1982].

::: pitfall pit:lhen-precision (Đủ chữ số cho một chứng minh)
Một tích là ước của $f$ trên $\mathbb{Z}$ thì là một nhân tử, với độ chính xác bất kỳ. Nhưng khẳng định rằng $f$ bất khả quy thì dựa vào cận trên. Nếu dùng $5^1$ thay cho $5^6$, ứng viên cho một nhân tử $x^2 - 6$ sẽ là $x^2 - 1$, và ta sẽ bỏ sót một nhân tử đúng.
:::

::: check chk:lhen-computing
1. @alg:lhen-lift cần bao nhiêu bước khi $n = 1000$? Chứng minh của @thm:lhen-factorization với $c = p$ cần bao nhiêu bước?
2. Một đa thức bậc $5$ có hệ số cao nhất 1 trên $\mathbb{Z}$ là tích của các nhân tử bất khả quy bậc $2$ và $3$ modulo $3$, và là tích của các nhân tử bất khả quy bậc $1$ và $4$ modulo $7$. Cả hai rút gọn đều không có nhân tử bội. Từ đó suy ra điều gì trên $\mathbb{Z}$?
3. Tìm các nhân tử của $x^4 + 4$ modulo $5$, và ghép chúng thành các nhân tử trên $\mathbb{Z}$.
:::
