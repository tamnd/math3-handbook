---
title: "Tất cả các trường địa phương"
source: content/T5-local-fields/04-complete-dvrs/09-lcdv-classification.md
source_hash: "ea8b0532"
translator: agent
reviewed_by: ""
---

Ta đã gặp hai họ trường địa phương: $\mathbb{Q}_p$ cùng các mở rộng hữu hạn của nó, và $\mathbb{F}_q((t))$. Không còn trường địa phương nào khác.

::: theorem thm:lcdv-classification (Phân loại các trường địa phương) {lean="none: Mathlib có trường địa phương, nhưng không có sự phân loại của chúng"}
Cho $K$ là một trường địa phương với trường thặng dư $\mathbb{F}_q$ có đặc số $p$.

1. Nếu $K$ có đặc số $0$ thì $K$ là một mở rộng hữu hạn của $\mathbb{Q}_p$. Bậc của nó là $e_Kf$ với $q = p^f$.
2. Nếu $K$ có đặc số dương thì đặc số của nó là $p$ và $K \cong \mathbb{F}_q((t))$.

Nếu đặc số của $K$ là $p$ thì số $q$ và đặc số của $K$ xác định $K$ sai khác một đẳng cấu.
:::

::: proof
Phần 1 là @prop:lcdv-over-qp. Trong phần 2, đặc số của $K$ là đặc số của $k$, nên $K$ có đặc số bằng nhau, và $k$ hữu hạn nên hoàn chỉnh. Bây giờ @thm:lcdv-equal-characteristic cho $K \cong k((t))$. Khẳng định cuối suy ra từ phần 2, vì một trường hữu hạn được xác định bởi số phần tử của nó.
:::

Ngược lại, mỗi $\mathbb{F}_q((t))$ là một trường địa phương (@prop:lcmp-laurent-field). Mỗi mở rộng hữu hạn của $\mathbb{Q}_p$ cũng là một trường địa phương. Để thấy điều này, ta phải thác triển giá trị tuyệt đối, và Chương 5 làm việc đó. Trong đặc số $0$, cặp $(e_K, f)$ không xác định $K$: các trường $\mathbb{Q}_3(\sqrt3)$ và $\mathbb{Q}_3(\sqrt{-3})$ có cùng cặp $(2, 1)$, và chỉ một trong hai trường có phần tử có cấp $3$. Chương 6 chứng tỏ rằng với mỗi bậc chỉ có hữu hạn trường.

| | đặc số $0$ | đặc số $p$ |
| --- | --- | --- |
| trường | mở rộng hữu hạn của $\mathbb{Q}_p$ | $\mathbb{F}_q((t))$ |
| $e_K$ | $\geq 1$ | $\infty$ |
| lũy thừa bậc $p$ ở các mức cao | $n \mapsto n + e_K$ | $n \mapsto pn$ |
| $U_K^{(1)}$ xem như một $\mathbb{Z}_p$-môđun | $\mu_{p^r} \times \mathbb{Z}_p^d$ | tích của một họ đếm được các bản sao của $\mathbb{Z}_p$ |
| $K^\times/K^{\times p}$ | hữu hạn | vô hạn |
| lôgarit trên $U_K^{(1)}$ | có | không |

Cho $e_K$ tăng trong khi $q$ cố định. Khi đó, theo @lem:lcdv-p-power, các mức đầu tiên trong đặc số $0$ có dáng điệu như trong đặc số $p$. Ta có thể nói nhiều hơn. Modulo $p$, ta có $(x + y)^{p^n} \equiv x^{p^n} + y^{p^n}$, nên $[a + b] \equiv [a] + [b] \pmod p$ theo @thm:lcdv-teichmuller. Vậy các chữ số modulo $p$ lập thành một trường, và $\mathcal{O}_K/p\mathcal{O}_K \cong \mathbb{F}_q[t]/(t^{e_K})$. Theo nghĩa này, $\mathbb{F}_q((t))$ là một giới hạn của các trường có đặc số $0$. Chương 10 dùng ý tưởng này.

## Tính toán với độ chính xác hữu hạn

Máy tính biết $x \in \mathbb{Z}_p$ modulo $p^N$. Đại diện $[a]$ dễ tính: ta lặp lại phép lấy lũy thừa bậc $p$.

::: algorithm alg:lcdv-teichmuller (Các chữ số Teichmüller)
Đầu vào: một số nguyên tố $p$, một số nguyên $x$ và $N \geq 1$. Đầu ra: các chữ số $a_0, \dots, a_{N - 1} \in \{0, \dots, p - 1\}$ với $x \equiv \sum [a_i]p^i \pmod{p^N}$.

1. Với một số nguyên $a$, tính $[a]$ modulo $p^N$ dưới dạng $a^{p^{N - 1}}$, bằng $N - 1$ lần nâng lên lũy thừa với số mũ $p$.
2. Với $i = 0, \dots, N - 1$, gọi $a_i$ là số dư của $x$ modulo $p$. Thay $x$ bằng $(x - [a_i])/p$.

```go file=examples/T5/units/units.go region=teichmuller
// Teichmuller returns the representative [a] in Z_p modulo p^n.
func Teichmuller(a, p int64, n int) *big.Int {
    q := Pow(p, n)
    x := new(big.Int).Mod(big.NewInt(a), q)
    for i := 1; i < n; i++ {
        x.Exp(x, big.NewInt(p), q)
    }
    return x
}

// TeichmullerDigits returns a_0, ..., a_(n-1) with x = sum [a_i] p^i mod p^n.
func TeichmullerDigits(x *big.Int, p int64, n int) []int64 {
    bp, digits := big.NewInt(p), make([]int64, n)
    x = new(big.Int).Mod(x, Pow(p, n))
    for i := range digits {
        digits[i] = new(big.Int).Mod(x, bp).Int64()
        x.Sub(x, Teichmuller(digits[i], p, n-i))
        x.Div(x, bp)
    }
    return digits
}
```
:::

Bước 1 đúng theo phần 2 của @thm:lcdv-teichmuller, vì $a^{1/p^n} = a$ trong $\mathbb{F}_p$. Sau $i$ bước, ta biết $x$ modulo $p^{N - i}$, và điều này là đủ cho các chữ số còn lại.

Đối với lôgarit, các mẫu số làm mất chữ số. Để biết $x^n/n$ modulo $p^N$, ta phải biết $x^n$ modulo $p^{N + v_p(n)}$.

::: algorithm alg:lcdv-log (Lôgarit modulo $p^N$)
Đầu vào: một số nguyên tố $p$, một số nguyên $u = 1 + x$ với $p \mid x$, và $N \geq 1$. Đầu ra: $\log u$ modulo $p^N$.

1. Đặt $m = v_p(x)$. Nếu $x = 0$ hoặc $m \geq N$ thì đầu ra là $0$. Nếu không, tìm $n$ lớn nhất với $nm - v_p(n) < N$, và gọi nó là $T$.
2. Gọi $g$ là số nguyên lớn nhất với $p^g \leq T$. Tính với $N + g$ chữ số.
3. Cộng các số hạng $\pm x^n/n$ với $n \leq T$. Với $n = p^ab$ và $p \nmid b$, chia số nguyên $x^n$ cho $p^a$ (phép chia này không có dư), rồi nhân với nghịch đảo của $b$ modulo $p^N$.

```go file=examples/T5/units/units.go region=log
// Log returns log(u) modulo p^n for u = 1 modulo p.
func Log(u *big.Int, p int64, n int) *big.Int {
    x := new(big.Int).Sub(u, big.NewInt(1))
    sum, q := new(big.Int), Pow(p, n)
    if x.Sign() == 0 {
        return sum
    }
    last := LastTerm(Valuation(x, p), p, n)
    guard, power := Pow(p, n+Guard(last, p)), big.NewInt(1)
    for k := 1; k <= last; k++ {
        power.Mul(power, x).Mod(power, guard)
        term := Divide(power, int64(k), p, q)
        if k%2 == 0 {
            term.Neg(term)
        }
        sum.Add(sum, term)
    }
    return sum.Mod(sum, q)
}

// LastTerm returns the largest k with k m - v_p(k) < n, or 0. For k > 2 n + 1
// we have k - log_2(k) >= n, so the search can stop there.
func LastTerm(m int, p int64, n int) (last int) {
    for k := 1; k <= 2*n+1; k++ {
        if k*m-Valuation(big.NewInt(int64(k)), p) < n {
            last = k
        }
    }
    return last
}
```
:::

::: example ex:lcdv-precision (Cái giá của các mẫu số)
Để tìm $\log 6$ trong $\mathbb{Q}_5$ với $N = 100$ chữ số, ta cần $T = 100$ số hạng, vì số hạng $n = 100$ có định giá $98$. Các mẫu số chứa nhiều nhất là $5^2$, nên $g = 2$, và ta làm việc với $102$ chữ số. Trong $\mathbb{Q}_2$ với $u = 3$ và $N = 100$, ta cần $T = 100$ và $g = 6$. @fig:lcdv-precision cho thấy $g$ như một hàm của $T$. Phần bị mất tăng như $\log_pT$, nên nó nhỏ.
:::

::: figure fig:lcdv-precision {fig=t5-lcdv-precision width=0.95}
Số $g$ các chữ số thêm trong @alg:lcdv-log theo số $T$ các số hạng, với $p = 2$ và $p = 5$. Có một bậc thang tại mỗi lũy thừa của $p$.
:::

Một ý tưởng nữa giúp giảm số các số hạng. Ta có $\log u = p^{-s}\log(u^{p^s})$, và $u^{p^s}$ có mức cao hơn. Khi $s$ gần $\sqrt N$, số các số hạng giảm từ khoảng $N$ xuống khoảng $\sqrt N$, và ta mất $s$ chữ số.

Hàm mũ đòi hỏi cẩn thận hơn, vì $v_p(n!)$ tăng như $\frac n{p - 1}$, chứ không như một lôgarit.

::: algorithm alg:lcdv-exp (Hàm mũ modulo $p^N$)
Đầu vào: một số nguyên tố $p$, một số nguyên $x$ với $v_p(x) > \frac1{p - 1}$, và $N \geq 1$. Đầu ra: $\exp x$ modulo $p^N$.

1. Đặt $m = v_p(x)$. Nếu $x = 0$ hoặc $m \geq N$ thì đầu ra là $1$. Nếu không, tìm $n$ lớn nhất với $nm - \lfloor \frac{n - 1}{p - 1} \rfloor < N$, và gọi nó là $T$.
2. Tính các lũy thừa $x^n$ với $N + \lfloor \frac T{p - 1} \rfloor + 1$ chữ số. Lưu $n! = p^{l_n}b_n$ dưới dạng cặp gồm số mũ $l_n$ và $b_n$ modulo $p^N$.
3. Cộng các số $\frac{x^n}{p^{l_n}} \cdot b_n^{-1}$ với $0 \leq n \leq T$.

```go file=examples/T5/units/units.go region=exp
// Exp returns exp(x) modulo p^n for v_p(x) > 1/(p-1).
func Exp(x *big.Int, p int64, n int) *big.Int {
    if x.Sign() == 0 {
        return big.NewInt(1)
    }
    m, last := Valuation(x, p), 0
    for k := 1; k*m-(k-1)/int(p-1) < n; k++ {
        last = k
    }
    q := Pow(p, n)
    guard := Pow(p, n+last/int(p-1)+1)
    sum, power, fact, lost := big.NewInt(1), big.NewInt(1), big.NewInt(1), 0
    for k := 1; k <= last; k++ {
        power.Mul(power, x).Mod(power, guard)
        r := int64(k)
        for ; r%p == 0; r /= p {
            lost++
        }
        fact.Mul(fact, big.NewInt(r)).Mod(fact, q)
        term := new(big.Int).Quo(power, Pow(p, lost))
        sum.Add(sum, term.Mul(term, new(big.Int).ModInverse(fact, q)))
    }
    return sum.Mod(sum, q)
}
```
:::

Theo @eq:lcdv-denominators, ta có $l_n \leq \frac{n - 1}{p - 1}$, nên các số hạng với $n > T$ chia hết cho $p^N$, và bước 2 giữ đủ chữ số. Với $\mathbb{Q}_5$, $x = 5$ và $N = 100$, ta được $T = 131$ và $33$ chữ số thêm, trong khi lôgarit cần $2$. Phép thử của gói tính $\exp(\log u)$ và tìm lại được $u$ với $40$ chữ số.

::: pitfall pit:lcdv-precision (Những chữ số không có thật)
Nếu chỉ biết $u$ modulo $p^N$ thì ta chỉ biết $\log u$ modulo $p^N$, theo phần 2 của @thm:lcdv-log-exp. Với $p = 2$, điều này cần $N \geq 2$. Không có độ chính xác tính toán lớn hơn nào có thể cho nhiều hơn. Các chữ số thêm trong bước 2 là dành cho các lũy thừa $x^n$ của một số nguyên cố định $x$, chứ không phải cho các chữ số chưa biết của $u$.
:::

::: check chk:lcdv-classification
1. Một trường địa phương $K$ có trường thặng dư gồm $25$ phần tử, và $5$ khác $0$ trong $K$ và có định giá $3$. Bạn biết gì về $K$?
2. Bổ sung đầy đủ của $\mathbb{Q}(\sqrt[3]7)$ tại một iđêan nguyên tố nằm trên $7$ có đẳng cấu với $\mathbb{F}_7((t))$ không?
3. @alg:lcdv-log cần bao nhiêu số hạng và bao nhiêu chữ số thêm để tính $\log 4$ trong $\mathbb{Q}_3$ modulo $3^{10}$?
:::
