---
title: "Tính toán"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/09-scon-computing.md
source_hash: "d6e56436"
translator: agent
reviewed_by: ""
---

Các chương trình của chương này nằm trong `examples/N20/simonscone`. Chúng tìm các đường cong có chi phí nhỏ nhất trong góc phần tư và trị riêng đầu tiên của biến phân bậc hai trên một vành.

## Các đường cong ngắn nhất

Theo @prop:scon-weight, một đường cong từ $(1, 1)$ tới một trục có chi phí $\int_\gamma (uv)^k \, ds$. Ta tính chi phí nhỏ nhất bằng hai cách. Cách thứ nhất là một đường đi ngắn nhất trong một mạng, và cách thứ hai đi theo phương trình của đường cong.

::: algorithm alg:scon-geodesic (Chi phí nhỏ nhất từ một điểm tới các trục)
Đầu vào: một số nguyên $k \ge 1$, một cỡ lưới $N$ và một tầm với $q$.

1. Các nút là các điểm $(\frac{i}{N}, \frac{j}{N})$ với $0 \le i, j \le N$. Nối hai nút nếu hiệu của chúng là $\frac1N (a, b)$ với $\lvert a \rvert, \lvert b \rvert \le q$ và $a$, $b$ không có ước chung. Giá của một cặp là tích phân của $(uv)^k$ dọc theo đoạn thẳng.
2. Bắt đầu tại $(1, 1)$ với chi phí $0$. Luôn lấy nút chưa xong có chi phí nhỏ nhất, và cập nhật các nút kề của nó (thuật toán Dijkstra).
3. Dừng ở nút đầu tiên nằm trên một trục. Chi phí của nó là một cận trên cho chi phí nhỏ nhất.
4. Để cải thiện kết quả, giải $u' = \cos\theta$, $v' = \sin\theta$ và @eq:scon-profile từ điểm $(1, 0)$ với $\theta = \frac{\pi}{2}$ cho tới điểm đầu tiên $(b, b)$ trên đường chéo. Chia chi phí của đường cong này cho $b^{2k+1}$. Nếu đường cong không gặp đường chéo, bước này không cho ứng viên nào.
:::

Với $k \le 3$, giá của một đoạn thẳng được tính chính xác, chỉ trừ sai số làm tròn: $(uv)^k$ là một đa thức bậc $2k \le 6$ dọc theo đoạn thẳng, và bốn điểm Gauss lấy tích phân bậc $7$ mà không có sai số.

```go file=examples/N20/simonscone/simonscone.go region=segment
// Point is a point (u, v) of the closed quarter plane.
type Point struct{ U, V float64 }

// Segment returns the integral of (uv)^k along the segment from p to q.
// It is exact up to rounding for k <= 3.
func Segment(p, q Point, k int) float64 {
    sum := 0.0
    for _, g := range gauss {
        u := p.U + g[0]*(q.U-p.U)
        v := p.V + g[0]*(q.V-p.V)
        sum += g[1] * math.Pow(u*v, float64(k))
    }
    return sum * math.Hypot(q.U-p.U, q.V-p.V)
}
```

```go file=examples/N20/simonscone/simonscone.go region=grid
// GridLeast returns the least cost of a path from (1, 1) to an axis on the
// grid with step 1/n in the unit square. A step of a path moves by at most
// reach cells in each direction. The second value is the end point.
func GridLeast(k, n, reach int) (float64, Point) {
    at := func(i, j int) Point {
        return Point{float64(i) / float64(n), float64(j) / float64(n)}
    }
    best := make([]float64, (n+1)*(n+1))
    for i := range best {
        best[i] = math.Inf(1)
    }
    q := &queue{{n, n, 0}}
    for q.Len() > 0 {
        x := heap.Pop(q).(item)
        if x.i == 0 || x.j == 0 {
            return x.cost, at(x.i, x.j)
        }
        if x.cost > best[x.i*(n+1)+x.j] {
            continue
        }
        for di := -reach; di <= reach; di++ {
            for dj := -reach; dj <= reach; dj++ {
                i, j := x.i+di, x.j+dj
                if gcd(di, dj) != 1 || i < 0 || j < 0 || i > n || j > n {
                    continue
                }
                c := x.cost + Segment(at(x.i, x.j), at(i, j), k)
                if c < best[i*(n+1)+j] {
                    best[i*(n+1)+j] = c
                    heap.Push(q, item{i, j, c})
                }
            }
        }
    }
    return math.Inf(1), Point{}
}
```

Mỗi đường đi trên lưới là một đường cong thật. Vậy kết quả là một chi phí mà một đường cong nào đó có, và nó không thể nhỏ hơn cận dưới đúng. Đường chéo là một đường đi trên mọi lưới. Vậy kết quả không bao giờ lớn hơn $\frac{\sqrt2}{2k+1}$, chỉ trừ sai số làm tròn. Với $N = 40$ và $q = 6$, chương trình cho $0.4628$ với $k = 1$, và $0.2828$ và $0.2020$ với $k = 2$ và $k = 3$. Trong hai trường hợp sau, đường đi là đường chéo. Với $k = 3$, đây là đáp số chính xác theo @prop:scon-curves.

Với $k = 2$, lưới quá thô để thấy rằng một đường cong khác rẻ hơn. Bước 4 thấy được điều đó.

```go file=examples/N20/simonscone/simonscone.go region=shoot
// Shoot follows the curve of a minimal hypersurface from (1, 0) up to its
// first point on the diagonal, or up to the arc length limit. It scales the
// curve so that this point is (1, 1), and returns the cost and the end (a, 0).
func Shoot(k int, h, limit float64) (cost, a float64, ok bool) {
    kf := float64(k)
    f := func(y [4]float64) [4]float64 {
        sin, cos := math.Sincos(y[2])
        return [4]float64{cos, sin, kf * (cos/y[1] - sin/y[0]),
            math.Pow(y[0]*y[1], kf)}
    }
    // The first terms of the power series at the axis.
    e := h / 10
    y := [4]float64{1 + kf*e*e/(2*(kf+1)), e, math.Pi/2 - kf*e/(kf+1),
        math.Pow(e, kf+1) / (kf + 1)}
    for s := e; s < limit; {
        step := h * math.Max(math.Min(1, 20*y[1]), s)
        z := rk4(f, y, step)
        if z[0] <= z[1] {
            t := (y[0] - y[1]) / ((y[0] - y[1]) - (z[0] - z[1]))
            u := y[0] + t*(z[0]-y[0])
            c := y[3] + t*(z[3]-y[3])
            return c / math.Pow(u, 2*kf+1), 1 / u, true
        }
        y, s = z, s+step
    }
    return 0, 0, false
}
```

Tại trục, phương trình có dạng $\frac{0}{0}$. Nếu $\theta = \frac\pi2 - \beta v + \dots$ ở gần $v = 0$, thì @eq:scon-profile cho $-\beta = k(\beta - 1)$, nên $\beta = \frac{k}{k+1}$. Chương trình bắt đầu với các hạng tử này ở một khoảng cách nhỏ từ trục. Phép đổi tỉ lệ theo $\lambda$ nhân chi phí với $\lambda^{2k+1}$, nên dòng cuối cùng chuyển điểm trên đường chéo tới $(1,1)$.

::: example ex:scon-geodesic-one (Đường cong có chi phí nhỏ nhất với $k = 1$)
Đường cong từ $(1, 0)$ gặp đường chéo tại $(b, b)$ với $b = 1.572$. Sau khi chia cho $b$, nó chạy từ $(0.636, 0)$ tới $(1, 1)$, và chi phí của nó là $0.46268$. Đường chéo tốn $0.47140$ và đoạn thẳng tới $(\frac12, 0)$ tốn $0.46585$. Với $k = 2$, đường cong kết thúc tại $(0.314, 0)$ và tốn $0.28281$, so với $0.28284$ của đường chéo. Với $k = 3$, chương trình không tìm thấy giao điểm nào cho tới độ dài cung $1000$.
:::

Đường cong là nghiệm của phương trình là một ứng viên chứ không phải một chứng minh: một đường cong ở trạng thái cân bằng không nhất thiết là rẻ nhất. Với $k = 1$, giá trị này khớp với lưới, sai lệch không quá $0.0002$, và giá trị trên lưới là một cận trên.

## Trị riêng đầu tiên

Nón trên $S^k \times S^k$ không ổn định với $k \le 2$. Một mảnh của nón phải lớn đến mức nào để cho thấy điều đó? Cho $1 < R$, và gọi $M_R$ là vành $\{ 1 < \lvert z \rvert < R \}$ của một nón có $\lvert A \rvert^2 = \frac{c}{r^2}$. Ta lấy giá trị nhỏ nhất của

$$ \frac{Q(\varphi)}{\int_{M_R} \varphi^2 / r^2} $$

trên mọi hàm $\varphi \ne 0$ bằng $0$ khi $r = 1$ và khi $r = R$. Ta gọi nó là $\lambda_1(R)$. Trọng số $r^{-2}$ làm cho nó bất biến khi đổi tỉ lệ. Theo @eq:scon-radial, ta cần thương nhỏ nhất của $\int \psi'^2$ và $\int \psi^2$ trên một khoảng có độ dài $\log R$ với giá trị $0$ tại cả hai đầu mút. Nó là $\bigl( \frac{\pi}{\log R} \bigr)^2$, với $\psi$ là một hàm sin. Với các hàm còn phụ thuộc vào $\sigma$, thương không nhỏ hơn, theo bất đẳng thức trên mỗi tia. Vậy

$$ \lambda_1(R) = \frac{(n-3)^2}{4} - c + \Bigl( \frac{\pi}{\log R} \Bigr)^2 . $$ {#eq:scon-eigenvalue}

Chương trình không dùng công thức này. Nó thay $r$ bằng $s = \log r$, chia khoảng thành các ô bằng nhau và đếm các phần tử trụ âm của ma trận ba đường chéo. Với $4000$ ô, các kết quả khác @eq:scon-eigenvalue ít hơn $10^{-4}$. Với $c = n - 2$, chúng là:

| $n$ | $R = 10$ | $R = 100$ | $R = 1000$ | giới hạn khi $R \to \infty$ |
|---|---|---|---|---|
| $4$ | $0.1115$ | $-1.2846$ | $-1.5432$ | $-1.75$ |
| $6$ | $0.1115$ | $-1.2846$ | $-1.5432$ | $-1.75$ |
| $7$ | $0.8615$ | $-0.5346$ | $-0.7932$ | $-1$ |
| $8$ | $2.1115$ | $0.7154$ | $0.4568$ | $0.25$ |

```go file=examples/N20/simonscone/simonscone.go region=eigenvalue
// RingEigenvalue returns the least quotient of the second variation and the
// integral of phi^2/r^2 over functions on the ring 1 < r < R of a cone in R^n
// with |A|^2 = c/r^2 that are 0 for r = 1 and r = R. It uses cells equal
// steps in log r.
func RingEigenvalue(n int, c, R float64, cells int) float64 {
    h := math.Log(R) / float64(cells)
    weight := func(s float64) float64 { return math.Exp(float64(n-3) * s) }
    // below reports whether some eigenvalue is less than x: then a pivot of
    // the elimination for the tridiagonal matrix is negative.
    below := func(x float64) bool {
        pivot, left := math.Inf(1), 0.0
        for i := 1; i < cells; i++ {
            s := float64(i) * h
            right := weight(s+h/2) / h
            if i == 1 {
                left = weight(s-h/2) / h
            }
            pivot = left + right - (c+x)*h*weight(s) - left*left/pivot
            if pivot < 0 {
                return true
            }
            left = right
        }
        return false
    }
    lo, hi := -c-1, 1e6
    for range 100 {
        if mid := (lo + hi) / 2; below(mid) {
            hi = mid
        } else {
            lo = mid
        }
    }
    return (lo + hi) / 2
}
```

Với $n = 4$ và $n = 6$, trị riêng trở nên âm tại $R = e^{\pi / \sqrt{1.75}} = 10.75$. Một vành nhỏ hơn của nón là ổn định, mặc dù cả nón thì không. Vậy một phép tính trên một lưới chỉ phủ tỉ số $10$ giữa bán kính lớn nhất và bán kính nhỏ nhất không thể tìm ra tính không ổn định bằng một biến đổi nhỏ. Với $n = 8$, trị riêng là dương với mọi $R$.

::: check chk:scon-computing
1. Vì sao kết quả của lưới không bao giờ nhỏ hơn cận dưới đúng thật sự?
2. Chương trình cho $0.2828$ với $k = 2$ trên lưới. Điều này có chứng tỏ rằng đường chéo là đường cong rẻ nhất không?
3. Với những $R$ nào, vành của nón với $n = 7$, $c = 5$ là không ổn định?
:::
