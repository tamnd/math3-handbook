---
title: "Tính các số nguyên tố theo từng lớp"
source: content/T3-analytic-number-theory/05-primes-in-progressions/09-anpr-computing.md
source_hash: "c03fae77"
translator: agent
reviewed_by: ""
---

## Đếm

Cái sàng của Chương 1 xử lý từng khối một, nên chỉ cần ít bộ nhớ. Ta chỉ thêm một bộ đếm cho mỗi lớp.

::: algorithm alg:anpr-class-count (Số nguyên tố theo từng lớp)
**Đầu vào:** các số nguyên $x \ge 1$ và $q \ge 1$, và độ dài khối $H$.

1. tìm các số nguyên tố không vượt quá $\sqrt x$, và đặt $C(a) = 0$ với $0 \le a < q$
2. với mỗi khối $[u, v]$ có độ dài $H$ từ 1 tới $x$
   | tính $\tau(n)$ với $u \le n \le v$ bằng @alg:ands-segmented-sieve
   | với mỗi $n$ trong khối có $\tau(n) = 2$, cộng 1 vào $C(n \bmod q)$

**Đầu ra:** $C(a) = \pi(x; q, a)$ với $0 \le a < q$.
:::

```go file=examples/T3/progressions/count.go region=count
// EachPrime calls f for the primes up to x in increasing order.
func EachPrime(x int, f func(p int)) {
    arith.Blocks(x, 1<<16, func(b *arith.Block) {
        for i, tau := range b.Tau {
            if tau == 2 { // a prime has two divisors
                f(b.Lo + i)
            }
        }
    })
}

// ClassCount returns the counts π(x; q, a) for a = 0, ..., q-1.
func ClassCount(x, q int) []int {
    count := make([]int, q)
    EachPrime(x, func(p int) { count[p%q]++ })
    return count
}
```

Số bước là $O(x \log\log x)$ cho cái sàng và không phụ thuộc vào $q$, còn bộ nhớ là $O(\sqrt x + H + q)$. Một phép kiểm tra tốt là tổng của mọi $C(a)$ với $\gcd(a, q) = 1$. Tổng này phải bằng $\pi(x)$ trừ đi số các số nguyên tố $p \le x$ là ước của $q$. Giá trị $\pi(x)$ lấy từ @alg:anpt-prime-count.

## Lớp dẫn đầu

Cuộc đua của @sec:anpr-races xét các số đếm sau mỗi số nguyên tố. Một chương trình ngây thơ sẽ lưu tất cả chúng. Thật ra chỉ cần giữ lại lớp dẫn đầu gần nhất. Hàm `RunRace` trong tệp `race.go` làm việc này.

::: algorithm alg:anpr-race (Mọi lần thay đổi lớp dẫn đầu)
**Đầu vào:** một số nguyên $x$, một môđun $q$ và một danh sách các lớp modulo $q$.

1. đặt $C(a) = 0$ với mỗi lớp của danh sách, và lúc đầu chưa có lớp dẫn đầu gần nhất
2. với mỗi số nguyên tố $p \le x$ theo thứ tự tăng, nếu lớp $a$ của nó có trong danh sách
   | cộng 1 vào $C(a)$, và tìm số đếm lớn nhất
   | nếu có từ hai lớp trở lên cùng có số đếm lớn nhất, ghi một lần hòa và chuyển sang số nguyên tố tiếp theo
   | nếu chỉ một lớp $b$ có số đó, cộng 1 vào số các số nguyên tố mà tại đó $b$ dẫn đầu
   | nếu $b$ không phải là lớp dẫn đầu gần nhất, ghi lại $(p, b)$, và lấy $b$ làm lớp dẫn đầu gần nhất

**Đầu ra:** danh sách các cặp $(p, b)$, số các số nguyên tố của mỗi lớp dẫn đầu, và số lần hòa.
:::

Với $q = 4$ và $x = 10^6$, danh sách có 49 mục. Nó bắt đầu bằng $(3, 3)$, $(26\,861, 1)$, $(26\,879, 3)$, $(616\,841, 1)$ và $(617\,039, 3)$.

## Các hằng số

Một tổng theo các số nguyên tố không vượt quá $x = 10^5$ chỉ cho $B(q, a)$ với sai số khoảng $3 \cdot 10^{-4}$. Cũng như với hằng số Mertens trong @prop:ands-mertens-series, các giá trị của các hàm L tại các số nguyên tốt hơn nhiều.

Lấy $\chi \ne \chi_0$ và $s > 1$. Đặc trưng $\chi^k$ có giá trị $\chi(p)^k$ tại $p$. Theo @eq:anpr-log-l
$$ \sum_{k = 1}^\infty \frac{\mu(k)}{k} \log L(ks, \chi^k) = \sum_p \sum_{n = 1}^\infty \frac{\chi(p)^n}{n\, p^{ns}} \sum_{k \mid n} \mu(k) = \sum_p \frac{\chi(p)}{p^s} . $$ {#eq:anpr-moebius-log}
Thứ tự lấy tổng không quan trọng, vì tổng kép hội tụ tuyệt đối, như trong chứng minh của @prop:ands-mertens-series. Bây giờ cho $s \to 1$. Với $k \ge 2$ ta có $|\log L(ks, \chi^k)| \le \sum_{n \ge 2} n^{-k} \le 3 \cdot 2^{-k}$, nên các số hạng với $k \ge 2$ hội tụ đều. Số hạng với $k = 1$ có giới hạn theo chứng minh của @prop:anpr-reduction, và ta gọi giới hạn này là $\log L(1, \chi)$. Chuỗi $\sum \frac{\chi(p)}{p}$ hội tụ (@exr:anpr-chi-sum), nên theo @thm:ands-convergence vế phải tiến tới giá trị của chuỗi này. Từ đó ta được
$$ \sum_p \frac{\chi(p)}{p} = \sum_{k = 1}^\infty \frac{\mu(k)}{k} \log L(k, \chi^k) . $$ {#eq:anpr-prime-sum}

Để các số hạng nhỏ hơn, ta tách riêng các số nguyên tố $p \le y$. Các số hạng $\frac{\chi(p)}{p}$ của chúng được cộng từng số một, và $L(k, \chi^k)$ được chia cho các thừa số Euler của chúng. Khi đó lôgarit của phần còn lại có độ lớn khoảng $y^{1 - k}$. Chương trình dùng $y = 100$ và $k \le 20$. Nó lấy lôgarit có phần ảo trong $(-\pi, \pi]$. Với $k \ge 2$ đây là lôgarit đúng, vì chuỗi nhỏ hơn 1. Với $k = 1$ nó có thể lệch một bội của $2\pi i$, và phép thử so sánh kết quả với một tổng trực tiếp theo các số nguyên tố.

Bây giờ ta cộng theo các đặc trưng. Theo tính trực giao, với $\gcd(a, q) = 1$
$$ B(q, a) = \frac{1}{\varphi(q)} \Big( B - \sum_{p \mid q} \frac1p + \sum_{\chi \ne \chi_0} \overline{\chi(a)} \sum_p \frac{\chi(p)}{p} \Big) . $$ {#eq:anpr-b-formula}
Ở đây $B = 0.2614972128\ldots$ là hằng số Mertens.

| $q$ | $a$ | $B(q, a)$ | $q$ | $a$ | $B(q, a)$ |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | $-0.35689048$ | 5 | 3 | $0.13865040$ |
| 3 | 2 | $0.28505436$ | 5 | 4 | $-0.26441522$ |
| 4 | 1 | $-0.28674206$ | 8 | 1 | $-0.28641774$ |
| 4 | 3 | $0.04823927$ | 8 | 3 | $0.16232335$ |
| 5 | 1 | $-0.20883445$ | 8 | 5 | $-0.00032432$ |
| 5 | 2 | $0.39609648$ | 8 | 7 | $-0.11408408$ |

Tổng của lớp 2 modulo 5 bắt đầu bằng $\frac12$, và lớp này có hằng số lớn nhất trong bảng. Để kiểm tra, ta có $B(8, 1) + B(8, 5) = B(4, 1)$.

## Mọi giá trị tại 1

Để tìm $L(1, \chi)$ với mọi đặc trưng modulo $q$, ta dùng @alg:anch-l-value tại $s = 1$. Các tổng của thuật toán này ứng với các số $\frac aq$ không phụ thuộc vào $\chi$, nên chỉ cần tính chúng một lần. Với $q = 5$, ta được $0.864806 \pm 0.204153 i$ và $0.430409$.

::: check chk:anpr-computing
1. Vì sao @alg:anpr-class-count tìm thấy số nguyên tố 2 trong lớp 2 với $q = 4$, và vì sao số này không tham gia cuộc đua?
2. Dùng bảng để kiểm tra rằng tổng của mọi $B(5, a)$ là $B - \frac15$.
3. Viết ba số hạng đầu tiên khác 0 của @eq:anpr-prime-sum với $\chi_{-4}$. Những hàm L nào xuất hiện?
:::
