---
title: "Tính toán"
source: content/P8-high-dimensional-probability/05-entropy-method/09-lsi-computing.md
source_hash: "c0995d24"
translator: agent
reviewed_by: ""
---

Trên hình lập phương $\{-1, 1\}^n$, mọi đại lượng của chương này đều là các tổng hữu hạn. Một hàm là một bảng gồm $2^n$ số. Viết các đỉnh dưới dạng các số có $n$ bit. Khi đó đổi một dấu là đổi một bit.

::: algorithm alg:lsi-cube (Phương sai, entropy và các hiệu trên hình lập phương)
Đầu vào: các giá trị $f(x)$ tại $2^n$ đỉnh $x$ của hình lập phương.

1. Tính các trung bình $m_1$ của $f(x)$, $m_2$ của $f(x)^2$ và $q$ của $f(x)^2 \log f(x)^2$, với $0 \log 0 = 0$.
2. Tính trung bình $\Delta$ theo $x$ của $\sum_i (f(x) - f(x^{(i)}))^2$, trong đó $x^{(i)}$ là $x$ với bit thứ $i$ bị đổi.
3. Trả về $\operatorname{Var} f = m_2 - m_1^2$, $\operatorname{Ent}(f^2) = q - m_2 \log m_2$, và $\Delta$.
:::

Thuật toán cần khoảng $n 2^n$ phép tính.

```go file=examples/P8/entropy/entropy.go region=cube
// Cube takes the table of a function f on {-1, 1}^n. The bit i of an index x
// is 1 if the sign i is +1, so f has 2^n entries. It returns the variance of
// f, the entropy Ent(f^2), and the sum over i of the means of
// (f(x) - f(x with the sign i flipped))^2, all for the uniform law.
func Cube(f []float64) (variance, ent, energy float64) {
    size := float64(len(f))
    n := bits.Len(uint(len(f))) - 1
    var m1, m2, mlog float64
    for x, y := range f {
        m1 += y
        m2 += y * y
        mlog += XLogX(y * y)
        for i := 0; i < n; i++ {
            d := y - f[x^(1<<i)]
            energy += d * d
        }
    }
    m1, m2 = m1/size, m2/size
    return m2 - m1*m1, mlog/size - XLogX(m2), energy / size
}
```

Phần kiểm thử xác minh @eq:lsi-cube-poincare và @eq:lsi-cube với $600$ hàm ngẫu nhiên trên $\{-1, 1\}^8$. Bảng sau ứng với $n = 10$. Hàng cuối là hàm chỉ thị của một đỉnh, nhân với $32$.

| $f(\varepsilon)$ | $\operatorname{Var} f$ | cận $\frac14 \Delta$ | $\operatorname{Ent}(f^2)$ | cận $\frac12 \Delta$ |
| --- | --- | --- | --- | --- |
| $(\varepsilon_1 + \cdots + \varepsilon_n)/\sqrt n$ | $1$ | $1$ | $0.708$ | $2$ |
| $\lvert \varepsilon_1 + \cdots + \varepsilon_n \rvert / \sqrt n$ | $0.394$ | $1$ | $0.708$ | $2$ |
| $\varepsilon_1 \varepsilon_2 \cdots \varepsilon_n$ | $1$ | $10$ | $0$ | $20$ |
| $32 \cdot \mathbf{1}_{\varepsilon = (1, \ldots, 1)}$ | $0.999$ | $5$ | $6.931$ | $10$ |

Với phương sai, các hàm tuyến tính là trường hợp thuận lợi. Với entropy, hàm chỉ thị của một đỉnh cũng thuận lợi gần như vậy. Khi nhân với $2^{n/2}$, hàm này có entropy là $n \log 2$ và cận là $n$, nên thương là $\log 2 = 0.693$ với mọi $n$.

## So sánh các phương pháp

Các Chương 3 đến 5 cho bốn cách tìm một cửa sổ chứa $f(X)$ với xác suất ít nhất là $0.95$. Bảng sau cho nửa bề rộng của các cửa sổ này với bốn hàm. Cửa sổ nằm quanh kỳ vọng, hoặc quanh trung vị trong trường hợp khoảng cách lồi.

| Hàm | Hiệu bị chặn | Phép quay, @thm:cms-gauss | Khoảng cách lồi | Chương này | Mô phỏng |
| --- | --- | --- | --- | --- | --- |
| tổng của $10^4$ dấu, chia cho $100$ | $2.72$ | | $8.37$ | $2.72$ | $1.96$ |
| biến lớn nhất trong $1000$ biến Gauss | | $4.27$ | | $2.72$ | $0.7$ |
| xích dài nhất của $10^4$ điểm | $136$ | | $67.5$ | $38.9$ | $8$ |
| $\lambda_1$ của một ma trận cỡ $100 \times 100$ gồm các dấu | $193$ | | $11.8$ | $8.9$ | khoảng $1$ |

Một ô trống có nghĩa là phương pháp không áp dụng được. Các số trong bảng được lấy từ @thm:lsi-bounded-differences, @thm:cms-gauss, @thm:tcd-convex, @cor:tcd-increasing, @exr:tcd-eigenvalue, @thm:lsi-herbst và @thm:lsi-self-bounding. Với ma trận, khi một phần tử của ma trận đối xứng thay đổi, $\lambda_1$ thay đổi không quá $2$. Số $8.9$ được lấy từ bất đẳng thức Chebyshev. Trong @ex:lsi-eigenvalue với $K = 1$, một bản sao của một dấu bằng chính dấu đó với xác suất $\frac12$, nên cận cho phương sai là $4$ thay cho $8$.

Không có hàng nào mà một cận khác nhỏ hơn cận của chương này, nhưng trong ba hàng cuối mọi cận đều cách xa kết quả mô phỏng. Với ma trận và xác suất $0.99$, bất đẳng thức Chebyshev cho $20$, còn khoảng cách lồi cho $13.8$.

::: check chk:lsi-computing
Vì sao $\operatorname{Ent}(f^2)$ là cùng một số trong hai hàng đầu của bảng thứ nhất?
:::
