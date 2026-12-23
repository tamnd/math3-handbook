---
title: "Tính các phép so sánh"
source: content/G8-riemannian-geometry/09-comparison-theorems/09-rtop-computing.md
source_hash: "ca9e125a"
translator: agent
reviewed_by: ""
---

Ta kiểm tra các định lý trên một mặt ellipsoid, nơi độ cong không phải là hằng số. Với một bản lề, ta cần hai đường trắc địa xuất phát từ một điểm, và đó là một bài toán giá trị ban đầu. Ta cũng cần khoảng cách giữa hai đầu mút của chúng, và đó là một bài toán biên. Ta giải bài toán thứ hai bằng phương pháp bắn.

::: algorithm alg:rtop-hinge (Một bản lề trên một mặt)
Đầu vào: một mặt $F = 0$ trong $\mathbb{R}^3$, một điểm $p$, một hướng $u$, các cạnh $a$, $b$, góc $\alpha$ và một bước $h$.

1. Đi theo các đường trắc địa từ $p$ với các hướng $u$ và $\cos\alpha \, u + \sin\alpha \, Ju$ trong các thời gian $a$ và $b$, bằng một phương pháp cấp $4$ với các bước không quá $h$. Ở đây $Ju$ là $u$ sau một phần tư vòng quay. Hai đầu mút là $x$ và $y$.
2. Bắt đầu với hướng $v$ và độ dài $t$ của dây cung từ $x$ đến $y$.
3. Đi theo đường trắc địa từ $x$ với hướng $v$ trong thời gian $t$, cùng với nghiệm $j$ của $j'' + Kj = 0$, $j(0) = 0$, $j'(0) = 1$. Theo @prop:jac-dexp, quay $v$ một góc $\beta$ làm đầu mút dịch sang bên một đoạn $\beta j(t)$, với sai số $O(\beta^2)$. Hiệu chỉnh $t$ và $v$ bằng phương pháp Newton, và lặp lại bước này cho đến khi đầu mút là $y$.
:::

```go file=examples/G8/comparison/hinge.go region=hinge

// Shoot looks for a geodesic from x to y by Newton's method, from the unit vector v at x and the length t.
func (s Surface) Shoot(x, y, v [3]float64, t, h float64) (float64, [3]float64, bool) {
    for range 30 {
        q := s.flow(x, v, t, h)
        d := add(y, -1, q.x)
        along, across := dot(d, q.v), dot(d, s.turn(q.x, q.v))/q.j
        if math.Abs(along)+math.Abs(across) < 1e-11 {
            return t, v, dot(d, d) < 1e-10
        }
        a := max(-0.5, min(0.5, across))
        v = s.tangent(x, add(add([3]float64{}, math.Cos(a), v), math.Sin(a), s.turn(x, v)))
        t = max(t/2, t+max(-0.5, min(0.5, along)))
    }
    return 0, v, false
}

// Hinge returns the ends x and y of the hinge at p with the sides a, b and the angle g, and the length d of a geodesic
// from x to y. The first side has the direction u.
func (s Surface) Hinge(p, u [3]float64, a, b, g, h float64) (x, y [3]float64, d float64, ok bool) {
    u = s.tangent(p, u)
    w := add(add([3]float64{}, math.Cos(g), u), math.Sin(g), s.turn(p, u))
    x, y = s.flow(p, u, a, h).x, s.flow(p, w, b, h).x
    c := add(y, -1, x)
    d, _, ok = s.Shoot(x, y, s.tangent(x, c), math.Sqrt(dot(c, c)), h)
    return x, y, d, ok
}
```

Phương pháp bắn tìm được một đường trắc địa từ $x$ đến $y$, nhưng đó có phải là một đường ngắn nhất không? Trên mặt ellipsoid có các bán trục $1$, $1.2$, $1.5$, độ cong lớn nhất là $1.5625$, nên bán kính đơn ánh ít nhất là $\frac{\pi}{1.25} = 2.5133$ theo @thm:rtop-klingenberg. Nếu $a + b < 2.5133$, thì $d(x, y) < 2.5133$. Và một đường trắc địa từ $x$ ngắn hơn $2.5133$ là đường ngắn nhất duy nhất đến đầu mút của nó.

::: example ex:rtop-ellipsoid (Một bản lề trên một mặt ellipsoid)
Lấy điểm $p = (0.7821, 0.5127, 0.6804)$ với $K(p) = 0.44812$, và bản lề có các cạnh $1$, $1$ và góc $60°$, có cạnh thứ nhất xuất phát theo hướng của $\operatorname{grad} z$. Cạnh thứ hai nằm bên trái cạnh thứ nhất, khi nhìn từ bên ngoài. Với $h = 0.01$, chương trình tìm được tam giác của @fig:rtop-toponogov. Bảng so sánh nó với các mô hình ứng với độ cong nhỏ nhất và độ cong lớn nhất. Trong mỗi dòng, giá trị thật nằm giữa hai mô hình. Với độ cong nhỏ nhất, đây là định lý Toponogov. Với độ cong lớn nhất, đó là @cor:rtop-ball, và các góc được suy ra theo @lem:rtop-equivalent.

| | $k = 0.30864$ | ellipsoid | $k = 1.5625$ |
| --- | --- | --- | --- |
| khoảng cách giữa hai đầu mút của bản lề | $0.96071$ | $0.92143$ | $0.79102$ |
| góc tại $p$ của tam giác | $57.37°$ | $60°$ | $70.04°$ |
| góc tại $x$ | $65.07°$ | $69.60°$ | $77.54°$ |
| góc tại $y$ | $65.07°$ | $68.15°$ | $77.54°$ |
:::

::: check chk:rtop-computing
1. Trong bước 3, tại sao $j(t) \ne 0$ khi $a + b < 2.5133$?
2. Các tam giác mô hình trong bảng có cùng các cạnh với tam giác thật. Tại sao hai trong các góc của chúng bằng nhau?
3. Lấy một bản lề có các cạnh dài trên mặt ellipsoid. Điều gì có thể sai ở bước 3?
:::
