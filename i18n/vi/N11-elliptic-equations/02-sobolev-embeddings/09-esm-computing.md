---
title: "Tính các hằng số"
source: content/N11-elliptic-equations/02-sobolev-embeddings/09-esm-computing.md
source_hash: "9c892390"
translator: agent
reviewed_by: ""
---

## Thương của một hàm xuyên tâm

Với một hàm xuyên tâm, hai chuẩn trong bất đẳng thức Sobolev là các tích phân theo $r$. Ta muốn so sánh nhiều hàm, kể cả một số hàm giảm chậm. Phép thế $r = e^s$ giúp ích theo hai cách. Các hàm dưới dấu tích phân giảm theo hàm mũ về cả hai phía của đường thẳng. Và phép thay đổi tỉ lệ, $u(r) \to u(tr)$, trở thành một phép tịnh tiến theo $s$. Vậy một công thức cầu phương với bước đều theo $s$ xử lý mọi tỉ lệ như nhau.

::: algorithm alg:esm-radial-quotient (Thương của một hàm xuyên tâm)
Đầu vào: một hàm xuyên tâm $u(r)$ cùng đạo hàm $u'(r)$, các số $n$ và $p < n$, một bước $\frac1m$ và một cận $s_0$. Đầu ra: $\lVert u \rVert_{L^{p^*}} / \lVert \nabla u \rVert_{L^p}$. Cộng $r^n |u(r)|^{p^*}$ và $r^n |u'(r)|^p$ trên các điểm $r = e^{i/m}$ với $|i| \le m s_0$. Nhân cả hai tổng với $\frac1m$ và với diện tích $n \omega_n$ của mặt cầu đơn vị, rồi lấy căn.
:::

```go file=examples/N11/embeddings/embeddings.go region=quotient
// RadialQuotient returns the norm of u in L^{p*}(R^n) divided by the norm of
// its gradient in L^p(R^n), for 1 <= p < n. It uses r = e^s and the
// trapezoidal rule in s with the step 1/m on [-span, span].
func RadialQuotient(u Radial, n int, p float64, m int, span float64) float64 {
    d := float64(n)
    q := d * p / (d - p)
    steps := int(span) * m
    var top, bottom float64
    for i := -steps; i <= steps; i++ {
        r := math.Exp(float64(i) / float64(m))
        w := math.Pow(r, d) / float64(m) // r^{n-1} dr = r^n ds
        top += w * math.Pow(math.Abs(u.U(r)), q)
        bottom += w * math.Pow(math.Abs(u.DU(r)), p)
    }
    area := d * BallVolume(n) // the area of the unit sphere
    return math.Pow(area*top, 1/q) / math.Pow(area*bottom, 1/p)
}
```

Với $m = 16$ và $s_0 = 40$, chương trình tìm được $0.42726$, $0.31219$ và $0.25983$ cho các hàm cực trị với $n = 3, 4, 5$. Kết quả này khớp với @eq:esm-best-constant tới chín chữ số thập phân. Trong $\mathbb{R}^3$, các hàm khác cho giá trị nhỏ hơn:

| Hàm | Thương | Hàm | Thương |
| --- | --- | --- | --- |
| $(1 + r^2)^{-1/2}$ | $0.42726$ | $(1 + r^{3/2})^{-1}$ | $0.42103$ |
| $(1 + r^2)^{-0.45}$ | $0.42599$ | $(1 + r^3)^{-1}$ | $0.37361$ |
| $(1 + r^2)^{-1}$ | $0.40619$ | $e^{-r}$ | $0.39421$ |
| $(1 + r^2)^{-3}$ | $0.37242$ | $e^{-r^2}$ | $0.35003$ |

Thương này không nhạy: bốn trong bảy hàm còn lại kém giá trị lớn nhất không quá $10$ phần trăm. Hàm số và các bản thay đổi tỉ lệ của nó cho cùng một số, sai khác không quá $10^{-9}$.

## Hằng số của một miền có hành lang

Với $p = 2$, hằng số tốt nhất trong @thm:esm-poincare-wirtinger là $\lambda^{-1/2}$, trong đó $\lambda$ là giá trị nhỏ nhất của $\int |\nabla u|^2 / \int u^2$ trên các hàm có trung bình $0$. Ta thay $U$ bằng một tập các ô vuông cạnh $h$, và thay $u$ bằng một giá trị cho mỗi ô. Năng lượng là tổng các bình phương $(u_a - u_b)^2$ trên mọi cặp ô có cạnh chung. Không cặp nào vắt qua biên, nên ở đó không có điều kiện nào được đặt ra.

::: algorithm alg:esm-dumbbell (Hằng số của một miền gồm các ô)
Đầu vào: các ô, cùng danh sách các ô kề của mỗi ô. Đầu ra: trị riêng nhỏ nhất $\lambda > 0$ của $(Lv)_a = h^{-2} \sum_{b \sim a} (v_a - v_b)$, trong đó $b$ chạy qua các ô kề của $a$, và một vectơ riêng. Bắt đầu với tọa độ $x_1$ của các ô. Lặp lại: trừ đi trung bình, chia cho chuẩn, và dùng phương pháp gradient liên hợp để giải $Lw = v$ với $w$ có trung bình $0$.
:::

```go file=examples/N11/embeddings/embeddings.go region=neumann
// FirstNeumann returns the least eigenvalue > 0 of minus the discrete
// Laplacian on c, and its eigenvector v, by steps of inverse iteration on the
// vectors of mean 0. Then 1/sqrt(lambda) is the constant of
// Poincaré-Wirtinger for p = 2.
func (c Cells) FirstNeumann(steps int) (lambda float64, v []float64) {
    v = append([]float64(nil), c.X...)
    center(v) // subtract the mean, then divide by the norm
    w := make([]float64, len(v))
    for k := 0; k < steps; k++ {
        v = c.solve(v) // the Neumann problem, by conjugate gradients
        center(v)
        c.apply(v, w)
        lambda = dot(v, w)
    }
    return lambda, v
}
```

Với hành lang có chiều rộng $1$, miền là một hình chữ nhật có các cạnh $3$ và $1$. Giá trị đúng là $\lambda = \frac{\pi^2}{9} = 1.0966$, và với $h = \frac{1}{32}$ chương trình có sai số nhỏ hơn $10^{-3}$. Với chiều rộng $w = \frac12$, nó cho $\lambda = 0.6501$, $0.6515$ và $0.6521$ khi $h = \frac{1}{32}$, $\frac{1}{64}$ và $\frac{1}{128}$. Vậy hằng số vào khoảng $1.24$. Hàm đơn giản của @ex:esm-dumbbell chỉ cho cận $\lambda \le \frac{4w}{2 + w/3} = 0.923$. @exr:esm-compute-dumbbell tiếp tục với những hành lang hẹp hơn.

::: check chk:esm-computing
Vì sao thương trong @alg:esm-radial-quotient không đổi khi thay $u(r)$ bằng $u(e^{1/m} r)$, nếu không kể hai đầu?
:::
