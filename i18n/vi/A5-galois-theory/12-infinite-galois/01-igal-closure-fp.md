---
title: Bao đóng đại số của một trường hữu hạn
source: content/A5-galois-theory/12-infinite-galois/01-igal-closure-fp.md
source_hash: "aaf5638b"
translator: agent
reviewed_by: ""
---

Chương 5 đã dựng một trường $\mathbb{F}_{p^n}$ cho mỗi $n$, và tìm các trường con của nó. Mục này đặt tất cả các trường đó vào một trường duy nhất, là hợp của một tháp. Các tự đẳng cấu của trường này tạo thành nhóm Galois vô hạn đầu tiên của chương.

## Một tháp các trường hữu hạn

Theo @thm:ffld-subfields, $\mathbb{F}_{p^m}$ nằm trong $\mathbb{F}_{p^n}$ khi và chỉ khi $m$ chia hết $n$. Mỗi số trong dãy $1!, 2!, 3!, \dots$ chia hết số tiếp theo, và mọi $d$ chia hết $n!$ khi $n \geq d$. Vậy một xích các trường có $p^{n!}$ phần tử đạt tới mọi bậc.

Đặt $K_1 = \mathbb{F}_p$, và với $n \geq 2$, gọi $K_n$ là một trường phân rã của $x^{p^{n!}} - x$ trên $K_{n-1}$. Mỗi phần tử của $K_{n-1}$ thỏa mãn $a^{p^{(n-1)!}} = a$. Áp dụng điều này $n$ lần, ta được $a^{p^{n!}} = a$, nên $K_{n-1}$ nằm trong tập các nghiệm. Khi đó $K_n$ được sinh trên $\mathbb{F}_p$ bởi các nghiệm, và @thm:ffld-existence nói rằng $K_n$ có đúng $p^{n!}$ phần tử.

Các trường $K_1 \subseteq K_2 \subseteq \cdots$ tạo thành một xích. Hợp $\Omega$ của chúng là một trường: hai phần tử bất kỳ nằm trong một $K_n$ chung, và tổng, tích và thương của chúng được tính ở đó.

::: proposition prop:igal-closure-fp (Bao đóng đại số của một trường hữu hạn) {lean="none: phát biểu nói về hợp của một tháp trường hữu hạn đã chọn, và được để lại cho một lượt sau"}
Đặt $\Omega = \bigcup_n K_n$ như trên.

1. Với mỗi $d \geq 1$, $\Omega$ có đúng một trường con có $p^d$ phần tử, là tập $\{a \in \Omega : a^{p^d} = a\}$. Ta gọi nó là $\mathbb{F}_{p^d}$.
2. Mỗi phần tử của $\Omega$ nằm trong một $\mathbb{F}_{p^d}$ nào đó, và $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^d}$ khi và chỉ khi $m \mid d$.
3. Mỗi đa thức bậc ít nhất 1 với các hệ số trong $\Omega$ có một nghiệm trong $\Omega$.
:::

::: proof
1. Lấy $n \geq d$, để $d \mid n!$. Theo @thm:ffld-subfields, $K_n$ có một trường con có $p^d$ phần tử, cụ thể là tập các nghiệm của $x^{p^d} - x$ trong $K_n$. Mỗi phần tử $a$ của một trường con có $p^d$ phần tử thỏa mãn $a^{p^d} = a$, theo định lý Lagrange trong nhóm các phần tử khả nghịch của nó. Đa thức đó có không quá $p^d$ nghiệm trong $\Omega$, nên mọi trường con của $\Omega$ có $p^d$ phần tử đều là tập nghiệm này.

2. Một phần tử của $\Omega$ nằm trong một $K_n = \mathbb{F}_{p^{n!}}$ nào đó. Nếu $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^d}$ thì $m \mid d$ theo @thm:ffld-subfields. Nếu $m \mid d$ thì mỗi nghiệm của $x^{p^m} - x$ là một nghiệm của $x^{p^d} - x$.

3. Các hệ số của $f$ nằm trong một $K_n$ nào đó. Gọi $g$ là một nhân tử bất khả quy bậc $e$ của $f$ trên $K_n$, và gọi $\alpha$ là một nghiệm của $g$ trong một mở rộng của $K_n$. Khi đó $K_n(\alpha)$ có $p^N$ phần tử với $N = n!\,e$. Vậy nó là một trường phân rã của $x^{p^N} - x$ trên $K_n$, theo lập luận ở trên. Trường con $\mathbb{F}_{p^N}$ của $\Omega$ chứa $K_n$, vì $n! \mid N$, và nó cũng là một trường phân rã như vậy. Theo @thm:splf-uniqueness, có một đẳng cấu $K_n(\alpha) \to \mathbb{F}_{p^N}$ cố định $K_n$. Nó gửi $\alpha$ tới một nghiệm của $g$, và do đó của $f$, trong $\Omega$.
:::

Phần 3 nói rằng $\Omega$ đóng đại số, và mọi phần tử của $\Omega$ đều đại số trên $\mathbb{F}_p$. Một trường như vậy là một [[algebraic-closure|bao đóng đại số]] của $\mathbb{F}_p$, và hai bao đóng đại số bất kỳ đẳng cấu với nhau trên $\mathbb{F}_p$ (@thm:aclo-uniqueness). Ở đây ta đã dựng một bao đóng bằng tay, và từ nay ta viết $\overline{\mathbb{F}}_p$ thay cho $\Omega$. @fig:igal-opening vẽ một phần hữu hạn của dàn các trường con của nó.

Phép đếm cho một cách kiểm tra phần 2. Gọi $N_d$ là số các đa thức monic bất khả quy bậc $d$ trên $\mathbb{F}_p$. Theo @thm:ffld-factor-xq, $x^{p^n} - x$ là tích của các đa thức đó với $d \mid n$. So sánh bậc, ta được
$$ \sum_{d \mid n} d\, N_d = p^n . $$
Với $p = 2$, các số $N_1, \dots, N_6$ là $2, 1, 2, 3, 6, 9$. Với $n = 6$, tổng là $1 \cdot 2 + 2 \cdot 1 + 3 \cdot 2 + 6 \cdot 9 = 64 = 2^6$. Mỗi đa thức bất khả quy bậc $d$ có $d$ nghiệm của nó trong $\mathbb{F}_{p^d}$ và không nằm trong trường nào nhỏ hơn. Hàm `CountIrreducible` tính $N_d$ bằng phép nghịch đảo Möbius, và phép kiểm thử so sánh nó với một phép đếm trực tiếp.

```go file=examples/A5/profinite/profinite.go region=count
// Mobius returns the Mobius function of n >= 1.
func Mobius(n int) int {
    mu := 1
    for l := 2; l*l <= n; l++ {
        if n%l == 0 {
            n /= l
            if n%l == 0 {
                return 0
            }
            mu = -mu
        }
    }
    if n > 1 {
        mu = -mu
    }
    return mu
}

func ipow(b, e int) int {
    r := 1
    for ; e > 0; e-- {
        r *= b
    }
    return r
}

// CountIrreducible returns the number of monic irreducible polynomials of
// degree n over F_p, (1/n) sum over d | n of mu(d) p^(n/d).
func CountIrreducible(p, n int) int {
    s := 0
    for d := 1; d <= n; d++ {
        if n%d == 0 {
            s += Mobius(d) * ipow(p, n/d)
        }
    }
    return s / n
}

// BruteIrreducible counts the monic irreducible polynomials of degree n over
// F_p by striking out every product of two monic polynomials of lower degree.
// A monic polynomial of degree d is coded as the integer p^d + sum c_i p^i.
func BruteIrreducible(p, n int) int {
    reducible := map[int]bool{}
    for d := 1; 2*d <= n; d++ {
        for f := ipow(p, d); f < 2*ipow(p, d) && f < ipow(p, d+1); f++ {
            for g := ipow(p, n-d); g < ipow(p, n-d+1); g++ {
                if g/ipow(p, n-d) != 1 {
                    continue
                }
                reducible[code(mul(poly(f, p), poly(g, p), p), p)] = true
            }
        }
    }
    return ipow(p, n) - len(reducible)
}

// poly decodes an integer into its coefficients, the constant term first.
func poly(c, p int) []int {
    var f []int
    for ; c > 0; c /= p {
        f = append(f, c%p)
    }
    return f
}

func code(f []int, p int) int {
    c := 0
    for i := len(f) - 1; i >= 0; i-- {
        c = c*p + f[i]
    }
    return c
}
```

## Các tự đẳng cấu như những họ tương thích

Đặt $G = \operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$. Ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ là một tự đẳng cấu của $\overline{\mathbb{F}}_p$. Nó là đơn ánh, và nó ánh xạ mỗi $\mathbb{F}_{p^n}$ lên chính nó theo @thm:ffld-galois-cyclic, nên nó là toàn ánh. Mỗi $\sigma \in G$ ánh xạ các nghiệm của $x^{p^n} - x$ tới các nghiệm, nên nó ánh xạ $\mathbb{F}_{p^n}$ lên chính nó. Theo @thm:ffld-galois-cyclic, thu hẹp của $\sigma$ trên $\mathbb{F}_{p^n}$ là $\operatorname{Fr}^{a}$ với đúng một $a \in \mathbb{Z}/n$. Ta gọi số đó là $a_n(\sigma)$.

::: definition def:igal-zhat (Số nguyên profinite)
Một họ tương thích là một dãy $(a_n)_{n \geq 1}$ với $a_n \in \mathbb{Z}/n$ và $a_n \equiv a_m \pmod m$ mỗi khi $m \mid n$. Các **số nguyên profinite** $\widehat{\mathbb{Z}}$ là các họ tương thích, được cộng và nhân theo từng tầng.
:::

::: lean def:igal-zhat
:::

Số nguyên $k$ cho họ $(k \bmod n)_n$, và các số nguyên khác nhau cho các họ khác nhau, nên $\mathbb{Z} \subseteq \widehat{\mathbb{Z}}$. @sec:igal-limits chỉ ra rằng $\widehat{\mathbb{Z}}$ có nhiều phần tử hơn thế rất nhiều.

::: theorem thm:igal-galois-fp (Nhóm Galois của bao đóng đại số của một trường hữu hạn) {lean="none: Mathlib không có đẳng cấu từ nhóm Galois của bao đóng đại số của một trường hữu hạn sang các số nguyên profinite"}
Ánh xạ $\sigma \mapsto (a_n(\sigma))_{n \geq 1}$ là một đẳng cấu nhóm
$$ \operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \to \widehat{\mathbb{Z}} , $$
với phép cộng ở vế phải. Nó gửi $\operatorname{Fr}^k$ tới họ của số nguyên $k$.
:::

::: proof
Tính tương thích: cho $m \mid n$, khi đó $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n}$. Trên $\mathbb{F}_{p^m}$, ánh xạ $\operatorname{Fr}^m$ là ánh xạ đồng nhất, nên thu hẹp của $\operatorname{Fr}^{a_n}$ là $\operatorname{Fr}^{a_n \bmod m}$. Do đó $a_m = a_n \bmod m$.

Đồng cấu: trên $\mathbb{F}_{p^n}$, $\sigma\tau$ là $\operatorname{Fr}^{a_n(\sigma)}\operatorname{Fr}^{a_n(\tau)} = \operatorname{Fr}^{a_n(\sigma) + a_n(\tau)}$. Đơn ánh: nếu mọi $a_n(\sigma)$ bằng 0 thì $\sigma$ cố định mọi $\mathbb{F}_{p^n}$, và các trường này phủ $\overline{\mathbb{F}}_p$.

Toàn ánh: cho $(a_n)$ là một họ tương thích. Với $x \in \mathbb{F}_{p^n}$, đặt $\sigma(x) = \operatorname{Fr}^{a_n}(x)$. Nếu cũng có $x \in \mathbb{F}_{p^{n'}}$ thì cả hai giá trị đều bằng $\operatorname{Fr}^{a_{nn'}}(x)$, vì $a_{nn'} \equiv a_n \pmod n$ và $\operatorname{Fr}^n$ cố định $\mathbb{F}_{p^n}$. Vậy $\sigma$ được định nghĩa tốt. Hai phần tử bất kỳ nằm trong một $\mathbb{F}_{p^n}$ chung, trên đó $\sigma$ là một tự đẳng cấu trường. Vậy $\sigma$ là một đồng cấu, và họ $(-a_n)$ cho nghịch đảo của nó.

Cuối cùng, $\operatorname{Fr}^k$ là $\operatorname{Fr}^{k \bmod n}$ trên $\mathbb{F}_{p^n}$.
:::

Vậy $\operatorname{Aut}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \cong \widehat{\mathbb{Z}}$, với Frobenius là họ $(1, 1, 1, \dots)$. Trong Chương 5, mọi tự đẳng cấu của $\mathbb{F}_{p^n}$ đều là một lũy thừa của Frobenius. Trên toàn bộ tháp, điều này không còn đúng.

```go file=examples/A5/profinite/profinite.go region=compat
// A Family gives one residue a(n) in 0..n-1 for each level n >= 1.
type Family func(n int) int

// Compatible reports whether a(n) = a(m) mod m for all m | n <= N, the
// condition for the levels 1..N of a family to come from the inverse limit.
func Compatible(a Family, N int) bool {
    for n := 1; n <= N; n++ {
        for m := 1; m <= n; m++ {
            if n%m == 0 && Mod(a(n), m) != a(m) {
                return false
            }
        }
    }
    return true
}

// Power returns the family of the integer k, the residues k mod n. It is the
// family of the k-th power of the Frobenius in the Galois group of the
// algebraic closure of F_p.
func Power(k int) Family {
    return func(n int) int { return Mod(k, n) }
}

// TwoPart splits n = 2^e m with m odd, and returns 2^e and m.
func TwoPart(n int) (int, int) {
    t := 1
    for n%2 == 0 {
        n /= 2
        t *= 2
    }
    return t, n
}

// CRT returns the x in 0..m1*m2-1 with x = r1 mod m1 and x = r2 mod m2,
// for coprime m1 and m2.
func CRT(r1, m1, r2, m2 int) int {
    for x := Mod(r1, m1); x < m1*m2; x += m1 {
        if Mod(x, m2) == Mod(r2, m2) {
            return x
        }
    }
    panic("profinite: moduli not coprime")
}

// Odd is the family e with e(n) = 0 modulo the 2-part of n and e(n) = 1
// modulo the odd part. It is compatible, and it is not the family of any
// integer k: k would be divisible by every power of 2 and also 1 mod 3.
func Odd(n int) int {
    t, m := TwoPart(n)
    return CRT(0, t, 1, m)
}
```

::: example ex:igal-not-power (Một tự đẳng cấu không phải là lũy thừa của Frobenius)
Viết $n = 2^j m$ với $m$ lẻ. Theo định lý phần dư Trung Hoa (@cor:rcrt-f1), có đúng một $e_n \in \mathbb{Z}/n$ với
$$ e_n \equiv 0 \pmod{2^j}, \qquad e_n \equiv 1 \pmod m . $$
Với $n = 1, \dots, 12$, các giá trị là $0, 0, 1, 0, 1, 4, 1, 0, 1, 6, 1, 4$. Chẳng hạn $e_{12} = 4$, vì $4 \equiv 0 \pmod 4$ và $4 \equiv 1 \pmod 3$.

Họ này tương thích. Nếu $m' \mid n$ thì phần lũy thừa của 2 trong $m'$ chia hết $2^j$ và phần lẻ của nó chia hết $m$, nên $e_n$ rút gọn thành $e_{m'}$. Chẳng hạn $e_{12} = 4$ rút gọn thành $e_6 = 4$, $e_4 = 0$ và $e_3 = 1$.

Nó không phải là họ của một số nguyên $k$ nào. Một số $k$ như vậy sẽ chia hết cho $2^j$ với mọi $j$, nên $k = 0$, và đồng thời $k \equiv 1 \pmod 3$. Gọi $\sigma_e$ là tự đẳng cấu có họ $e$ (@thm:igal-galois-fp). Nó là ánh xạ đồng nhất trên mỗi $\mathbb{F}_{p^{2^j}}$, và nó là $\operatorname{Fr}$ trên mỗi $\mathbb{F}_{p^m}$ với $m$ lẻ.
:::

Trên hữu hạn tầng, $\sigma_e$ quả thật trùng với một lũy thừa của Frobenius. Số mũ $k$ phải thỏa mãn $k \equiv e_n \pmod n$ tại mỗi tầng $n$ đã chọn, và định lý phần dư Trung Hoa tìm ra một số như vậy. Trên các tầng 4 và 3, số $k$ nhỏ nhất như vậy là 4. Trên các tầng 4, 3 và 5, nó là 16, và trên 16, 9, 5 và 7, nó là 4096. Trên mọi tầng từ 1 đến 15 cùng lúc, nó là 135136, duy nhất modulo bội chung nhỏ nhất 360360 của chúng. Mỗi lũy thừa mới của 2 buộc $k$ phải lớn lên, nên không có một $k$ duy nhất nào dùng được cho mọi tầng (@fig:igal-match).

::: figure fig:igal-match {fig=a5-igal-match width=0.95}
Các số nguyên $k$ từ 0 đến 80 trùng với họ $e$ của @ex:igal-not-power tại một tầng: $k \equiv 0 \pmod 4$, $k \equiv 1 \pmod 3$ và $k \equiv 1 \pmod 5$. Các lũy thừa $\operatorname{Fr}^k$ trùng với $\sigma_e$ trên $\mathbb{F}_{p^4}$, $\mathbb{F}_{p^3}$ và $\mathbb{F}_{p^5}$ cùng lúc là các lũy thừa với $k = 16$ và $k = 16 + 60 = 76$, và cứ thế tiếp tục.
:::

```go file=examples/A5/profinite/profinite.go region=match
// Match returns the least k >= 0 with k = a(n) mod n for each n in levels,
// and the lcm L of the levels: the integers that agree with a on the levels
// are the k + jL. A power of the Frobenius agrees with a on any finite set
// of levels, and this is why the powers are dense.
func Match(a Family, levels []int) (int, int) {
    k, L := 0, 1
    for _, n := range levels {
        g := Gcd(L, n)
        l := L / g * n
        x := k
        for Mod(x, n) != a(n) {
            x += L
            if x >= l {
                panic("profinite: levels not compatible")
            }
        }
        k, L = x, l
    }
    return k, L
}
```

::: check chk:igal-closure-fp
1. Trường nào trong các trường $\mathbb{F}_{p^4}$, $\mathbb{F}_{p^6}$ và $\mathbb{F}_{p^{9}}$ nằm trong $\mathbb{F}_{p^{12}}$? Trường con nào của $\overline{\mathbb{F}}_p$ là trường con nhỏ nhất chứa cả $\mathbb{F}_{p^4}$ lẫn $\mathbb{F}_{p^6}$?
2. Tìm $e_{20}$ và $e_{24}$ cho họ $e$ của @ex:igal-not-power, và kiểm tra rằng cả hai đều rút gọn thành $e_4$.
3. Họ của $\operatorname{Fr}^{-1}$ là gì? Cho các số hạng của nó với $n = 1, \dots, 6$.
:::
