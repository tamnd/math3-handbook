---
title: "Tính toán"
source: content/P8-high-dimensional-probability/01-sub-gaussian/09-sgv-computing.md
source_hash: "51c9044b"
translator: agent
reviewed_by: ""
---

Với các tổng của những đồng xu, ta có thể tính đuôi chính xác rồi so sánh. Gói `examples/P8/tails` có các đuôi chính xác, các cận của chương này và chuẩn của các phân phối hữu hạn.

## Tính đuôi bằng lôgarit

Xác suất có 600 mặt ngửa là $\binom{1000}{600}\,2^{-1000}$. Hệ số nhị thức vào khoảng $10^{290}$, gần với số dấu phẩy động lớn nhất, và với 2000 lần tung thì nó tràn số. Vì vậy chương trình tính lôgarit của từng số hạng. Để cộng các số hạng, chương trình đưa số hạng lớn nhất ra ngoài:
$$ \log\sum_j e^{l_j} = L + \log\sum_j e^{l_j - L} , \qquad L = \max_j l_j . $$ {#eq:sgv-logsumexp}
Khi đó mỗi số hạng của tổng không vượt quá 1, và có một số hạng bằng 1.

::: algorithm alg:sgv-binomial-tail (Lôgarit của một đuôi nhị thức)
```go file=examples/P8/tails/tails.go region=logtail
// logSumExp returns log(sum of exp(l_j)) without overflow or underflow.
func logSumExp(l []float64) float64 {
    top := math.Inf(-1)
    for _, v := range l {
        top = math.Max(top, v)
    }
    if math.IsInf(top, -1) {
        return top
    }
    s := 0.0
    for _, v := range l {
        s += math.Exp(v - top)
    }
    return top + math.Log(s)
}

// logBinomial returns log P(S = k) for S with the law Bin(n, p), 0 < p < 1.
func logBinomial(n, k int, p float64) float64 {
    a, _ := math.Lgamma(float64(n + 1))
    b, _ := math.Lgamma(float64(k + 1))
    c, _ := math.Lgamma(float64(n - k + 1))
    return a - b - c + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p)
}

// LogBinomialTail returns log P(S >= k) for S with the law Bin(n, p).
func LogBinomialTail(n, k int, p float64) float64 {
    if k <= 0 {
        return 0
    }
    var l []float64
    for j := k; j <= n; j++ {
        l = append(l, logBinomial(n, j, p))
    }
    return logSumExp(l)
}
```
:::

Phần kiểm thử của gói so sánh kết quả cho 600 mặt ngửa với một tổng các số nguyên chính xác. Đuôi Poisson dùng cùng hàm này, và đuôi của phân phối khi bình phương với số bậc tự do chẵn là một tổng Poisson hữu hạn.

| phân phối và biến cố | chính xác | Bennett | Bernstein | Hoeffding |
| --- | --- | --- | --- | --- |
| 1000 đồng xu cân đối, ít nhất 600 mặt ngửa | $1.4 \cdot 10^{-10}$ | $6.9 \cdot 10^{-9}$ | $7.2 \cdot 10^{-9}$ | $2.1 \cdot 10^{-9}$ |
| 600 con xúc xắc, ít nhất 140 mặt sáu | $1.7 \cdot 10^{-5}$ | $2.0 \cdot 10^{-4}$ | $2.1 \cdot 10^{-4}$ | $4.8 \cdot 10^{-3}$ |
| Poisson với kỳ vọng 100, ít nhất 150 | $1.9 \cdot 10^{-6}$ | $2.0 \cdot 10^{-5}$ | $2.2 \cdot 10^{-5}$ | không có |

Bất đẳng thức Hoeffding tốt nhất với các đồng xu và kém nhất với các con xúc xắc.

## Tìm chuẩn bằng phương pháp chia đôi

Với một phân phối trên hữu hạn điểm, $F(s) = \mathbb{E}\exp(X^2/s^2)$ là một tổng hữu hạn, và nó giảm theo $s$. Nếu $m$ là giá trị lớn nhất của $|X|$ thì $F(2m) \le e^{1/4} < 2$, và chương trình bắt đầu với khoảng $(0, 2m]$.

::: algorithm alg:sgv-psi2 (Chuẩn của một phân phối hữu hạn bằng phương pháp chia đôi)
```go file=examples/P8/tails/tails.go region=psi2
// Psi2 returns the psi_2 norm of the law with the probability p[i] at x[i].
// It keeps lo below the norm and hi at or above it, and halves the interval.
func Psi2(x, p []float64) float64 {
    return orlicz(x, p, func(u float64) float64 { return u * u })
}

// Psi1 returns the psi_1 norm of the same law.
func Psi1(x, p []float64) float64 {
    return orlicz(x, p, func(u float64) float64 { return u })
}

// orlicz returns the least s with E exp(e(|X|/s)) <= 2.
func orlicz(x, p []float64, e func(float64) float64) float64 {
    m := 0.0
    for i := range x {
        if p[i] > 0 {
            m = math.Max(m, math.Abs(x[i]))
        }
    }
    if m == 0 {
        return 0
    }
    lo, hi := 0.0, 2*m // exp(e(1/2)) <= exp(1/2) < 2, so hi is large enough
    for range 60 {
        s := (lo + hi) / 2
        mean := 0.0
        for i := range x {
            if p[i] > 0 {
                mean += p[i] * math.Exp(e(math.Abs(x[i])/s))
            }
        }
        if mean <= 2 {
            hi = s
        } else {
            lo = s
        }
    }
    return hi
}
```
:::

Khi $s$ nhỏ, hàm mũ tràn số thành vô cực. Điều này không gây hại: vô cực lớn hơn 2. Với phân phối ba điểm, kết quả khớp với @eq:sgv-three-points. Có thể thay một phân phối có mật độ bằng một phân phối trên nhiều điểm: 2000 điểm cho chuẩn $0.7727$ của phân phối đều trên $[-1, 1]$.

::: check chk:sgv-computing
1. Vì sao chương trình không tính $1 - \mathbb{P}(H \le 599)$ bằng các số dấu phẩy động?
2. Hãy tính bằng tay chuẩn $\lVert \cdot \rVert_{\psi_2}$ của một biến có các giá trị $-1, 0, 1$, mỗi giá trị với xác suất $\frac{1}{3}$.
:::
