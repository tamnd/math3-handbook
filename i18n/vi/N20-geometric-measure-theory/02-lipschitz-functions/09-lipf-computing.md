---
title: "Tính toán"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/09-lipf-computing.md
source_hash: "e0f3811c"
translator: agent
reviewed_by: ""
---

Với hữu hạn điểm dữ liệu, công thức McShane đã là một chương trình. Định lý Kirszbraun cho một bài toán nhỏ về các hình cầu với mỗi điểm mới.

## Hai mở rộng

::: algorithm alg:lipf-mcshane (Mở rộng lớn nhất và mở rộng nhỏ nhất)
Đầu vào: các điểm $a_1, \dots, a_k$, các giá trị thực $f_1, \dots, f_k$, một số $L$ không nhỏ hơn hằng số của dữ liệu, và một điểm $x$. Đầu ra: $F^+(x)$ và $F^-(x)$.

1. Bắt đầu với $p = \infty$ và $q = -\infty$.
2. Với $i = 1, \dots, k$, thay $p$ bằng số nhỏ hơn trong hai số $p$ và $f_i + L|x - a_i|$, và thay $q$ bằng số lớn hơn trong hai số $q$ và $f_i - L|x - a_i|$.
3. Trả về $p$ và $q$.
:::

```go file=examples/N20/lipschitz/lipschitz.go region=mcshane
// Constant is the smallest Lipschitz constant of the values f at the points a.
func Constant(a [][]float64, f []float64) float64 {
    c := 0.0
    for i := range a {
        for j := range i {
            c = math.Max(c, math.Abs(f[i]-f[j])/Dist(a[i], a[j]))
        }
    }
    return c
}

// Extend returns the values at x of the largest and of the smallest extension
// with the constant l.
func Extend(a [][]float64, f []float64, l float64, x []float64) (hi, lo float64) {
    hi, lo = math.Inf(1), math.Inf(-1)
    for i := range a {
        d := l * Dist(x, a[i])
        hi = math.Min(hi, f[i]+d)
        lo = math.Max(lo, f[i]-d)
    }
    return hi, lo
}
```

Nếu dữ liệu đến từ một hàm $F$ có hằng số $L$, thì $F(x)$ nằm giữa hai số này. Trung bình cộng $\frac12 (F^+(x) + F^-(x))$ có sai số không quá $\frac12 (F^+(x) - F^-(x))$. Không giá trị nào khác có cận tốt hơn, vì $F$ có thể bằng mỗi mở rộng trong hai mở rộng đó. Với dữ liệu của @ex:lipf-three-points và $x = 2$, chương trình trả về $1$ và $0$, nên dự đoán tốt nhất là $\frac12$.

Hằng số của dữ liệu chỉ là một cận dưới cho hằng số của $F$. Nếu bạn dùng một số $L$ quá nhỏ, $F$ có thể ra khỏi miền giữa hai mở rộng.

## Một bước của định lý Kirszbraun

Cho dữ liệu là $x_i \mapsto y_i$ với hằng số $L$, và cho $x$ là một điểm mới. Chứng minh của @lem:lipf-balls tìm điểm $y$ làm cho một giá trị lớn nhất trở nên nhỏ nhất.

::: algorithm alg:lipf-ball-step (Giá trị tại một điểm mới)
Đầu vào: các điểm $y_1, \dots, y_k$ của mặt phẳng và các bán kính $r_i = L|x - x_i| > 0$. Đầu ra: điểm $p$ có giá trị nhỏ nhất $\lambda$ của $M(p) = \max_i \frac{|p - y_i|}{r_i}$.

1. Với $s$ cố định, cho $m(s)$ là giá trị nhỏ nhất của $M(s, t)$ theo $t$. Tìm nó bằng cách cắt bỏ một phần ba của một đoạn trong mỗi vòng.
2. Tìm giá trị nhỏ nhất của $m$ theo $s$ bằng cùng cách đó.
:::

Phương pháp này đúng vì $M$ là giá trị lớn nhất của các hàm lồi, nên $M$ và $m$ lồi. Nếu $g(c) \le g(d)$ với một hàm lồi $g$ và $c < d$, thì $g$ đạt giá trị nhỏ nhất tại một điểm ở bên trái $d$.

```go file=examples/N20/lipschitz/lipschitz.go region=ball
// BallStep finds the point p of the plane with the smallest value lambda of
// the largest quotient |p - y[i]| / r[i], for radii r[i] > 0.
func BallStep(y [][]float64, r []float64) (p []float64, lambda float64) {
    size := 0.0
    for i := range y {
        size = math.Max(size, math.Hypot(y[i][0], y[i][1]))
    }
    value := func(p []float64) float64 {
        m := 0.0
        for i := range y {
            m = math.Max(m, Dist(p, y[i])/r[i])
        }
        return m
    }
    best := func(s float64) float64 {
        return shrink(-size, size, func(t float64) float64 { return value([]float64{s, t}) })
    }
    s := shrink(-size, size, func(s float64) float64 { return value([]float64{s, best(s)}) })
    p = []float64{s, best(s)}
    return p, value(p)
}

// shrink finds a minimum of a convex function g on [a, b]. Each round cuts off
// a third of the interval.
func shrink(a, b float64, g func(float64) float64) float64 {
    for range 90 {
        c, d := a+(b-a)/3, b-(b-a)/3
        if g(c) <= g(d) {
            b = d
        } else {
            a = c
        }
    }
    return (a + b) / 2
}
```

Theo @lem:lipf-balls, kết quả thỏa mãn $\lambda \le 1$. Với @ex:lipf-triangle, chương trình trả về $p = (0.75, \, 0.4)$ và $\lambda = 0.85$, sai khác các sai số làm tròn. Bạn có thể thêm nhiều điểm, lần lượt từng điểm một. Hằng số không đổi, sai khác các sai số của các bước.

Trong @ex:lipf-bowl, các giá trị lớn nhất và nhỏ nhất của $\frac{|v|^2 + (p \cdot v)^2}{|v|^2 + (c \cdot v)^2}$ trên $v \ne 0$ là hai nghiệm của một phương trình bậc hai, $\det \big( I + p p^{\mathsf T} - s \, (I + c c^{\mathsf T}) \big) = 0$. Chương trình tính chúng cho một lưới các điểm $p$ trong mỗi ô, lưới này chứa các đỉnh của ô. Như vậy là đủ. Với một $v$ cố định, giá trị lớn nhất của $(p \cdot v)^2$ đạt được tại một đỉnh. Giá trị nhỏ nhất đạt được tại một đỉnh hoặc bằng $0$, và nếu $p \cdot v = 0$ thì nhân tử không quá $\sqrt{1 + |p - c|^2} \le 1.061$.

::: check chk:lipf-computing
1. Với một điểm dữ liệu, $F^+$ và $F^-$ là gì?
2. Dữ liệu có hằng số $2$, và bạn chạy @alg:lipf-mcshane với $L = 1$. Có gì sai tại các điểm dữ liệu?
3. Bạn biết được gì về dữ liệu nếu @alg:lipf-ball-step trả về $\lambda > 1$?
:::
