---
title: "Tính các trung bình và các số mũ"
source: content/N16-ergodic-theory/03-ergodic-theorems/09-bkh-computing.md
source_hash: "6eb51e94"
translator: agent
reviewed_by: ""
---

Một chương trình tính $A_N f(x)$ mắc ba sai số. Quỹ đạo bị sai, tổng bị làm tròn, và $N$ là hữu hạn. Chương 1 xử lý sai số thứ nhất bằng các quỹ đạo chính xác (@alg:mps-exact-orbit). @sec:bkh-speed cho thấy rằng không có cận tổng quát nào cho sai số thứ ba. Sai số thứ hai thì dễ loại bỏ.

Nếu tổng $s$ lớn hơn nhiều so với giá trị tiếp theo $v$, thì $s + v$ mất các bit cuối của $v$, mỗi lần đều như vậy và thường theo cùng một hướng. Tổng có bù của @alg:erg-average giữ các bit bị mất trong một số thứ hai $c$ và cộng chúng vào ở cuối.

```go file=examples/N16/averages/averages.go region=average
// Average returns the mean of f over the first n points of the orbit of x
// under step. The number c collects the rounding errors of the sum s.
func Average[T any](step func(T) T, f func(T) float64, x T, n int) float64 {
    s, c := 0.0, 0.0
    for i := 0; i < n; i++ {
        v := f(x)
        t := s + v
        if math.Abs(s) >= math.Abs(v) {
            c += (s - t) + v
        } else {
            c += (v - t) + s
        }
        s, x = t, step(x)
    }
    return (s + c) / float64(n)
}
```

Lấy $f(x) = 0.1$ tại mỗi điểm và $N = 10^8$. Tổng thông thường cho một trung bình có sai số $-1.9 \cdot 10^{-10}$, còn tổng có bù cho số $0.1$ không sai ở bit cuối cùng.

## Số mũ Lyapunov lớn nhất

Theo @cor:bkh-furstenberg-kesten số mũ lớn nhất của một tích ergodic là giới hạn của $\frac1n \log \lVert M^{(n)}(x) \rVert$ với hầu mọi $x$. Ta không thể nhân các ma trận rồi lấy lôgarit ở cuối. Với các ma trận của @ex:bkh-fibonacci và hạt giống $1$, một phần tử của tích lớn hơn số dấu phẩy động lớn nhất ở bước $5432$. Cách khắc phục là chia cho chuẩn ở mỗi bước và cộng dồn các lôgarit của các số chia.

::: algorithm alg:bkh-top-exponent (Số mũ Lyapunov lớn nhất)
Đầu vào: các ma trận $M_1, \dots, M_N$ cỡ $d \times d$, và một chuẩn cho ma trận.

1. Cho $W$ là ma trận đơn vị và $s = 0$.
2. Với $n = 1, \dots, N$ thay $W$ bởi $M_n W$ và đặt $r = \lVert W \rVert$. Nếu $r = 0$, xuất ra $-\infty$ và dừng. Nếu không, thay $s$ bởi $s + \log r$ và $W$ bởi $\frac1r W$.
3. Xuất ra $\frac sN$.
:::

Trong số học chính xác, đầu ra là $\frac1N \log \lVert M_N \cdots M_1 \rVert$. Sau bước $n$ ta có $M_n \cdots M_1 = r_1 \cdots r_n W$ với $\lVert W \rVert = 1$. Vậy $\log \lVert M_n \cdots M_1 \rVert = \log r_1 + \dots + \log r_n$. Mỗi bước tốn một phép nhân ma trận, và các phần tử của $W$ không bao giờ ra khỏi khoảng $[-1, 1]$ nếu chuẩn là giá trị tuyệt đối lớn nhất của một phần tử.

```go file=examples/N16/averages/averages.go region=top-exponent
// TopExponent returns (1/n) log |M_n ... M_1| for the matrices that next
// gives one after the other.
func TopExponent(next func() Matrix, n int) float64 {
    w, sum := Matrix{1, 0, 0, 1}, 0.0
    for i := 0; i < n; i++ {
        w = Mul(next(), w)
        r := Norm(w)
        if r == 0 {
            return math.Inf(-1)
        }
        sum += math.Log(r)
        for j := range w {
            w[j] /= r
        }
    }
    return sum / float64(n)
}
```

Bảng sau cho đầu ra với các ma trận Fibonacci ngẫu nhiên và ba hạt giống. Số cần so sánh là $\lambda = 0.12397\ldots$.

| $N$ | hạt giống $1$ | hạt giống $2$ | hạt giống $3$ |
| --- | --- | --- | --- |
| $10^2$ | $0.14205$ | $0.14498$ | $0.11279$ |
| $10^4$ | $0.12920$ | $0.12064$ | $0.12893$ |
| $10^6$ | $0.12447$ | $0.12402$ | $0.12387$ |

Một số như vậy tốt đến đâu nếu ta không biết $\lambda$? Hãy cắt một lần chạy dài thành các khối và coi kết quả của các khối là các phép đo độc lập. Ở đây $100$ khối gồm $10^5$ bước cho trung bình $0.12372$ với hạt giống $1$ và $0.12399$ với hạt giống $2$. Các [[standard-error|sai số chuẩn]] là $0.000105$ và $0.000108$. Trung bình thứ nhất thấp hơn $2.5$ sai số chuẩn so với $\lambda$. Theo phân phối chuẩn, một khoảng cách cỡ này hoặc lớn hơn xảy ra trong khoảng một trên $80$ lần chạy. Trung bình thứ hai chỉ cao hơn $0.1$ sai số chuẩn so với $\lambda$. Vậy một lần chạy không xác định được chữ số thứ tư.

::: pitfall pit:bkh-vector (Một vectơ thay cho ma trận)
Nhiều chương trình nhân một vectơ $v$ và tính $\frac1N \log \lVert M^{(N)} v \rVert$. Số này nhiều nhất là $\frac1N \log \lVert M^{(N)} \rVert + \frac1N \log \lVert v \rVert$, và nó có thể nhỏ hơn mãi mãi. Với ma trận hằng có các hàng $(2, 0)$ và $(0, \frac12)$ và $v = (0, 1)$, kết quả là $- \log 2$, nhưng $\lambda = \log 2$. Với một vectơ xuất phát ngẫu nhiên, ở đây điều này có xác suất $0$.
:::

::: check chk:bkh-computing
1. Hàm $f$ có các giá trị $\pm 1$. Tổng thông thường của các giá trị của nó có mắc sai số làm tròn khi $N \le 10^{15}$ không?
2. Khi mọi ma trận đều trực giao và chuẩn là chuẩn toán tử, @alg:bkh-top-exponent làm gì?
3. Vì sao cách chọn chuẩn không làm thay đổi giới hạn của đầu ra?
:::
