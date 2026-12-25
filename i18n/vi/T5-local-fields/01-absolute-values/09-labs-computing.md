---
title: "Tính toán tại nhiều chỗ"
source: content/T5-local-fields/01-absolute-values/09-labs-computing.md
source_hash: "1ac7393e"
translator: agent
reviewed_by: ""
---

## Một số gần các số cho trước

Chứng minh của @thm:labs-weak-approximation là một thuật toán, nhưng nó cho các phân số dài. Với $\mathbb{Q}$, phương pháp của @ex:labs-2657 tốt hơn. Cho trước các số nguyên tố khác nhau $p_i$, các số hữu tỉ $a_i$, các số nguyên $k_i \geq 1$, một số hữu tỉ $a$ và $\varepsilon > 0$. Ta muốn tìm $x \in \mathbb{Q}$ với
$$ \lvert x - a_i \rvert_{p_i} \leq p_i^{-k_i} \quad \text{với mọi } i , \qquad \lvert x - a \rvert_\infty \leq \varepsilon . $$ {#eq:labs-task}

1. *Khử các mẫu số.* Gọi $d$ là tích của các lũy thừa của các $p_i$ trong mẫu số của các $a_i$. Khi đó $da_i$ nguyên tại $p_i$. Ta tìm $y = dx$ với $\lvert y - da_i \rvert_{p_i} \leq p_i^{-e_i}$, trong đó $e_i = k_i + v_{p_i}(d)$.
2. *Giải các đồng dư thức.* Đặt $M = \prod_i p_i^{e_i}$. Định lý phần dư Trung Hoa cho $n$ với $n \equiv da_i \pmod{p_i^{e_i}}$ với mọi $i$.
3. *Chọn một mẫu số.* Đặt $e = 1 + jM$ với một số nguyên $j \geq \frac{1}{2\varepsilon d}$. Nếu $l \equiv n \pmod M$ thì $y = \frac le$ thỏa mãn mọi điều kiện tại các số nguyên tố, vì $e \equiv 1 \pmod M$.
4. *Tới gần $a$.* Hai phân số liên tiếp loại này cách nhau $\frac Me < 2\varepsilon d$. Phân số gần $da$ nhất cách $da$ không quá $\varepsilon d$, và $x = \frac yd$ cách $a$ không quá $\varepsilon$.

::: algorithm alg:labs-approximate (Xấp xỉ tại nhiều chỗ của $\mathbb{Q}$)
Đầu vào: các điều kiện $(p_i, a_i, k_i)$ với các số nguyên tố khác nhau $p_i$ và $k_i \geq 1$, một số $a$ cần xấp xỉ và $\varepsilon > 0$. Đầu ra: một số hữu tỉ $x$ thỏa mãn @eq:labs-task.

```go file=examples/T5/places/places.go region=approximate
// Cond asks for |x - A|_P <= P^-K with a prime P and K >= 1.
type Cond struct {
    P int64
    A *big.Rat
    K int
}

// Approximate returns a rational number x that satisfies all conditions, for
// different primes, and |x - a| <= eps on the real line, for eps > 0.
func Approximate(conds []Cond, a, eps *big.Rat) *big.Rat {
    d := big.NewInt(1) // d times each c.A has no c.P in the denominator
    for _, c := range conds {
        d.Mul(d, pow(c.P, order(c.A.Denom(), c.P)))
    }
    dr := new(big.Rat).SetInt(d)
    n, m := big.NewInt(0), big.NewInt(1) // d*x = n mod m is the congruence so far
    for _, c := range conds {
        q := pow(c.P, c.K+order(d, c.P))
        y := new(big.Rat).Mul(dr, c.A)
        u := new(big.Int).Sub(new(big.Int).Mul(y.Num(), inverse(y.Denom(), q)), n)
        u.Mod(u.Mul(u, inverse(m, q)), q)
        n.Add(n, u.Mul(u, m))
        m.Mul(m, q)
    }
    // the fractions l/e with l = n mod m have the distance m/e <= 2*eps*d
    half := new(big.Rat).Quo(big.NewRat(1, 2), new(big.Rat).Mul(eps, dr))
    e := ceil(half)
    e.Add(e.Mul(e, m), big.NewInt(1)) // e = 1 mod m
    w := new(big.Rat).Mul(new(big.Rat).Mul(a, dr), new(big.Rat).SetInt(e))
    w.Quo(w.Sub(w, new(big.Rat).SetInt(n)), new(big.Rat).SetInt(m))
    l := nearest(w)
    l.Add(l.Mul(l, m), n)
    return new(big.Rat).SetFrac(l, e.Mul(e, d))
}
```
:::

Hàm `order` trả về số mũ của một số nguyên tố trong một số nguyên, `inverse` trả về một nghịch đảo modulo $q$, và `nearest` trả về số nguyên gần nhất.

::: example ex:labs-approximate (Một mẫu số nhỏ hơn)
Với các điều kiện trong @eq:labs-three-wishes, ta có $d = 1$, $M = 72$, $n = 65$ và $\varepsilon = \frac{1}{100}$. Vậy $j = 50$ và $e = 1 + 50 \cdot 72 = 3601$. Ta cần $l \equiv 65 \pmod{72}$ gần $1800.5$, và $l = 65 + 24 \cdot 72 = 1793$. Kết quả là $\frac{1793}{3601} = 0.4979\dots$, và mẫu số của nó nhỏ hơn số $5329$ của @ex:labs-2657.
:::

Mẫu số xấp xỉ $\frac{M}{2\varepsilon}$. Vậy để có thêm một chữ số chính xác, kết quả phải dài thêm một chữ số.

## Các cấp của một hàm

Với $\frac gh \in \mathbb{F}_p(t)$, ta chia $g$ và $h$ cho mọi đa thức bậc $1$ có hệ số cao nhất 1, rồi cho các đa thức bậc $2$, và cứ tiếp tục như vậy, mỗi phép chia được lặp lại nhiều lần nhất có thể. Một đa thức $q$ là ước của phần còn lại thì bất khả quy, vì mọi nhân tử bậc nhỏ hơn đã được tách ra. Khi $2d$ lớn hơn bậc của phần còn lại, phần còn lại là hằng số hoặc bất khả quy.

::: algorithm alg:labs-orders (Các cấp của một hàm hữu tỉ)
Đầu vào: các đa thức khác không $g, h$ trên $\mathbb{F}_p$. Đầu ra: các chỗ mà tại đó $\frac gh$ có cấp khác $0$, cùng với bậc của chúng và các cấp. Ta phân tích $g$ và $h$ bằng chương trình dưới đây. Cấp tại $P$ là số mũ trong $g$ trừ số mũ trong $h$, và cấp tại $\infty$ là $\deg h - \deg g$.

```go file=examples/T5/places/places.go region=orders
// Place is a place of F_p(t) with the order of a function there. The place at
// infinity has P = nil and the degree 1.
type Place struct {
    P        Poly
    Deg, Ord int
}

// Factor returns the monic irreducible factors of g != 0 with their exponents.
func Factor(g Poly, p int) []Place {
    var places []Place
    for d := 1; 2*d < len(g); d++ { // while 2d <= deg g
        for k := 0; ; k++ {
            q := monic(d, k, p)
            if q == nil {
                break
            }
            n := 0
            for quo, r := divmod(g, q, p); len(r) == 0; quo, r = divmod(g, q, p) {
                g, n = quo, n+1
            }
            if n > 0 {
                places = append(places, Place{q, d, n})
            }
        }
    }
    if len(g) > 1 { // no factor of degree <= deg(g)/2 is left
        c := inverseMod(g[len(g)-1], p)
        places = append(places, Place{Mul(g, Poly{c}, p), len(g) - 1, 1})
    }
    return places
}
```
:::

Hàm `monic` liệt kê các đa thức bậc $d$ có hệ số cao nhất 1, và `divmod` thực hiện phép chia có dư. Thời gian tăng như $p^{n/2}$ với bậc $n$, nên đây là một phương pháp cho các ví dụ nhỏ. Phép thử kiểm tra công thức tích với $200$ hàm ngẫu nhiên trên $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ và $\mathbb{F}_7$.

::: check chk:labs-computing
1. Vì sao bước thứ ba không đúng nữa nếu $e$ chỉ nguyên tố cùng nhau với $M$ mà không bằng $1$ modulo $M$?
2. Dùng bốn bước cho $\lvert x - 1 \rvert_3 \leq \frac13$ và $\lvert x - 10 \rvert_\infty \leq \frac12$.
3. Vì sao @alg:labs-orders không kiểm tra xem đa thức $q$ có bất khả quy hay không?
:::
