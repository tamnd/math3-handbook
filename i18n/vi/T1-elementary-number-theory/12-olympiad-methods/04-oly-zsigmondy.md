---
title: Định lý Zsigmondy
source: content/T1-elementary-number-theory/12-olympiad-methods/04-oly-zsigmondy.md
source_hash: "0aeb9359"
translator: agent
reviewed_by: ""
---

Các số $2^n - 1$ với $n = 1, 2, 3, \dots$ là $1, 3, 7, 15, 31, 63, 127, 255, \dots$, và hầu như mỗi số đều mang tới một số nguyên tố mà chưa số nào trước nó có: 3, 7, 5, 31, rồi không có gì mới trong $63 = 3^2 \cdot 7$, rồi 127 và 17.

::: definition def:oly-primitive-divisor (Ước nguyên tố nguyên thủy)
Cho $a > b \geq 1$ là các số nguyên nguyên tố cùng nhau và $n \geq 1$. Một số nguyên tố $p$ là một **ước nguyên tố nguyên thủy** của $a^n - b^n$ nếu $p \mid a^n - b^n$ và $p \nmid a^k - b^k$ với $1 \leq k < n$.
:::

::: lean def:oly-primitive-divisor
:::

Với $b = 1$, điều này nói rằng $a$ có cấp $n$ modulo $p$. Khi đó $n \mid p - 1$, nên $p \equiv 1 \pmod n$ và $p > n$.

::: theorem thm:oly-zsigmondy (Định lý Zsigmondy)
Cho $a > b \geq 1$ là các số nguyên nguyên tố cùng nhau và $n \geq 2$. Khi đó $a^n - b^n$ có một ước nguyên tố nguyên thủy, trừ hai trường hợp: $n = 2$ với $a + b$ là một lũy thừa của 2, và $a = 2$, $b = 1$, $n = 6$.
:::

Bang chứng minh trường hợp $b = 1$ năm 1886 [@bang1886], và Zsigmondy chứng minh trường hợp tổng quát năm 1892 [@zsigmondy1892]. Kết quả này thường được gọi là **định lý Zsigmondy**. Trường hợp $n = 2$ là một ngoại lệ vì $a^2 - b^2 = (a - b)(a + b)$, và khi $a + b$ là một lũy thừa của 2 thì mọi ước nguyên tố đều đã chia hết $a - b$. Chẳng hạn $3^2 - 1 = 8$. Trường hợp $2^6 - 1$ là trường hợp trong dãy ở trên. @fig:oly-zsigmondy cho thấy các ước nguyên tố nguyên thủy của $2^n - 1$ với $n \leq 24$.

::: figure fig:oly-zsigmondy {fig=t1-oly-zsigmondy width=0.85}
Các ước nguyên tố nguyên thủy $p$ của $2^n - 1$ với $2 \leq n \leq 24$, vẽ theo $\log_{10} p$. Mọi $n$ đều có ít nhất một ước, trừ $n = 6$. Không điểm nào nằm phía dưới đường nét đứt $p = n + 1$, vì $p \equiv 1 \pmod n$. Với $n = 11$ chúng là 23 và 89, và với $n = 23$ chúng là 47 và 178481.
:::

## Một chứng minh cho $a \geq 3$

Ta chứng minh trường hợp $b = 1$ và $a \geq 3$ bằng các đa thức chia đường tròn của @def:cheb-cyclotomic. Các ước nguyên tố nguyên thủy của $a^n - 1$ chia hết $\Phi_n(a)$. Thật vậy, $x^n - 1$ là tích của các $\Phi_k(x)$ với $k$ chạy qua các ước của $n$. Với một ước thực sự $k$, số $\Phi_k(a)$ là ước của $a^k - 1$, mà một ước nguyên tố nguyên thủy không chia hết $a^k - 1$. Theo @prop:cheb-cyclotomic-divisors, một ước nguyên tố $q$ của $\Phi_n(a)$ với $q \nmid n$ là nguyên thủy. Các ước nguyên tố còn lại rất ít.

::: proposition prop:oly-zsigmondy-weak (Các ước nguyên tố không nguyên thủy của $\Phi_n(a)$)
Cho $a \geq 2$ và $n \geq 3$, và cho $q$ là một ước nguyên tố của $\Phi_n(a)$ mà không là ước nguyên tố nguyên thủy của $a^n - 1$. Khi đó $q$ là ước nguyên tố lớn nhất của $n$, và $q^2 \nmid \Phi_n(a)$. Nếu $a \geq 3$, thì $a^n - 1$ có một ước nguyên tố nguyên thủy.
:::

::: proof
Gọi $d$ là cấp của $a$ modulo $q$. Khi đó $d \mid n$ và $d < n$, và $q \mid n$ theo @prop:cheb-cyclotomic-divisors. Viết $n = dm$ với $m > 1$. Với một ước nguyên tố $r$ của $m$, mọi ước của $n/r$ đều là ước thực sự của $n$, nên $\Phi_n(x)(x^{n/r} - 1)$ chia hết $x^n - 1$. Do đó $q$ chia hết
$$
Q_r = \frac{a^n - 1}{a^{n/r} - 1} .
$$
Nếu $q$ lẻ, áp dụng @thm:oly-lte cho $A = a^d$ và $1$. Ta được $v_q(Q_r) = v_q(m) - v_q(m/r)$, bằng 1 nếu $r = q$ và bằng 0 trong các trường hợp khác. Vậy mọi ước nguyên tố của $m$ đều là $q$, và $n = d q^j$. Vì $d \mid q - 1$, mọi ước nguyên tố của $d$ đều nhỏ hơn $q$, nên $q$ là ước nguyên tố lớn nhất của $n$. Ngoài ra $v_q(\Phi_n(a)) \leq v_q(Q_q) = 1$.

Nếu $q = 2$, thì $a$ lẻ và $d = 1$. Với một số nguyên tố lẻ $r$, $Q_r$ là tổng của $r$ lũy thừa lẻ của $a$, do đó là số lẻ, nên $m$ và $n$ là các lũy thừa của 2. Khi đó $n \geq 4$ và $\Phi_n(a) = a^{n/2} + 1 \equiv 2 \pmod 4$, vì $a^{n/2}$ là bình phương của một số lẻ.

Bây giờ cho $a \geq 3$, và gọi $P$ là ước nguyên tố lớn nhất của $n$. Nếu $a^n - 1$ không có ước nguyên tố nguyên thủy nào, thì theo phần đầu, $\Phi_n(a)$ sẽ chia hết $P$. Nhưng mỗi căn nguyên thủy bậc $n$ của đơn vị $\zeta \neq 1$ có $|a - \zeta| > a - 1 \geq 2$, nên $|\Phi_n(a)| > 2^{\varphi(n)}$. Vì $P \mid n$, $\varphi(n) \geq P - 1$, và $2^{P-1} \geq P$. Vậy $|\Phi_n(a)| > P$, mâu thuẫn.
:::

Với $a = 2$, cận $|\Phi_n(2)| > 1$ quá yếu, và thật vậy $\Phi_6(2) = 3$ là ước nguyên tố lớn nhất của 6. Chứng minh đầy đủ chặn $\Phi_n(2)$ chặt hơn [@zsigmondy1892].

## Dùng định lý

Tìm mọi $n \geq 1$ và $k \geq 1$ với $2^n - 1 = 3^k$. Số nguyên tố 3 chia hết $2^2 - 1$, nên nó chỉ nguyên thủy khi $n = 2$. Với $n \geq 3$ và $n \neq 6$, số $2^n - 1$ có một ước nguyên tố nguyên thủy, và ước này không là 3. Với $n = 6$, $63$ không là lũy thừa của 3, và $n = 1$ cho $1$. Vậy $n = 2$, $k = 1$ là nghiệm duy nhất.

@alg:oly-zsigmondy tìm các ước nguyên tố nguyên thủy mà không phải phân tích trọn vẹn $a^n - b^n$.

::: algorithm alg:oly-zsigmondy (Các ước nguyên tố nguyên thủy)
1. cho $a > b \geq 1$ nguyên tố cùng nhau và $n \geq 1$; đặt $m = a^n - b^n$
2. với mỗi ước thực sự $k$ của $n$
3. | khi $g = \gcd(m, a^k - b^k) > 1$, thay $m$ bằng $m/g$
4. trả về các ước nguyên tố của $m$
:::

```go file=examples/T1/olympiad/olympiad.go region=zsigmondy
// Primitive returns the primitive prime divisors of a^n - b^n for
// a > b >= 1 with gcd(a, b) = 1: the primes that divide a^n - b^n and no
// a^k - b^k with 1 <= k < n. It divides out the common factors with
// a^k - b^k for every proper divisor k of n; what is left has only
// primitive prime factors, which it finds with factor.Factor. The part left
// must be below 2^63.
func Primitive(a, b int64, n int) []uint64 {
    m := diff(a, b, n)
    g := new(big.Int)
    for k := 1; k < n; k++ {
        if n%k != 0 {
            continue
        }
        d := diff(a, b, k)
        for g.GCD(nil, nil, m, d).Cmp(big.NewInt(1)) != 0 {
            m.Quo(m, g)
        }
    }
    if !m.IsUint64() || m.Uint64() >= 1<<63 {
        panic("olympiad: primitive part too large")
    }
    ps := factor.Factor(m.Uint64())
    return slices.Compact(ps)
}
```

Phép kiểm thử chạy nó với mọi cặp nguyên tố cùng nhau $1 \leq b < a \leq 10$ và mọi $n \geq 2$ với $a^n - b^n < 2^{62}$. Nó tìm ra các ngoại lệ $2^6 - 1$, $3^2 - 1$, $5^2 - 3^2$, $7^2 - 1$ và $9^2 - 7^2$, tất cả đều thuộc hai loại trong @thm:oly-zsigmondy.

::: check chk:oly-zsigmondy
1. Tìm các ước nguyên tố nguyên thủy của $2^{10} - 1$ và của $3^4 - 1$.
2. Vì sao 2 không bao giờ là một ước nguyên tố nguyên thủy của $a^n - 1$ với $n \geq 2$?
3. Chứng minh rằng $5^2 - 3^2$ không có ước nguyên tố nguyên thủy nào.
:::
