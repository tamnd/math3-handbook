---
title: Đường cong phẳng bằng máy tính
source: content/G3-curves-and-surfaces/02-global-plane-curves/07-gpc-numeric.md
source_hash: "29ac3dda"
translator: agent
reviewed_by: ""
---

Máy tính lưu một đường cong đóng dưới dạng một đa giác đóng, các điểm $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ của một mẫu, với $\mathbf{p}_n = \mathbf{p}_0$. Mục này tính hàm góc, độ cong có dấu, chỉ số quay, diện tích và tỉ số đẳng chu của một đa giác như vậy. Với một đa giác, các định lý của chương này trở thành các phát biểu chính xác về các tổng hữu hạn, và các phép kiểm thử của chương trình kiểm tra chúng trên các ví dụ của chương.

## Góc quay

Tại đỉnh $\mathbf{p}_i$, đa giác đi đến dọc theo cạnh $\mathbf{a} = \mathbf{p}_i - \mathbf{p}_{i-1}$ và đi ra dọc theo $\mathbf{b} = \mathbf{p}_{i+1} - \mathbf{p}_i$. [Góc quay]{.idx} của nó tại đó là góc có dấu $\varepsilon_i \in (-\pi, \pi]$ từ $\mathbf{a}$ đến $\mathbf{b}$, tức góc ngoài của @sec:gpc-turning-tangents. Hai số $\mathbf{a} \cdot \mathbf{b} = \lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\cos\varepsilon_i$ và $\det(\mathbf{a}, \mathbf{b}) = \lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert\sin\varepsilon_i$ xác định nó, và hàm arctang hai đối số $\operatorname{atan2}(\det, \cdot)$ trả về nó.

::: algorithm alg:gpc-angle (Hàm góc và độ cong có dấu của một đa giác đóng)
Đầu vào: các đỉnh $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ của một đa giác đóng, không có hai đỉnh kề nhau nào trùng nhau.

1. Với mỗi $i$, với các chỉ số lấy theo modulo $n$, tính góc quay $\varepsilon_i = \operatorname{atan2}(\det(\mathbf{a}, \mathbf{b}), \mathbf{a} \cdot \mathbf{b})$ với $\mathbf{a} = \mathbf{p}_i - \mathbf{p}_{i-1}$ và $\mathbf{b} = \mathbf{p}_{i+1} - \mathbf{p}_i$.
2. Cho $\theta_0$ là góc của cạnh đầu tiên, trong $(-\pi, \pi]$, và $\theta_i = \theta_{i-1} + \varepsilon_i$ với $i = 1, \dots, n - 1$. Khi đó $\theta_i$ là một góc của cạnh từ $\mathbf{p}_i$ đến $\mathbf{p}_{i+1}$.
3. Ước lượng độ cong có dấu tại $\mathbf{p}_i$ bằng $k_i = \varepsilon_i / \big( \tfrac12(\lVert \mathbf{a} \rVert + \lVert \mathbf{b} \rVert) \big)$, lượng quay trên một đơn vị độ dài.
4. Trả về $\theta_0, \dots, \theta_{n-1}$ và $k_0, \dots, k_{n-1}$.
:::

::: lean alg:gpc-angle
:::

```go file=examples/G3/planecurve/planecurve.go region=angle
// Turns returns the turning angles of the closed polygon p[0], ..., p[n-1]: turn[i] is the signed angle in
// (-pi, pi] from the edge that ends at p[i] to the edge that starts at p[i].
func Turns(p []Pt) []float64 {
    n := len(p)
    turn := make([]float64, n)
    for i := range p {
        a := p[i].Sub(p[(i+n-1)%n])
        b := p[(i+1)%n].Sub(p[i])
        turn[i] = math.Atan2(a.X*b.Y-a.Y*b.X, a.X*b.X+a.Y*b.Y)
    }
    return turn
}

// Angles returns a continuous angle function along the edges: theta[i] is an angle of the edge from p[i] to
// p[i+1], with theta[0] in (-pi, pi] and theta[i] = theta[i-1] + turn[i].
func Angles(p []Pt) []float64 {
    n := len(p)
    turn := Turns(p)
    theta := make([]float64, n)
    e := p[1%n].Sub(p[0])
    theta[0] = math.Atan2(e.Y, e.X)
    for i := 1; i < n; i++ {
        theta[i] = theta[i-1] + turn[i]
    }
    return theta
}

// Curvature returns the signed curvature at each vertex: the turning angle divided by the mean length of the
// two edges at the vertex.
func Curvature(p []Pt) []float64 {
    n := len(p)
    turn := Turns(p)
    k := make([]float64, n)
    for i := range p {
        a := p[i].Sub(p[(i+n-1)%n]).Norm()
        b := p[(i+1)%n].Sub(p[i]).Norm()
        k[i] = turn[i] / ((a + b) / 2)
    }
    return k
}
```

Bước 2 là phép nâng của @thm:gpc-lifting ở dạng rời rạc. Một góc quay trong $(-\pi, \pi)$ là lựa chọn tự nhiên khi mẫu đủ mịn, vì khi đó tiếp tuyến thật quay rất ít giữa hai đỉnh. Bước 3 là @prop:gpc-angle-derivative với một thương sai phân. Với đường elip $(2\cos t, \sin t)$ và $n = 2000$ điểm, nó cho $k = 1.999988$ tại $t = 0$ và $k = 0.250000$ tại $t = \pi/2$, so với các giá trị chính xác $2$ và $\frac14$ của @eq:gpc-ellipse-curvature. Các cực trị địa phương của $k_0, \dots, k_{n-1}$ theo thứ tự vòng nằm tại bốn chỉ số $0$, $n/4$, $n/2$ và $3n/4$, bốn đỉnh của @ex:gpc-ellipse-vertices.

## Chỉ số quay của một đa giác

::: algorithm alg:gpc-rotation-index (Chỉ số quay của một đa giác đóng)
Đầu vào: các đỉnh của một đa giác đóng. Tính các góc quay $\varepsilon_i$ như trong @alg:gpc-angle và trả về $\frac{1}{2\pi}\sum_{i=0}^{n-1} \varepsilon_i$ cùng số nguyên gần nhất.
:::

::: lean alg:gpc-rotation-index
:::

```go file=examples/G3/planecurve/planecurve.go region=rotation
// RotationIndex returns the sum of the turning angles divided by 2 pi, and the nearest integer. For a closed
// polygon the sum is an integer multiple of 2 pi, so the two agree up to rounding.
func RotationIndex(p []Pt) (float64, int) {
    sum := 0.0
    for _, a := range Turns(p) {
        sum += a
    }
    r := sum / (2 * math.Pi)
    return r, int(math.Round(r))
}
```

Với một đa giác đóng, tổng là một bội chính xác của $2\pi$. Góc $\theta_0 + \varepsilon_1 + \dots + \varepsilon_{n-1}$ thuộc về cạnh cuối cùng, và cộng thêm $\varepsilon_0$ quay nó trở về cạnh đầu tiên. Vậy $\theta_0 + \sum \varepsilon_i$ là một góc của cạnh đầu tiên, giống như $\theta_0$. Đây là dạng rời rạc của @thm:gpc-rotation-integer, và nó không cần giới hạn. Với một đa giác đơn, tổng bằng $\pm 2\pi$ theo @thm:gpc-hopf-piecewise. Chương trình làm tròn chỉ để loại bỏ sai số làm tròn của số dấu phẩy động.

Các phép kiểm thử lấy mẫu các đường cong với $1000$ hoặc $2000$ điểm. Một đường tròn chạy một lần, chạy ngược và chạy hai lần cho $1$, $-1$ và $2$. Đường hình số tám cho $0$ và đường limaçon $r = \frac12 + \cos t$ cho $2$, như trong @ex:gpc-index-examples. Đường cong $e^{it} + a\,e^{3it}$ cho $1$ với $a = 0.2$ và $a = 0.3$, và $3$ với $a = 0.5$, khi số hạng $a\,e^{3it}$ là số hạng nhanh hơn (@exr:gpc-epicycle-proof). Với $a = 0.2$, tổng tính được bằng $1.000000000000$ lần $2\pi$ đến mười hai chữ số.

## Diện tích, độ dài và tỉ số đẳng chu

Diện tích của một đa giác cho bởi công thức dây giày của cuốn N2 (@prop:shoelace), chính là @eq:gpc-area cho một đa giác. Nó dương khi đa giác chạy ngược chiều kim đồng hồ.

::: algorithm alg:gpc-isoperimetric (Tỉ số đẳng chu của một đa giác đóng)
Đầu vào: các đỉnh của một đa giác đơn đóng.

1. Tính diện tích có dấu $A = \frac12 \sum_{i=0}^{n-1} (x_i y_{i+1} - x_{i+1} y_i)$.
2. Tính độ dài $L = \sum_{i=0}^{n-1} \lVert \mathbf{p}_{i+1} - \mathbf{p}_i \rVert$.
3. Trả về $Q = 4\pi\lvert A \rvert/L^2$.
:::

::: lean alg:gpc-isoperimetric
:::

```go file=examples/G3/planecurve/planecurve.go region=iso
// Area returns the signed area of the closed polygon by the shoelace formula; it is positive when the polygon
// runs counterclockwise.
func Area(p []Pt) float64 {
    n := len(p)
    s := 0.0
    for i := range p {
        q := p[(i+1)%n]
        s += p[i].X*q.Y - q.X*p[i].Y
    }
    return s / 2
}

// Length returns the length of the closed polygon.
func Length(p []Pt) float64 {
    n := len(p)
    s := 0.0
    for i := range p {
        s += p[(i+1)%n].Sub(p[i]).Norm()
    }
    return s
}

// IsoRatio returns 4 pi |A| / L^2, which is at most 1 for a simple closed polygon.
func IsoRatio(p []Pt) float64 {
    l := Length(p)
    return 4 * math.Pi * math.Abs(Area(p)) / (l * l)
}
```

Các phép kiểm thử xác nhận @prop:gpc-polygons: các đa giác đều $n$ cạnh cho $Q = 0.604600$, $0.785398$, $0.906900$ và $0.977049$ với $n = 3$, $4$, $6$ và $12$, bằng @eq:gpc-polygon-ratio đến mười hai chữ số, và $Q$ tăng từ $n = 3$ đến $n = 12$. Đường elip có các bán trục $2$ và $1$, lấy mẫu với $2000$ điểm, có diện tích $6.28317497$, so với $2\pi = 6.28318531$, và tỉ số $Q = 0.841164$. Diện tích của nó hơi nhỏ vì đa giác nằm bên trong đường elip.

Phép kiểm thử cuối cùng vẽ các đa giác ngẫu nhiên. Với $n$ cạnh, nó chọn $n$ góc ngẫu nhiên trong $[0, 2\pi)$, sắp xếp chúng, và đặt một đỉnh tại một khoảng cách ngẫu nhiên giữa $0.5$ và $1.5$ tính từ gốc tọa độ theo mỗi hướng. Nếu không có khoảng cách nào giữa hai góc kề nhau vượt quá $\pi$, đa giác có dạng sao đối với gốc tọa độ, nên nó là đơn. Phép kiểm thử bỏ qua các lần rút khác. Trong $1000$ lần rút, các tỉ số tốt nhất là $0.8543$ với $n = 5$, $0.8901$ với $n = 8$ và $0.6247$ với $n = 20$. Các đa giác đều có $0.8648$, $0.9481$ và $0.9918$. Với nhiều cạnh hơn, một đa giác ngẫu nhiên lởm chởm hơn, và tỉ số của nó tụt xa hơn dưới tỉ số của đường tròn.

::: check chk:gpc-numeric
1. Tính bằng tay các góc quay của hình vuông có các đỉnh $(0, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$, và đầu ra của @alg:gpc-rotation-index.
2. Vì sao @alg:gpc-angle trả về một hàm góc sai cho đường tròn đơn vị khi chỉ lấy mẫu tại $n = 2$ điểm?
3. Đường elip lấy mẫu với $2000$ điểm có diện tích nhỏ hơn khoảng $1.0 \times 10^{-5}$. Ước lượng sai số với $4000$ điểm.
:::
