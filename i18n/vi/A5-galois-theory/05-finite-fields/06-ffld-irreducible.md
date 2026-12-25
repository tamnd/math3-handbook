---
title: Các đa thức bất khả quy
source: content/A5-galois-theory/05-finite-fields/06-ffld-irreducible.md
source_hash: "6f8b01c5"
translator: agent
reviewed_by: ""
---

A4 đã chứng minh rằng $x^{p^n} - x$ là tích của các đa thức bất khả quy monic trên $\mathbb{F}_p$ có bậc chia hết $n$ (@prop:irrt-frobenius-product), và đã đếm chúng. Khi đã có trường $\mathbb{F}_{p^n}$ trong tay, công thức tích này chỉ cần vài dòng. Cùng ý tưởng đó cho một phép thử nhanh tính bất khả quy.

## Các nhân tử của x^(p^n) − x

::: theorem thm:ffld-factor-xq (Phân tích của x^(p^n) − x)
Cho $p$ là một số nguyên tố và $n \geq 1$. Trong $\mathbb{F}_p[x]$,
$$ x^{p^n} - x = \prod g , $$
trong đó $g$ chạy qua các đa thức bất khả quy monic trên $\mathbb{F}_p$ có bậc chia hết $n$, mỗi đa thức lấy một lần.
:::

::: proof
Theo @prop:ffld-roots-xq, $x^{p^n} - x$ là tích của $x - a$ trên $a \in \mathbb{F}_{p^n}$. Nhóm các nhân tử theo đa thức tối tiểu của $a$ trên $\mathbb{F}_p$. Theo @prop:ffld-conjugates, mỗi nhóm là một $g$ bất khả quy monic có bậc chia hết $n$, và các nhóm rời nhau. Vậy $x^{p^n} - x$ là một tích của các $g$ như vậy, đôi một phân biệt.

Ngược lại, cho $g$ bất khả quy monic bậc $d$ chia hết $n$. Khi đó $\mathbb{F}_p[x]/(g)$ là một trường có $p^d$ phần tử. Lớp của $x$ thỏa $x^{p^d} = x$ ở đó, nên $g$ chia hết $x^{p^d} - x$. Và $x^{p^d} - x$ chia hết $x^{p^n} - x$, như trong chứng minh của @thm:ffld-subfields. Vậy $g$ có mặt trong tích.
:::

::: lean thm:ffld-factor-xq
:::

So sánh bậc cho công thức Gauss $\sum_{d \mid n} d\,N_p(d) = p^n$ của @thm:irrt-count, trong đó $N_p(d)$ là số các đa thức bất khả quy monic bậc $d$. Nghịch đảo Möbius giải nó:
$$ N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d)\, p^{n/d} . $$
Ở đây $\mu$ là hàm Möbius: $\mu(d) = 0$ khi $d$ có một ước chính phương khác 1, và $\mu(d) = (-1)^k$ khi $d$ là tích của $k$ số nguyên tố phân biệt. Với $p = 2$ và $n = 10$, các ước có $\mu(d) \neq 0$ là 1, 2, 5 và 10, nên $N_2(10) = (2^{10} - 2^5 - 2^2 + 2)/10 = 99$. Với $p = 3$ và $n = 5$, $N_3(5) = (3^5 - 3)/5 = 48$. Số hạng chính $p^n/n$ chiếm ưu thế, và @fig:ffld-irreducible-count cho thấy các số hạng khác mờ đi nhanh đến mức nào.

::: figure fig:ffld-irreducible-count {fig=a5-ffld-irreducible-count width=0.95}
Số $N_2(n)$ các đa thức bất khả quy monic bậc $n$ trên $\mathbb{F}_2$, với $n = 1, \dots, 20$. Trái: $\log_2 N_2(n)$ dưới dạng các chấm, so với đường cong $\log_2(2^n/n)$. Phải: tỉ số $nN_2(n)/2^n$, bằng $1/2$ tại $n = 2$ và dần tới 1. Chẳng hạn $N_2(10) = 99$ và $N_2(20) = 52377$.
:::

Khoảng một trong $n$ đa thức monic bậc $n$ là bất khả quy. Vậy một phép tìm kiếm ngẫu nhiên một đa thức bất khả quy bậc $n$ cần khoảng $n$ lần thử, nếu mỗi lần thử có một phép thử nhanh.

## Trên một trường lớn hơn

Định lý đúng với một trường hữu hạn bất kỳ thay cho $\mathbb{F}_p$, với cùng chứng minh. Trên $\mathbb{F}_{p^m}$, đa thức $x^{p^{mk}} - x$ là tích của các đa thức bất khả quy monic trên $\mathbb{F}_{p^m}$ có bậc chia hết $k$.

::: example ex:ffld-x16-over-f4 (Các nhân tử của x^16 − x trên trường có bốn phần tử)
Trên $\mathbb{F}_2$, $x^{16} - x$ có sáu nhân tử của @fig:ffld-xq-factor. Trên $\mathbb{F}_4$, nó là tích của các đa thức bất khả quy monic bậc 1 và 2 trên $\mathbb{F}_4$. Có 4 đa thức bậc 1, và $(16 - 4)/2 = 6$ đa thức bậc 2, với $4 + 12 = 16$. Mỗi đa thức bậc bốn trên $\mathbb{F}_2$ tách thành hai đa thức bậc hai trên $\mathbb{F}_4$. Chẳng hạn $x^4 + x + 1 = (x^2 + x + \alpha)(x^2 + x + \alpha + 1)$, trong đó $\alpha^2 = \alpha + 1$ trong $\mathbb{F}_4$.
:::

## Phép thử Rabin

Một đa thức $f$ bậc $n$ là bất khả quy đúng khi nó không có nhân tử nào có bậc từ 1 đến $n/2$. Phép chia thử cho mọi nhân tử như vậy mất thời gian mũ. Định lý cho một cách tốt hơn: các nhân tử của $f$ có bậc chia hết $k$ là các nhân tử của $\gcd(f, x^{p^k} - x)$. Và $x^{p^k}$ modulo $f$ tốn $k$ lần nâng lên lũy thừa $p$, mỗi lần là vài phép nhân modulo $f$.

::: proposition prop:ffld-rabin (Phép thử Rabin)
Cho $f \in \mathbb{F}_p[x]$ monic bậc $n \geq 1$. Khi đó $f$ bất khả quy đúng khi

1. $f$ chia hết $x^{p^n} - x$, và
2. $\gcd(f, x^{p^{n/\ell}} - x) = 1$ với mọi số nguyên tố $\ell$ chia hết $n$.
:::

::: proof
Cho $f$ bất khả quy. Điều kiện 1 đúng theo @thm:ffld-factor-xq. Với điều kiện 2, ước chung lớn nhất chia hết $f$, nên nó bằng 1 hoặc $f$. Nếu nó bằng $f$ thì $f$ chia hết $x^{p^{n/\ell}} - x$, và theo định lý, $n$ chia hết $n/\ell$. Điều đó không thể xảy ra.

Ngược lại, cho các điều kiện 1 và 2 đúng. Theo điều kiện 1 và định lý, $f$ là một tích của các đa thức bất khả quy phân biệt có bậc chia hết $n$. Giả sử một trong số chúng, $g$, có bậc $d < n$. Khi đó $n/d > 1$ có một ước nguyên tố $\ell$, và $d$ chia hết $n/\ell$. Vậy $g$ chia hết $x^{p^{n/\ell}} - x$ và $f$, trái với điều kiện 2. Vậy mọi nhân tử có bậc $n$, và $f$ bất khả quy.
:::

::: lean prop:ffld-rabin
:::

::: algorithm alg:ffld-rabin (Phép thử Rabin cho tính bất khả quy)
1. $h \gets x^{p^n} \bmod f$, bằng $n$ lần nâng lên lũy thừa $p$ modulo $f$
2. nếu $h \neq x$: trả về khả quy
3. với mỗi số nguyên tố $\ell$ chia hết $n$:
4. | $h \gets x^{p^{n/\ell}} \bmod f$
5. | nếu $\gcd(f, h - x) \neq 1$: trả về khả quy
6. trả về bất khả quy
:::

```go file=examples/A5/gf/gf.go region=rabin
if !frobPow(f, n).Sub(x).Mod(f).IsZero() {
    return false // f does not divide x^(p^n) - x
}
for _, l := range PrimeFactors(n) {
    h := frobPow(f, n/l).Sub(x) // x^(p^(n/l)) - x, modulo f
    if fpoly.GCD(f, h).Deg() > 0 {
        return false // f has a factor of degree dividing n/l
    }
}
return true
```

Cả hai điều kiện đều cần. Đa thức $x^4 + x = x(x + 1)(x^2 + x + 1)$ trên $\mathbb{F}_2$ chia hết $x^{16} - x$, nên nó qua điều kiện 1, nhưng $\gcd(x^4 + x, x^4 - x) = x^4 + x$. Đa thức $x^4 + 1 = (x + 1)^4$ không thỏa điều kiện 1: modulo $f$, $x^4 = 1$, nên $x^{16} = 1 \neq x$.

::: example ex:ffld-rabin-quartic (Phép thử Rabin với một đa thức bậc bốn)
Cho $f = x^4 + x^3 + x^2 + x + 1$ trên $\mathbb{F}_2$, nên $n = 4$ và số nguyên tố duy nhất là $\ell = 2$. Vì $x^5 = 1$ modulo $f$, $x^{16} = x$, và điều kiện 1 đúng. Tiếp theo $x^4 = x^3 + x^2 + x + 1$ modulo $f$, nên $h - x = x^3 + x^2 + 1$. Thuật toán Euclid cho các số dư $x^2 + 1$, rồi $x$, rồi $1$, nên ước chung lớn nhất là 1. Như vậy $f$ bất khả quy.
:::

Gói `gf` chạy phép thử trên mọi đa thức monic bậc không quá 8 trên $\mathbb{F}_2$ và so sánh nó với phép thử của A4. Nó tìm ra 99 đa thức bất khả quy bậc 10 trên $\mathbb{F}_2$ và 48 đa thức bậc 5 trên $\mathbb{F}_3$.

::: check chk:ffld-irreducible
1. Tính $N_2(6)$ và $N_3(4)$ bằng công thức Möbius.
2. Những nhân tử nào của $x^{64} - x$ trên $\mathbb{F}_2$ có bậc 3? Có bao nhiêu nhân tử ở mỗi bậc?
3. Vì sao phép thử Rabin chỉ cần các số nguyên tố $\ell$ chia hết $n$, mà không cần mọi ước thực sự của $n$?
:::
