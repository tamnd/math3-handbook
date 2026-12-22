---
title: "Tính toán với các nhân"
source: content/N9-partial-differential-equations/04-green-poisson/08-pgn-computing.md
source_hash: "b1bfad8e"
translator: agent
reviewed_by: ""
---

## Tích phân Poisson trên mặt cầu

Trong $\mathbb{R}^3$, ta dùng độ cao $t$ và góc $\phi$ quanh trục, như với các trung bình của Chương 3. Các độ cao là các nút của một công thức Gauss-Legendre, công thức này chính xác với các đa thức bậc không quá $2m - 1$. Các góc cách đều nhau. Với các dữ kiện như dữ kiện ở mục mở đầu, vốn nhảy bậc tại độ cao $0$, ta dùng một công thức như vậy trên $[0, 1]$ và một công thức trên $[-1, 0]$.

::: algorithm alg:pgn-poisson-sphere (Tích phân Poisson trong hình cầu đơn vị của $\mathbb{R}^3$)
Đầu vào: một hàm $g$ trên mặt cầu đơn vị, một điểm $x$ với $|x| < 1$, và một số $m$. Đầu ra: một giá trị xấp xỉ của nghiệm tại $x$.

1. Tìm $m$ nút $h_i$ và các trọng số $w_i$ của công thức Gauss-Legendre trên $[0, 1]$. Các trọng số có tổng bằng $1$.
2. Với mỗi nút, với cả hai độ cao $t = \pm h_i$, và với các góc $\phi_j = \frac{\pi (j + 1/2)}{m}$, $0 \le j < 2m$, gọi $y$ là điểm $(\sqrt{1 - t^2} \cos\phi_j, \sqrt{1 - t^2} \sin\phi_j, t)$. Cộng $w_i \, g(y) \, \frac{1 - |x|^2}{|x - y|^3}$ vào tổng.
3. Chia tổng cho $4m$.
:::

```go file=examples/N9/green/green.go region=poisson

// Poisson returns Poisson's integral of g over the unit sphere at the point
// x with |x| < 1. It uses m heights in each half of the sphere and 2m angles.
func Poisson(g func(Point) float64, x Point, m int) float64 {
    heights, weights := gauss(m)
    top := 1 - dist2(x, Point{})
    sum := 0.0
    for i, h := range heights {
        for _, t := range []float64{h, -h} {
            s := math.Sqrt(1 - t*t)
            for j := range 2 * m {
                a := math.Pi * (float64(j) + 0.5) / float64(m)
                y := Point{s * math.Cos(a), s * math.Sin(a), t}
                d := dist2(x, y)
                sum += weights[i] * g(y) * top / (d * math.Sqrt(d))
            }
        }
    }
    return sum / float64(4*m)
}

```

Công thức @eq:pgn-hemisphere là một phép thử. Tại độ cao $\frac12$, giá trị đúng là $0.8291796$. Tại độ cao $0.95$, giá trị đúng là $0.9891$. Chương trình tìm được:

| $m$ | Độ cao $0.5$ | Sai số | Độ cao $0.95$ | Sai số |
| --- | --- | --- | --- | --- |
| $4$ | $0.8275043$ | $1.7 \cdot 10^{-3}$ | $0.2185$ | $7.7 \cdot 10^{-1}$ |
| $8$ | $0.8291785$ | $1.1 \cdot 10^{-6}$ | $0.4216$ | $5.7 \cdot 10^{-1}$ |
| $16$ | $0.8291796$ | $3.2 \cdot 10^{-13}$ | $0.7194$ | $2.7 \cdot 10^{-1}$ |
| $32$ | $0.8291796$ | $< 10^{-14}$ | $0.9463$ | $4.3 \cdot 10^{-2}$ |

::: pitfall pit:pgn-near-boundary (Gần mặt cầu)
Khi $x$ ở gần mặt cầu, nhân là một đỉnh nhọn hẹp có độ rộng khoảng $1 - |x|$. Một công thức có các điểm cách nhau xa hơn độ rộng này thì không nhìn thấy đỉnh nhọn. Một phép thử với $g = 1$ làm lộ ra lỗi này, vì kết quả phải bằng $1$. Với một điểm gần mặt cầu, hãy tính $u(x) = g(x_0) + \int K(x, y) (g(y) - g(x_0)) \, dS(y)$ với $x_0$ là điểm gần nhất trên mặt cầu. Khi đó đỉnh nhọn được nhân với một số nhỏ, như ở bước 4 của chứng minh @thm:pgn-poisson-ball.
:::

## Các điện tích ở ngoài miền

Với những miền khác, ta không có nhân, nhưng ta có thể bắt chước phương pháp ảnh. Ta đặt nhiều điện tích ở bên ngoài và chọn độ lớn của chúng sao cho thế khớp với dữ kiện trên biên. Đây là phương pháp nghiệm cơ bản [@fairweather1998].

::: algorithm alg:pgn-charges (Các điện tích ở ngoài miền)
Đầu vào: một miền bị chặn $U \subset \mathbb{R}^3$, một hàm $g$ trên $\partial U$, và các số $k < p$. Đầu ra: một hàm điều hòa trên $U$ gần với $g$ trên $\partial U$.

1. Chọn $k$ điểm $s_1, \dots, s_k$ trên một mặt bao quanh $\bar U$, và $p$ điểm $x_1, \dots, x_p$ trên $\partial U$.
2. Tìm các điện tích $q_1, \dots, q_k$ làm cho tổng bình phương các sai số $\sum_{j} q_j \Phi(x_i - s_j) - g(x_i)$ theo $i = 1, \dots, p$ là nhỏ nhất.
3. Trả về $v(x) = \sum_j q_j \Phi(x - s_j)$. Tính sai số lớn nhất $|v - g|$ tại nhiều điểm khác của $\partial U$.
:::

```go file=examples/N9/green/green.go region=charges

// Fit returns the charges q at the points sources for which the sum of the
// squares of the errors sum_j q[j] Phi(x, sources[j]) - g(x) over the
// points x is smallest.
func Fit(g func(Point) float64, points, sources []Point) []float64 {
    a := make([][]float64, len(points)) // the last column is g
    for i, x := range points {
        a[i] = make([]float64, len(sources)+1)
        for j, y := range sources {
            a[i][j] = Phi(x, y)
        }
        a[i][len(sources)] = g(x)
    }
    return leastSquares(a)
}

// Potential returns the potential at x of the charges q at sources.
func Potential(q []float64, sources []Point, x Point) float64 {
    sum := 0.0
    for j, y := range sources {
        sum += q[j] * Phi(x, y)
    }
    return sum
}

// MaxError returns the largest |u - g| over the points, where u is the
// potential of the charges.
func MaxError(g func(Point) float64, q []float64, sources, points []Point) float64 {
    worst := 0.0
    for _, x := range points {
        worst = math.Max(worst, math.Abs(Potential(q, sources, x)-g(x)))
    }
    return worst
}

```

Hàm `leastSquares` giải bài toán bằng các phép phản xạ. Các cột của ma trận gần như phụ thuộc tuyến tính, và hệ phương trình chuẩn sẽ làm mất một nửa số chữ số.

Kết quả tốt đến mức nào? Hàm $v$ điều hòa chính xác trên $U$ và trơn đến tận biên. Toàn bộ sai số nằm trên biên. Nếu $u$ là nghiệm thì theo @cor:plp-uniqueness
$$ \max_{\bar U} |v - u| = \max_{\partial U} |v - g| . $$ {#eq:pgn-error-bound}
Vậy bước 3 chặn sai số trên toàn miền, và ta không cần biết $u$. Một phương pháp dùng lưới bên trong $U$ không có chặn đơn giản như vậy. Nói cho chính xác, chương trình lấy giá trị lớn nhất trên một tập hữu hạn điểm, nên nó chỉ tìm được chặn này một cách xấp xỉ.

::: example ex:pgn-ellipsoid-green (Hàm Green của một ellipsoid)
Cho $U$ là ellipsoid có tâm $0$ và các bán trục $1$, $0.8$ và $0.6$. Theo @thm:pgn-regular, nó có một hàm Green, vì nó lồi. Với $a = (0.3, 0, 0)$, ta cần hàm $h_a$ có các giá trị $\Phi(y - a)$ trên biên. Ta đặt $k$ điện tích trên ellipsoid lớn gấp $1.7$ lần, với $4k$ điểm trên $\partial U$. Khi đó $G(a, b) = \Phi(b - a) - h_a(b)$. Ta làm tương tự với $b = (-0.2, 0.3, 0.1)$.

| $k$ | $G(a, b)$ | $G(b, a)$ | Sai số trên $\partial U$ với $a$ | với $b$ |
| --- | --- | --- | --- | --- |
| $50$ | $0.03992743$ | $0.03992109$ | $4.5 \cdot 10^{-3}$ | $3.2 \cdot 10^{-3}$ |
| $100$ | $0.03992668$ | $0.03992678$ | $9.7 \cdot 10^{-4}$ | $2.2 \cdot 10^{-3}$ |
| $200$ | $0.03992628$ | $0.03992628$ | $1.4 \cdot 10^{-4}$ | $6.2 \cdot 10^{-4}$ |

Hai giá trị này đến từ hai hệ phương trình khác nhau. Chúng trùng nhau đến ngày càng nhiều chữ số, đúng như tính đối xứng trong @prop:pgn-symmetry dự đoán. Thế khi không có biên là $\Phi(b - a) = 0.1345$. Mặt biên lạnh lấy đi $70$ phần trăm của thế này. Ở bên trong, sai số nhỏ hơn nhiều so với trên biên, vì các sai số trên biên có cả hai dấu và trung bình của chúng nhỏ.
:::

Các điện tích nên nằm ở đâu? Với hình cầu và một cực $a$, câu trả lời là điểm ảnh, và một điện tích là đủ. Nếu mặt chứa các điện tích nằm xa hơn điểm ảnh đó, thì không có điện tích nào với các số $q_j$ nhỏ có thể xấp xỉ tốt dữ kiện $\Phi(y - a)$. Thế của các điện tích điều hòa đến tận mặt đó, còn $h_a$ thì không. Nếu dữ kiện thác triển được thành một hàm điều hòa trên toàn không gian thì một mặt lớn hơn sẽ tốt hơn (@exr:pgn-ellipsoid-square).

::: check chk:pgn-computing
1. Công thức với $g = 1$ cho giá trị $0.23$ tại một điểm $x$ nào đó. Bạn kết luận được gì?
2. Trong @alg:pgn-charges, tại sao không được có điện tích nào nằm trong $\bar U$?
3. Sai số lớn nhất trên $\partial U$ là $2 \cdot 10^{-6}$. Bạn biết gì về sai số tại tâm?
:::
