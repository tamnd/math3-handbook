---
title: "Tính các giá trị trung bình"
source: content/T3-analytic-number-theory/01-dirichlet-series/09-ands-computing.md
source_hash: "eb64801c"
translator: agent
reviewed_by: ""
---

Các bảng của chương này cần $\mu$, $\Lambda$ và $\tau$ với mọi $n$ tới $10^6$. [[sieve-of-eratosthenes|Sàng Eratosthenes]] lấy một số nguyên tố $p$ và đi qua các bội của nó. Một bảng cho cả khoảng cần bộ nhớ cỡ $x$, nên ta cắt khoảng thành các khối và xử lý từng khối một.

## Một cái sàng theo khối

Lấy khối từ 100 tới 106. Các số nguyên tố không vượt quá $\sqrt{106}$ là 2, 3, 5 và 7. Ta chia mỗi số cho các số nguyên tố này nhiều lần nhất có thể và ghi lại các số mũ. Phần còn lại là 1 hoặc một số nguyên tố, vì hai số nguyên tố lớn hơn $\sqrt{106}$ có tích lớn hơn 106.

| $n$ | 100 | 101 | 102 | 103 | 104 | 105 | 106 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| phần còn lại | 1 | 101 | 17 | 103 | 13 | 1 | 53 |
| $\tau(n)$ | 9 | 2 | 8 | 2 | 8 | 8 | 4 |
| $\mu(n)$ | 0 | $-1$ | $-1$ | $-1$ | 0 | $-1$ | 1 |

::: algorithm alg:ands-segmented-sieve (Sàng cho các hàm số học trên một khối)
**Đầu vào:** một khối $[u, v]$ và các số nguyên tố không vượt quá $\sqrt v$.

1. đặt $\operatorname{rest}(n) = n$, $\mu(n) = 1$, $\tau(n) = 1$ với $u \le n \le v$
2. với mỗi số nguyên tố $p \le \sqrt v$ và mỗi bội $n$ của $p$ trong khối
   | chia $\operatorname{rest}(n)$ cho $p$ nhiều lần nhất có thể, $e$ lần
   | nhân $\tau(n)$ với $e + 1$, và nhân $\mu(n)$ với $-1$ nếu $e = 1$, với 0 nếu $e \ge 2$
3. với mỗi $n$ có $q = \operatorname{rest}(n) > 1$, dùng thừa số $q^1$ theo cùng cách đó

**Đầu ra:** các giá trị của $\mu$ và $\tau$ trên khối. Chương trình cũng đếm các ước nguyên tố của $n$. Nếu chỉ có một ước nguyên tố $p$, thì $\Lambda(n) = \log p$, nếu không thì $\Lambda(n) = 0$.
:::

```go file=examples/T3/arith/sieve.go region=block
// SieveBlock returns the block of lo..hi, for 1 <= lo <= hi. The list primes
// must contain every prime up to the square root of hi, in increasing order.
func SieveBlock(lo, hi int, primes []int) *Block {
    b := newBlock(lo, hi)
    rest := make([]int, hi-lo+1) // the part of n that is not factored yet
    for i := range rest {
        rest[i] = lo + i
    }
    for _, p := range primes {
        if p*p > hi {
            break
        }
        for n := (lo + p - 1) / p * p; n <= hi; n += p {
            i, e := n-lo, 0
            for rest[i]%p == 0 {
                rest[i], e = rest[i]/p, e+1
            }
            b.multiply(i, p, e)
        }
    }
    for i, q := range rest {
        if q > 1 { // one prime factor above the square root of hi
            b.multiply(i, q, 1)
        }
    }
    return b
}
```

Với một khối có độ dài $L$, số lần đi qua ở bước 2 không vượt quá $\sum_{p \le \sqrt v} (\frac Lp + 1)$. Theo @thm:ands-mertens, tổng này là $L \log \log v + O(L + \sqrt v)$. Với $L$ cỡ $\sqrt x$, khối lượng tính toán cho mọi khối là $O(x \log \log x)$, và bộ nhớ là $O(\sqrt x)$.

Với chương trình này ta có $M(10^6) = 212$, trong đó $M(x) = \sum_{n \le x} \mu(n)$. Nếu các dấu của $\mu(n)$ do tung một đồng xu mà có, ta sẽ chờ đợi một tổng cỡ $\sqrt{607\,926} = 780$. Câu hỏi $M(x)$ nói chung nhỏ đến đâu là một dạng của giả thuyết Riemann (Chương 12).

## Hằng số Mertens

Công thức @eq:ands-mertens-constant là chính xác, nhưng chuỗi của nó hội tụ chậm. Nếu chỉ dùng các số nguyên tố không vượt quá $10^6$, sai số còn khoảng $3.4 \cdot 10^{-8}$. Ta có thể làm tốt hơn nhiều với các giá trị của $\zeta$ tại các số nguyên.

::: proposition prop:ands-mertens-series (Một chuỗi hội tụ nhanh cho B)
$$ B = \gamma + \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta(k) . $$ {#eq:ands-mertens-series}
Tổng quát hơn, cho $y \ge 1$ và $\zeta_y(k) = \zeta(k) \prod_{p \le y} (1 - p^{-k})$. Khi đó
$$ B = \gamma + \sum_{p \le y} \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) + \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta_y(k) . $$ {#eq:ands-mertens-series-y}
:::

::: proof
Công thức thứ nhất là trường hợp $y = 1$ của công thức thứ hai. Đặt $S(k) = \sum_{p > y} p^{-k}$ với $k \ge 2$. Tích Euler của $\zeta_y(k)$ chỉ có các số nguyên tố $p > y$, nên $\log \zeta_y(k) = \sum_{m \ge 1} \frac{S(mk)}{m}$, như trong @eq:ands-log-zeta. Khi đó
$$ \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta_y(k) = \sum_{k = 2}^\infty \sum_{m = 1}^\infty \frac{\mu(k)}{mk}\, S(mk) = \sum_{n = 2}^\infty \frac{S(n)}{n} \sum_{k \mid n,\ k \ge 2} \mu(k) = -\sum_{n = 2}^\infty \frac{S(n)}{n} . $$
Bước cuối đúng vì tổng của $\mu(k)$ theo mọi ước của $n \ge 2$ bằng 0, và ước $k = 1$ cho 1. Ta được đổi thứ tự lấy tổng vì tổng kép hội tụ tuyệt đối: $S(n) \le \zeta(n) - 1 \le 3 \cdot 2^{-n}$, và $n$ có không quá $n$ ước. Mặt khác
$$ \sum_{p > y} \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) = -\sum_{p > y} \sum_{n \ge 2} \frac{1}{n p^n} = -\sum_{n = 2}^\infty \frac{S(n)}{n} , $$
và mọi số hạng của tổng kép này có cùng một dấu. Vậy hai tổng bằng nhau, và @eq:ands-mertens-constant cho điều phải chứng minh.
:::

Ở đây $\zeta(n) - 1 \le 2^{-n} + \int_2^\infty t^{-n}\, dt = 2^{-n} \big( 1 + \frac{2}{n - 1} \big)$. Với $y = 1$, các số hạng tới $k = 7$ cho $0.5772 - 0.2489 - 0.0613 - 0.0073 + 0.0029 - 0.0012 = 0.2614$. Sai số khoảng $5 \cdot 10^{-5}$. Các số hạng giảm như $2^{-k}$. Khi đã tách riêng các số nguyên tố 2, 3, 5 và 7, các số hạng giảm như $11^{-k}$.

::: algorithm alg:ands-mertens-constant (Hằng số Mertens)
**Đầu vào:** một cận $y$ cho các số nguyên tố, một chỉ số cuối $K$ và một độ dài $n$ cho các tổng.

1. đặt $b = \sum_{m \le n} \frac1m - \log(n + \frac12)$, một giá trị gần đúng của $\gamma$
2. với mỗi số nguyên tố $p \le y$, cộng $\log(1 - \frac1p) + \frac1p$ vào $b$
3. với $k = 2, \dots, K$ có $\mu(k) \ne 0$
   | tính $z = \big( \sum_{m \le n} m^{-k} + \int_{n + 1/2}^\infty t^{-k}\, dt \big) \prod_{p \le y} (1 - p^{-k})$
   | cộng $\frac{\mu(k)}{k} \log z$ vào $b$

**Đầu ra:** $b$, một giá trị gần đúng của $B$.
:::

Ở bước 1, hàm $\frac1t$ lồi, nên $\frac1m < \int_{m - 1/2}^{m + 1/2} \frac{dt}{t}$ và giá trị tìm được lớn hơn $\gamma$. Hiệu không vượt quá $\frac{1}{24 n^2}$. Với $n = 10^5$, $y = 10$ và $K = 10$, sai số của chương trình là $4.5 \cdot 10^{-12}$, và gần như toàn bộ sai số đến từ bước 1. Vậy $B = 0.2614972128\ldots$

::: check chk:ands-computing
1. Dùng sàng theo khối bằng tay với $n = 120, 121, 122$. Bạn cần những số nguyên tố nào?
2. Vì sao chương trình chia $\operatorname{rest}(n)$ chứ không chỉ ghi lại rằng $p$ là ước của $n$?
3. Bạn cần bao nhiêu số hạng $k$ trong @eq:ands-mertens-series-y với $y = 1000$ để có sai số nhỏ hơn $10^{-12}$, nếu $\gamma$ là chính xác?
:::
