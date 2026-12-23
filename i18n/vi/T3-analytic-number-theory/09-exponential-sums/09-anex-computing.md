---
title: "Tính các tổng mũ"
source: content/T3-analytic-number-theory/09-exponential-sums/09-anex-computing.md
source_hash: "056306b8"
translator: agent
reviewed_by: ""
---

Trong một tổng gồm một triệu số hạng $e(n^2\alpha)$, có bao nhiêu chữ số là đúng?

## Hai sai số

Một số `float64` có 53 chữ số nhị phân. Với $n = 10^6$, số $n^2\alpha$ vào khoảng $10^{12}$, nên 40 chữ số được dùng cho phần nguyên, và chỉ còn 13 chữ số cho pha. Vì vậy ta rút gọn modulo 1 trước khi làm tròn. Ta lưu $\alpha$ modulo 1 dưới dạng một số nguyên $A$ với $\frac{A}{2^{64}} \le \alpha < \frac{A + 1}{2^{64}}$. Tích của các số nguyên 64 bit không dấu được tính modulo $2^{64}$, và đó chính là phép rút gọn modulo 1. Vậy sai số duy nhất của $n^2 A$ là sai số của $A$ nhân với $n^2$. Sai số này không vượt quá $n^2 \cdot 2^{-64}$, tức là nhỏ hơn $6 \cdot 10^{-8}$ với $n \le 10^6$. Với các số nguyên tố $p \le 10^6$, sai số của $p\alpha$ nhỏ hơn $6 \cdot 10^{-14}$.

Sai số thứ hai đến từ các phép cộng. Mỗi phép cộng có thể làm mất nửa đơn vị ở chữ số cuối cùng của tổng riêng. Chương trình lưu lại phần bị mất và cộng nó vào ở cuối.

```go file=examples/T3/exponential/sums.go region=sum
func twoSum(a, b, lost float64) (sum, newLost float64) {
    sum = a + b
    if math.Abs(a) >= math.Abs(b) {
        return sum, lost + ((a - sum) + b)
    }
    return sum, lost + ((b - sum) + a)
}
```

::: algorithm alg:anex-prime-sum (Một tổng theo các số nguyên tố)
**Đầu vào:** một số nguyên $N \ge 2$ và $A = \lfloor 2^{64} \{\alpha\} \rfloor$.

1. Chạy một sàng theo từng khối trên các số nguyên tới $N$.
2. Với mỗi số nguyên tố $p$, tính $B = pA$ modulo $2^{64}$, và lấy $y = B \, 2^{-64}$, hoặc $y - 1$ nếu $y \ge \frac12$.
3. Cộng $\log p \cdot (\cos 2\pi y + i \sin 2\pi y)$ vào tổng, và lưu lại phần bị mất.

**Đầu ra:** tổng của $\log p \; e(p\alpha)$ với $p \le N$.
:::

```go file=examples/T3/exponential/sums.go region=prime-sum
// PrimeSum returns the sum of log p * e(p a) over the primes p <= N.
func PrimeSum(N int, a Angle) complex128 {
    var s Sum
    arith.Blocks(N, 1<<16, func(b *arith.Block) {
        for i := range b.Mu {
            if n := b.Lo + i; b.Omega[i] == 1 && b.Mu[i] == -1 { // n is a prime
                s.Add(complex(b.Lambda[i], 0) * (Angle(n) * a).E())
            }
        }
    })
    return s.Value()
}
```

Hàm `arith.Blocks` là của Chương 1.

## Các phân số tốt

Các định lý cần một phân số $\frac aq$ gần $\alpha$, với $q$ nằm trong một phạm vi tốt. Thuật toán Euclid cho $2^{64}$ và $A$ cho các phân số hội tụ của $\frac{A}{2^{64}}$. Với $q < 2^{21}$, chúng thỏa mãn $|\alpha - \frac aq| \le \frac{1}{q^2}$. Các mẫu số ứng với $\sqrt2$ là $1, 2, 5, 12, 29, 70, 169, 408, 985, \dots$ Nếu danh sách này có một khoảng trống lớn, thì có những $N$ mà không có $q$ nào tốt.

## Các độ dài trong đồng nhất thức Vaughan

Sau đây là độ lớn của bốn tổng trong @alg:anex-vaughan-split với $\alpha = \frac{\sqrt5 - 1}{2}$ và $N = 10^6$. Tổng của chúng có độ lớn 2855.5.

| $U = V$ | thứ nhất | thứ hai | thứ ba | thứ tư |
| --- | --- | --- | --- | --- |
| 30 | 3.6 | 89.3 | 552.8 | 3302.3 |
| 100 | 13.2 | 554.2 | 1991.5 | 1120.9 |
| 251 | 36.8 | 771.9 | 1447.7 | 1616.5 |
| 1000 | 63.3 | 3778.9 | 4120.4 | 0.0 |

Ở đây $251 = \lfloor N^{2/5} \rfloor$ là cách chọn trong chứng minh của @thm:anex-vinogradov. Với $U = V = 1000$, tổng loại II rỗng, vì $mk > UV = N$. Khi đó hai tổng loại I dài hơn, và mỗi tổng này lớn hơn tổng chung.

::: check chk:anex-computing
1. Sai số của $n^2 A$ lớn đến mức nào với $n = 10^8$? Phương pháp này có còn đủ tốt không?
2. Vì sao ta có thể thử một chương trình cho @alg:anex-vaughan-split mà không cần biết tổng theo các số nguyên tố?
:::
