---
title: "Tính các sai số"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/09-anbv-computing.md
source_hash: "e3ac626c"
translator: agent
reviewed_by: ""
---

Các bảng của chương này cần các sai số của mọi lớp với mọi môđun $q \le Q$. Chỉ cần đi qua các số nguyên tố một lần là đủ.

## Mọi lớp cùng một lúc

::: algorithm alg:anbv-error-table (Các sai số với mọi môđun)
**Đầu vào:** các giới hạn $x$ và $Q$.

1. Với mỗi $q \le Q$, lập $q$ bộ đếm, mỗi lớp modulo $q$ một bộ đếm, tất cả đều bằng 0.
2. Với mỗi số nguyên tố $p \le x$ và mỗi $q \le Q$, cộng 1 vào bộ đếm của lớp $p \bmod q$ của $q$.
3. Với mỗi $q \le Q$, tính phần chia $s = \frac{\operatorname{li}(x)}{\varphi(q)}$. Với mỗi lớp $a$ nguyên tố cùng nhau với $q$, đặt $e_a$ là bộ đếm của nó trừ đi $s$. Tìm $\max_a |e_a|$, $\sum_a e_a$ và $\sum_a e_a^2$.

**Đầu ra:** ba số đó với mỗi $q \le Q$.
:::

Khối lượng tính toán là $Q \, \pi(x)$ phép chia, và bộ nhớ chứa $\frac{Q(Q + 1)}{2}$ bộ đếm. Với $Q = 3200$, đó là 5 triệu bộ đếm. Chương trình đổi chỗ hai vòng lặp trong Bước 2. Nó lưu các số nguyên tố và xử lý lần lượt từng $q$, nên chỉ cần các bộ đếm của một môđun. Nếu dùng các trọng số $\Lambda(n)$ cho các lũy thừa nguyên tố thay cho 1 cho các số nguyên tố, cùng hàm này cho các sai số của $\psi$.

```go file=examples/T3/average/errors.go region=table
// Errors returns the rows of the moduli q = 0, ..., Q. The row 0 is empty.
func Errors(s Sequence, Q int) []Row {
    rows := make([]Row, Q+1)
    for q := 1; q <= Q; q++ {
        sum := make([]float64, q)
        for i, n := range s.N {
            sum[n%uint32(q)] += s.Weight[i]
        }
        share := s.Main / float64(characters.Phi(q))
        for a := 1; a <= q; a++ {
            if characters.GCD(a, q) > 1 {
                continue
            }
            e := sum[a%q] - share
            if math.Abs(e) > rows[q].Largest {
                rows[q].Largest, rows[q].Class = math.Abs(e), a
            }
            rows[q].Total += e
            rows[q].Squares += e * e
        }
    }
    return rows
}
```

Số $\sum_a e_a$ là một phép thử cho chương trình. Theo phần tự kiểm tra trong @sec:anbv-opening, số này là $\pi(x) - \operatorname{li}(x) - \omega(q)$ với $q \le x$.

## Mức đo được

@fig:anbv-sum cho thấy tổng của các sai số lớn nhất như một hàm của $Q$. Tổng này đạt tới một tỉ lệ cho trước của $\pi(x)$ ở đâu? Gọi $Q_s$ là số $Q$ lớn nhất mà tổng không vượt quá $s \, \pi(x)$. Số $\frac{\log Q_s}{\log x}$ là một mức đo được với $x$ và $s$ này.

::: figure fig:anbv-sum {fig=t3-anbv-sum width=0.85}
Tổng của các sai số lớn nhất với $q \le Q$, chia cho $\pi(x)$. Nét liền: $x = 10^6$. Nét đứt: $x = 10^5$. Chấm chấm: $x = 10^4$. Đường nằm ngang là tỉ lệ $0.1$.
:::

| $x$ | $Q_s$ với $s = 0.05$ | $\frac{\log Q_s}{\log x}$ | $Q_s$ với $s = 0.1$ | $\frac{\log Q_s}{\log x}$ | $Q_s$ với $s = 0.2$ | $\frac{\log Q_s}{\log x}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $10^4$ | 4 | 0.151 | 10 | 0.250 | 28 | 0.362 |
| $10^5$ | 22 | 0.268 | 54 | 0.346 | 125 | 0.419 |
| $10^6$ | 79 | 0.316 | 198 | 0.383 | 482 | 0.447 |
| $10^7$ | 362 | 0.366 | 883 | 0.421 | 2218 | 0.478 |
| $10^8$ | 1634 | 0.402 | 4190 | 0.453 | 11224 | 0.506 |

Mức đo được tăng theo $x$. Giả sử tổng có độ lớn $\sqrt{xQ}$, sai khác các lôgarit, như với các sai số ngẫu nhiên. Khi đó $Q_s$ vào khoảng $x$ chia cho một lũy thừa của $\log x$, và mức đo được tiến tới 1. Với $x = 10^8$ và $s = 0.2$, nó đã lớn hơn $\frac12$. Không bảng nào có thể chứng minh một mức, vì một mức là một khẳng định về $x \to \infty$.

Hai dòng cuối là những lần chạy dài. Trong thư mục `examples`, lệnh `go test -v ./T3/average -run TestLevel -args -level 10000000` tốn khoảng một phút thời gian bộ xử lý. Dòng cuối cần `go test -v -timeout 3h ./T3/average -run TestLevel -args -level 100000000 -upto 11500`, và lệnh này tốn khoảng 11 phút thời gian bộ xử lý.

## Tổng theo các ước

::: algorithm alg:anbv-titchmarsh-sum (Tổng của số các ước của $p - 1$)
**Đầu vào:** một giới hạn $x$.

1. Tính $\tau(n)$ với mọi $n \le x$ theo từng khối, bằng một cái sàng tách ra các thừa số nguyên tố cho tới $\sqrt x$.
2. Lưu $\tau(n - 1)$ trong khi $n$ tăng dần. Nếu $\tau(n) = 2$, thì $n$ là một số nguyên tố, và ta cộng $\tau(n - 1)$ vào tổng.

**Đầu ra:** $\sum_{p \le x} \tau(p - 1)$.
:::

```go file=examples/T3/average/shifted.go region=titchmarsh
// ShiftedDivisors returns the sum of τ(p-1) over the primes p <= x.
func ShiftedDivisors(x int) int {
    sum, before := 0, 0 // before is τ(n-1)
    arith.Blocks(x, 1<<16, func(b *arith.Block) {
        for _, tau := range b.Tau {
            if tau == 2 {
                sum += before
            }
            before = tau
        }
    })
    return sum
}
```

Khối lượng tính toán là $O(x \log\log x)$. Biến `before` giữ giá trị của nó từ khối này sang khối tiếp theo. Với $x = 20$, kết quả là 31, như trong @sec:anbv-titchmarsh.

::: check chk:anbv-computing
1. Với $x = 10^6$ và $Q = 1000$, @alg:anbv-error-table thực hiện bao nhiêu phép chia?
2. Lớp của $p$ modulo $q$ nguyên tố cùng nhau với $q$, trừ các số nguyên tố $p \mid q$. Chương trình làm gì với các số nguyên tố này?
:::
