---
title: "Tính toán"
source: content/N13-harmonic-analysis/05-littlewood-paley/09-hlp-computing.md
source_hash: "e1d78e51"
translator: agent
reviewed_by: ""
---

## Các mảnh của một hàm được lấy mẫu

Cho một chương trình biết các giá trị $f(\frac in)$, $0 \le i < n = 2^m$, của một hàm có chu kỳ $1$. Ta dùng các ký hiệu của @eq:hlp-circle-pieces.

::: algorithm alg:hlp-pieces (Các mảnh bằng biến đổi Fourier nhanh)
Đầu vào: các giá trị $f(\frac in)$ với $0 \le i < n = 2^m$.

1. Tính biến đổi Fourier rời rạc $c_k$ của các giá trị, chia cho $n$. Trung bình là $c_0$.
2. Với $0 \le j < m$ nhân $c_k$ với $\hat\psi(2^{-j} k)$ khi $|k| \le \frac n2$, ở đó $c_{-k} = c_{n-k}$.
3. Biến đổi ngược cho $\Delta_j f(\frac in)$.
:::

```go file=examples/N13/pieces/pieces.go region=pieces
FFT(c, false)
mean = real(c[0])
for scale := 1; scale < n; scale *= 2 { // scale = 2^j
    d := make([]complex128, n)
    for k := 1; k < 2*scale && k <= n/2; k++ {
        s := complex(Symbol(float64(k)/float64(scale)), 0)
        d[k], d[n-k] = s*c[k], s*c[n-k]
    }
    FFT(d, true)
    p = append(p, realParts(d))
}
```

Theo @eq:hlp-telescope tổng của $m$ ký hiệu là $\hat\Phi(2^{1-m} k) - \hat\Phi(2k)$. Với $1 \le |k| \le \frac n2 = 2^{m-1}$ tổng này là $1$. Vậy tổng của trung bình và các mảnh bằng đúng các mẫu, không kể sai số làm tròn. Phép kiểm tra tìm được sai số không quá $10^{-12}$ với $n = 2^{14}$. Chi phí của $m + 1$ phép biến đổi là $O(n \log^2 n)$.

Nếu các hệ số Fourier của $f$ khả tổng tuyệt đối, thì $c_k$ là tổng của các hệ số đúng tại $k, k \pm n, k \pm 2n, \dots$. Với một hàm có một điểm kỳ dị như $|x|^\gamma$ các hệ số có độ lớn $|k|^{-1-\gamma}$. Vậy mỗi $c_k$ có sai số khoảng $n^{-1-\gamma}$, và $\Delta_j f$ có sai số không quá khoảng $2^j n^{-1-\gamma}$. So với độ lớn của mảnh, sai số này là
$$ \frac{2^j \, n^{-1-\gamma}}{2^{-j\gamma}} = \Big( \frac{2^j}{n} \Big)^{1+\gamma} . $$ {#eq:hlp-aliasing}
Sai số lớn trong một ít quãng tám cuối, và nhỏ trong các quãng tám khác.

## Số mũ từ hệ số góc

Theo @thm:hlp-holder, với $0 < \gamma < 1$ một hàm bị chặn thuộc $C^{0,\gamma}$ nếu các điểm $(j, \log_2 \lVert \Delta_j f \rVert_\infty)$ luôn nằm dưới một đường thẳng có hệ số góc $-\gamma$. Vậy ta khớp một đường thẳng.

::: algorithm alg:hlp-exponent (Số mũ Hölder)
Đầu vào: các số $y_j = \max_i |\Delta_j f(\frac in)|$, và một miền $a \le j \le b$.

1. Khớp một đường thẳng với các điểm $(j, \log_2 y_j)$, $a \le j \le b$, bằng bình phương tối thiểu.
2. Số mũ là số đối của hệ số góc. Với các phần dư $e_j$ và trung bình $\bar j$ của $N$ số $j$, sai số chuẩn của nó là căn của $\sum e_j^2 \big/ \big( (N - 2) \sum (j - \bar j)^2 \big)$.
:::

Miền này bỏ các mảnh đầu tiên, vì chúng thấy cả chu kỳ, và bỏ các mảnh cuối cùng (@eq:hlp-aliasing).

::: example ex:hlp-exponents (Bốn số mũ)
Với $n = 2^{16}$ điểm và miền $3 \le j \le 10$ chương trình tìm được

| Hàm | Số mũ | Sai số chuẩn | Giá trị đúng |
|---|---|---|---|
| $\lvert \sin \pi x \rvert^{1/2}$ | $0.4984$ | $0.0006$ | $\frac12$ |
| $\lvert \sin \pi x \rvert$ | $1.0005$ | $0.0003$ | $1$ |
| $\operatorname{sgn} \sin 2\pi x$ | $-0.0001$ | $0.0002$ | $0$ |
| $\sum_{j=1}^{15} 2^{-j/2} \cos(2\pi 2^j x)$ | $0.5000$ | $0.0000$ | $\frac12$ |

Trong hàng cuối mỗi mảnh là một số hạng của tổng, và phép khớp là chính xác. Hàm đầu tiên và hàm cuối cùng có cùng số mũ. Nhưng hàm đầu tiên trơn trừ tại các số nguyên, còn với hàm cuối cùng các mảnh lớn như nhau ở gần mọi điểm.
:::

Sai số chuẩn chỉ đo các điểm thẳng hàng đến mức nào: trong hàng đầu tiên sai số thật lớn hơn hai lần sai số chuẩn. Với $j \le 14$ cùng phép khớp đó cho $0.4537$ ở hàng này, vì @eq:hlp-aliasing không nhỏ với các mảnh cuối cùng. Hữu hạn mẫu không bao giờ chứng minh được rằng một hàm thuộc $C^{0,\gamma}$.

::: check chk:hlp-computing
1. Những mảnh nào của các mẫu khác $0$ nếu $f$ là hằng? Những mảnh nào khác $0$ nếu $f(\frac in) = (-1)^i$?
2. Đại lượng @eq:hlp-aliasing lớn đến mức nào với $\gamma = \frac12$, $n = 2^{16}$ và $j = 10$?
3. Với $\lvert \sin \pi x \rvert^{3/2}$ chương trình tìm được một số mũ gần $\frac32$. Hàm này có thuộc $C^{0,3/2}$ không?
:::
