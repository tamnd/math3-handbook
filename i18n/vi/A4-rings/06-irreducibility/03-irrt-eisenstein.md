---
title: Tiêu chuẩn Eisenstein
source: content/A4-rings/06-irreducibility/03-irrt-eisenstein.md
source_hash: "73e5bbda"
translator: agent
reviewed_by: ""
---

Phép kiểm tra của mục trước cần một rút gọn bất khả quy. Tiêu chuẩn Eisenstein làm việc với tình huống ngược lại: rút gọn modulo $p$ khả quy hết mức có thể, một hằng số nhân với $x^n$. Khi đó thêm một điều kiện về hệ số tự do sẽ ngăn mọi phân tích trên $\mathbb{Z}$.

## Tiêu chuẩn

::: definition def:irrt-eisenstein (Đa thức Eisenstein)
Cho $f = a_n x^n + \dots + a_1 x + a_0$ trong $\mathbb{Z}[x]$ có bậc $n \geq 1$, và cho $p$ là một số nguyên tố. Khi đó $f$ là một **đa thức Eisenstein** tại $p$ khi

1. $p$ chia hết $a_0, a_1, \dots, a_{n-1}$;
2. $p$ không chia hết $a_n$;
3. $p^2$ không chia hết $a_0$.
:::

::: lean def:irrt-eisenstein
:::

Chẳng hạn, $x^3 + 6x^2 - 9x + 3$ là một đa thức Eisenstein tại 3, và $2x^5 - 10x + 15$ là một đa thức Eisenstein tại 5. Đa thức $x^2 + 2x + 4$ không phải đa thức Eisenstein tại 2, vì $4$ chia hết cho $2^2$.

::: theorem thm:irrt-eisenstein (Tiêu chuẩn Eisenstein)
Một đa thức Eisenstein $f$ tại một số nguyên tố $p$ bất khả quy trong $\mathbb{Q}[x]$. Nếu $f$ cũng nguyên bản, thì nó bất khả quy trong $\mathbb{Z}[x]$.
:::

Khẳng định này là **tiêu chuẩn Eisenstein**. Chứng minh rút gọn modulo $p$ và dùng tính phân tích duy nhất trong $\mathbb{F}_p[x]$.

::: proof
Cho $c$ là nội dung của $f$ và $f_0 = f/c$, một đa thức nguyên bản. Số nguyên tố $p$ không chia hết $c$, vì $c$ chia hết $a_n$. Vậy $f_0$ cũng là một đa thức Eisenstein tại $p$. Thật vậy, $p \mid a_i$ và $p \nmid c$ cho $p \mid a_i / c$ với $i < n$, số nguyên tố $p$ không chia hết $a_n / c$, và $p^2 \mid a_0/c$ sẽ kéo theo $p^2 \mid a_0$.

Giả sử $f$, và do đó $f_0$, phân tích được trong $\mathbb{Q}[x]$ thành các nhân tử có bậc $m \geq 1$ và $k \geq 1$. Theo @prop:pring-irreducible-over-fraction-field, $f_0 = gh$ trong $\mathbb{Z}[x]$ với $\deg g = m$ và $\deg h = k$. Rút gọn modulo $p$. Mọi hệ số của $f_0$ trừ hệ số cao nhất đều triệt tiêu, nên
$$ \overline{g} \, \overline{h} = \overline{f_0} = \overline{b} \, x^n , $$
trong đó $b \neq 0$ trong $\mathbb{F}_p$ là lớp của hệ số cao nhất của $f_0$. Đa thức $x$ bất khả quy, nên theo tính phân tích duy nhất các nhân tử monic của $\overline{g}$ và $\overline{h}$ là các lũy thừa của $x$. Bậc của $\overline{g}$ và $\overline{h}$ không quá $m$ và $k$, và tổng của chúng bằng $n = m + k$. Vậy $\overline{g} = u x^m$ và $\overline{h} = v x^k$ với các hằng số $u$ và $v$.

Vì $m \geq 1$ và $k \geq 1$, hệ số tự do của $\overline{g}$ và $\overline{h}$ bằng $0$. Vậy $p$ chia hết các hệ số tự do $g(0)$ và $h(0)$, và $p^2$ chia hết tích của chúng $g(0) h(0) = a_0 / c$. Điều này mâu thuẫn với điều kiện thứ ba. Vậy $f$ bất khả quy trong $\mathbb{Q}[x]$.

Nếu $f$ nguyên bản, thì một phân tích trong $\mathbb{Z}[x]$ thành các phần tử không khả nghịch không có nhân tử hằng nào ngoài $\pm 1$, như trong chứng minh của @thm:irrt-mod-p. Vậy nó sẽ có hai nhân tử bậc ít nhất 1, điều mà ta đã loại trừ.
:::

::: lean thm:irrt-eisenstein
:::

Chứng minh chỉ dùng điều kiện thứ ba ở cuối, và điều kiện đó là cần thiết. Đa thức $x^2 - 4 = (x - 2)(x + 2)$ thỏa hai điều kiện đầu tại số nguyên tố 2. Các nhân tử của nó rút gọn thành $x$ và $x$, và $2^2$ chia hết $-4$.

## Hai hệ quả

::: corollary cor:irrt-x-n-minus-p (Các đa thức $x^n - p$)
Với mọi $n \geq 1$ và mọi số nguyên tố $p$, đa thức $x^n - p$ bất khả quy trên $\mathbb{Q}$.
:::

::: proof
Đa thức này là một đa thức Eisenstein tại $p$: số nguyên tố $p$ chia hết mọi hệ số dưới hệ số cao nhất, hệ số cao nhất bằng 1, và $p^2 \nmid -p$.
:::

::: lean cor:irrt-x-n-minus-p
:::

Vậy $\mathbb{Q}[x]$ có đa thức bất khả quy ở mọi bậc. Trên $\mathbb{C}$ chỉ có bậc 1, theo định lý cơ bản của đại số, và trên $\mathbb{R}$ chỉ có bậc 1 và 2. Hệ quả này cũng chỉ ra rằng $\sqrt[n]{p}$ là số vô tỉ với $n \geq 2$. Một nghiệm hữu tỉ của $x^n - p$ sẽ cho một nhân tử bậc 1. Cùng chứng minh đó dùng được cho $x^n - m$ khi có một số nguyên tố $p$ chia hết $m$ còn $p^2$ thì không.

Tiêu chuẩn này có một hình ảnh. Đánh dấu điểm $(i, v_i)$ cho mỗi hệ số khác không $a_i$, trong đó $v_i$ là số mũ của $p$ trong $a_i$. Với một đa thức Eisenstein, điểm $(n, 0)$ nằm ở hàng dưới cùng, điểm $(0, 1)$ nằm ở hàng thứ hai, và mọi điểm khác có độ cao ít nhất 1 (@fig:irrt-eisenstein-newton). Đoạn thẳng từ $(0, 1)$ đến $(n, 0)$ có hệ số góc $-1/n$ và không đi qua điểm nào khác có tọa độ nguyên. Hình vẽ này là đa giác Newton của $f$ tại $p$. Các cạnh của nó mô tả các nhân tử của $f$ trên trường các số $p$-adic, và một cạnh không có điểm nguyên bên trong nghĩa là một nhân tử.

::: figure fig:irrt-eisenstein-newton {fig=a4-irrt-eisenstein-newton width=0.9}
Số mũ của $p = 3$ trong các hệ số của $f = x^5 + 9x^4 + 3x^3 + 18x^2 + 27x + 6$. Điểm phía trên $i$ có độ cao $v_i$, số mũ của $3$ trong $a_i$. Trái: mọi điểm nằm trên hoặc phía trên đoạn thẳng từ $(0, 1)$ đến $(5, 0)$, biên dưới của bao lồi của chúng. Phải: đa thức $x^4 - 9 = (x^2 - 3)(x^2 + 3)$. Đoạn thẳng của nó từ $(0, 2)$ đến $(4, 0)$ đi qua điểm nguyên $(2, 1)$, tiêu chuẩn Eisenstein không áp dụng được, và đa thức phân tích được.
:::

## Dịch biến

Nhiều đa thức không phải đa thức Eisenstein tại bất kỳ số nguyên tố nào, nhưng trở thành đa thức Eisenstein sau một phép đổi biến.

::: proposition prop:irrt-shift (Phép dịch giữ tính bất khả quy)
Cho $R$ là một miền nguyên, $f \in R[x]$ và $a \in R$. Khi đó $f(x)$ bất khả quy trong $R[x]$ khi và chỉ khi $f(x + a)$ bất khả quy trong $R[x]$.
:::

::: proof
Ánh xạ $\sigma : R[x] \to R[x]$ với $\sigma(g)(x) = g(x + a)$ là một đồng cấu vành, vì phép thế bảo toàn tổng và tích. Ánh xạ $\tau$ với $\tau(g)(x) = g(x - a)$ cũng là một đồng cấu, và $\sigma$ và $\tau$ là nghịch đảo của nhau. Vậy $\sigma$ là một đẳng cấu vành. Một đẳng cấu biến phần tử khả nghịch thành phần tử khả nghịch và tích thành tích. Vậy nó biến phần tử bất khả quy thành phần tử bất khả quy, và nghịch đảo của nó cũng vậy.
:::

::: lean prop:irrt-shift
:::

Ví dụ chính là đa thức $\Phi_p(x) = x^{p - 1} + x^{p - 2} + \dots + x + 1 = (x^p - 1)/(x - 1)$ với một số nguyên tố $p$. Các nghiệm của nó là các căn bậc $p$ của đơn vị khác $1$.

::: proposition prop:irrt-cyclotomic-prime (Đa thức $\Phi_p$)
Với mọi số nguyên tố $p$, đa thức $\Phi_p(x) = x^{p-1} + \dots + x + 1$ bất khả quy trên $\mathbb{Q}$.
:::

::: proof
Theo @prop:irrt-shift, chỉ cần chỉ ra rằng $\Phi_p(x + 1)$ bất khả quy. Từ $(x - 1)\Phi_p(x) = x^p - 1$ ta có $x \, \Phi_p(x + 1) = (x + 1)^p - 1$. Định lý nhị thức cho
$$ \Phi_p(x + 1) = \frac{(x + 1)^p - 1}{x} = \sum_{k=1}^{p} \binom{p}{k} x^{k - 1} = x^{p-1} + \binom{p}{p-1} x^{p-2} + \dots + \binom{p}{2} x + p . $$
Hệ số cao nhất bằng 1. Mọi hệ số khác $\binom{p}{k}$ với $1 \leq k \leq p - 1$ chia hết cho $p$ (@lem:idom-binomial-mod-p), và hệ số tự do $p$ không chia hết cho $p^2$. Vậy $\Phi_p(x + 1)$ là một đa thức Eisenstein tại $p$, và nó bất khả quy. @fig:irrt-shift cho thấy trường hợp $p = 5$.
:::

::: lean prop:irrt-cyclotomic-prime
:::

::: figure fig:irrt-shift {fig=a4-irrt-shift width=0.9}
Các hệ số của $\Phi_5(x) = x^4 + x^3 + x^2 + x + 1$ và của $\Phi_5(x + 1) = x^4 + 5x^3 + 10x^2 + 10x + 5$, vẽ thành các cột trên các số mũ $0$ đến $4$. Trái: trước phép dịch, mọi hệ số bằng $1$, và không số nguyên tố nào chia hết chúng. Phải: sau phép dịch, các hệ số là các hệ số nhị thức $\binom{5}{k}$. Mọi hệ số trừ hệ số cao nhất đều chia hết cho $5$, và hệ số tự do $5$ không chia hết cho $25$.
:::

Phép rút gọn modulo $p$ cho thấy vì sao phép dịch 1 là phép dịch đúng. Ánh xạ Frobenius cho $(x + 1)^p \equiv x^p + 1$ modulo $p$, nên $\Phi_p(x + 1) \equiv x^{p - 1}$. Tương tự, $\Phi_p(x) \equiv (x - 1)^{p-1}$ modulo $p$. Một đa thức trở thành đa thức Eisenstein tại $p$ sau phép dịch $x \mapsto x + a$ luôn có dạng $(x - a)^n$ nhân với một hằng số modulo $p$. Điều này cho một cách nhanh để loại trừ một phép dịch.

::: example ex:irrt-no-shift (Không phép dịch nào dùng được cho $x^5 - x - 1$)
Giả sử $f = x^5 - x - 1$ và $f(x + a)$ là một đa thức Eisenstein tại $p$. Khi đó $f \equiv (x - a)^5$ modulo $p$. Hệ số của $x^4$ cho $5a \equiv 0$, và hệ số của $x$ cho $5a^4 \equiv -1$. Nếu $p = 5$, đồng dư thứ hai thành $0 \equiv -1$. Nếu $p \neq 5$, đồng dư thứ nhất cho $a \equiv 0$, và khi đó đồng dư thứ hai lại thành $0 \equiv -1$. Vậy không phép dịch nào và không số nguyên tố nào dùng được, và với đa thức này ta đã cần đến @sec:irrt-mod-p.
:::

## Tìm một số nguyên tố và một phép dịch

Với một đa thức hệ số nguyên, máy tính có thể thử các phép dịch $a = 0, 1, -1, 2, -2, \dots$ đến một cận. Với mỗi phép dịch, các số nguyên tố ứng viên là các ước nguyên tố của hệ số tự do $f(a)$ của $f(x + a)$.

::: algorithm alg:irrt-eisenstein (Tìm kiếm cho tiêu chuẩn Eisenstein)
1. với $a = 0, 1, -1, 2, -2, \dots$ đến một cận
2. | tính $g(x) = f(x + a)$ bằng quy tắc Horner
3. | với mỗi số nguyên tố $p$ đến một cận mà chia hết $g(0)$
4. | | nếu $g$ là một đa thức Eisenstein tại $p$, trả về $p$ và $a$
5. trả về “không tìm thấy số nguyên tố và phép dịch”
:::

```go file=examples/A4/irreducible/irreducible.go region=eisenstein
// IsEisenstein reports whether f = a_n x^n + ... + a_0 of degree n >= 1
// satisfies Eisenstein's criterion at the prime p: p divides a_0, ...,
// a_(n-1), p does not divide a_n, and p^2 does not divide a_0.
func IsEisenstein(f zpoly.Poly, p int64) bool {
    n := f.Deg()
    if n < 1 {
        return false
    }
    bp := big.NewInt(p)
    r := new(big.Int)
    for i := 0; i < n; i++ {
        if r.Rem(f.Coeff(i), bp).Sign() != 0 {
            return false
        }
    }
    if r.Rem(f.Lead(), bp).Sign() == 0 {
        return false
    }
    return r.Rem(f.Coeff(0), new(big.Int).Mul(bp, bp)).Sign() != 0
}

// EisensteinSearch looks for a shift a with |a| <= maxShift, in the order
// 0, 1, -1, 2, -2, ..., and a prime p such that f(x + a) satisfies
// Eisenstein's criterion at p. The candidates for p are the prime factors of
// the constant term of f(x + a), found by trial division up to primeBound.
// It returns ok = false when no pair is found.
func EisensteinSearch(f zpoly.Poly, maxShift, primeBound int64) (p, a int64, ok bool) {
    for k := int64(0); k <= 2*maxShift; k++ {
        a = (k + 1) / 2
        if k%2 == 0 {
            a = -a
        }
        g := Shift(f, a)
        c := new(big.Int).Abs(g.Coeff(0))
        for _, q := range primesUpTo(primeBound) {
            if new(big.Int).Rem(c, big.NewInt(q)).Sign() == 0 && IsEisenstein(g, q) {
                return q, a, true
            }
        }
    }
    return 0, 0, false
}
```

Phép tìm kiếm là một phép kiểm tra một chiều. Khi nó thành công, $f$ bất khả quy. Khi nó thất bại, ta không biết thêm gì: $x^4 + 4$ khả quy, $x^5 - x - 1$ bất khả quy, và phép tìm kiếm thất bại với cả hai. Các bài kiểm thử của gói kiểm tra rằng phép tìm kiếm tìm thấy $p$ và phép dịch $1$ cho $\Phi_p$ với $p \leq 31$, và số nguyên tố $3$ với phép dịch $1$ cho $\Phi_9 = x^6 + x^3 + 1$.

::: check chk:irrt-eisenstein
1. Đa thức nào trong các đa thức $x^4 - 6x + 3$, $x^4 + 4x^2 + 8$, $5x^3 + 7x + 14$ và $x^3 + 9x + 18$ là đa thức Eisenstein, và tại số nguyên tố nào?
2. Chỉ ra rằng $x^2 + x + 2$ trở thành một đa thức Eisenstein sau một phép dịch.
3. Chứng minh rằng $x^{10} - 6$ bất khả quy trên $\mathbb{Q}$.
4. Tính $\Phi_3(x + 1)$, và kiểm tra rằng nó là một đa thức Eisenstein tại 3.
:::
