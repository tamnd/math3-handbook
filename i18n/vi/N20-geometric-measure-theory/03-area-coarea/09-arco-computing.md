---
title: "Tính toán"
source: content/N20-geometric-measure-theory/03-area-coarea/09-arco-computing.md
source_hash: "9e1b746c"
translator: agent
reviewed_by: ""
---

Công thức diện tích biến diện tích của một mặt được tham số hóa thành một tích phân trên một miền phẳng. Công thức đối diện tích cho diện tích của một tập mức mà không cần tham số hóa nào.

## Diện tích từ một tham số hóa

Chương trình dưới đây cộng $\sqrt{|a|^2 |b|^2 - (a \cdot b)^2}$ theo các ô của một lưới. Các vectơ $a$ và $b$ là các hiệu của $f$ giữa trung điểm của các cạnh đối diện của ô. Vậy mỗi số hạng là diện tích của một hình bình hành gần như tiếp xúc với mặt.

```go file=examples/N20/areaformula/areaformula.go region=area
// Area integrates the Jacobian of f over the rectangle [a, b] x [c, d] by the
// midpoint rule with n x n cells. Difference quotients replace the derivative.
func Area(f func(s, t float64) [3]float64, a, b, c, d float64, n int) float64 {
    h, k := (b-a)/float64(n), (d-c)/float64(n)
    sum := 0.0
    for i := range n {
        for j := range n {
            s, t := a+(float64(i)+0.5)*h, c+(float64(j)+0.5)*k
            u := sub(f(s+h/2, t), f(s-h/2, t))
            v := sub(f(s, t+k/2), f(s, t-k/2))
            sum += Jacobian2(u, v)
        }
    }
    return sum
}
```

Với mặt xuyến của @ex:arco-torus có $R = 2$ và $a = 1$, và với $100 \times 100$ ô, nó trả về $78.93$, so với $8 \pi^2 = 78.96$. Kết quả là diện tích *tính cả số bội*. Nếu các tham số chạy trên hình chữ nhật $[0, 4\pi] \times [0, 2\pi]$, chương trình trả về khoảng hai lần diện tích đó.

## Diện tích của các tập mức

Cho $u \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz, và đặt $\varphi_\delta(\tau) = \frac1\delta \max \big( 0, 1 - \frac{|\tau|}{\delta} \big)$, một hàm lều có tích phân $1$. Công thức @eq:arco-coarea-change với $g(x) = \varphi_\delta(u(x) - t)$ là
$$ \int_{\mathbb{R}^n} \varphi_\delta(u(x) - t) \, |Du(x)| \, dx = \int_{-\infty}^\infty \varphi_\delta(\tau - t) \, \mathcal{H}^{n-1}(\{u = \tau\}) \, d\tau . $$ {#eq:arco-strip}
Vế phải là một trung bình của diện tích các tập mức giữa $t - \delta$ và $t + \delta$. Vế trái là một tích phân trên không gian, và một tổng trên một lưới xấp xỉ nó.

::: algorithm alg:arco-level-area (Diện tích của một tập mức từ một lưới)
Đầu vào: các giá trị của $u$ tại các đỉnh của các hình lập phương của một lưới có cạnh $h$, một mức $t$ và một số $\delta > 0$. Đầu ra: một ước lượng của $\mathcal{H}^{n-1}(\{u = t\})$ trong miền của lưới.

1. Với mỗi hình lập phương, gọi $\bar u$ là trung bình của $2^n$ giá trị tại các đỉnh của nó.
2. Nếu $|\bar u - t| < \delta$, gọi $D_i$ là trung bình của các hiệu của $u$ dọc theo $2^{n-1}$ cạnh có hướng $i$, chia cho $h$.
3. Trả về tổng của $\varphi_\delta(\bar u - t) \, \big( D_1^2 + \dots + D_n^2 \big)^{1/2} \, h^n$ trên các hình lập phương này.
:::

```go file=examples/N20/areaformula/areaformula.go region=level
// LevelArea estimates the area of the level set {u = t} in the cube [-r, r]^n
// from the values of u on a grid with N cells on each edge. The weight of a
// cell is a hat function of the width delta.
func LevelArea(u func(x []float64) float64, n int, r, t, delta float64, N int) float64 {
    h := 2 * r / float64(N)
    x, cell := make([]float64, n), make([]int, n)
    val := make([]float64, 1<<n)
    sum := 0.0
    for {
        mean := 0.0
        for c := range val {
            for i := range x {
                x[i] = -r + h*float64(cell[i]+c>>i&1)
            }
            val[c] = u(x)
            mean += val[c] / float64(len(val))
        }
        if w := 1 - math.Abs(mean-t)/delta; w > 0 {
            grad := 0.0
            for i := range n {
                g := 0.0
                for c := range val {
                    g += val[c] * float64(2*(c>>i&1)-1)
                }
                grad += g * g
            }
            sum += w * math.Sqrt(grad) / (h * float64(len(val)/2))
        }
        i := 0
        for ; i < n; i++ {
            if cell[i]++; cell[i] < N {
                break
            }
            cell[i] = 0
        }
        if i == n {
            return sum * math.Pow(h, float64(n)) / delta
        }
    }
}
```

Với $u(x) = |x|$, $t = 1$ và $\delta = 2h$, các giá trị đúng là $2\pi = 6.283$ trong mặt phẳng và $4\pi = 12.566$ trong không gian. Trên hình lập phương $[-\frac32, \frac32]^n$, chương trình cho (đã làm tròn)

| $h$ | $n = 2$ | $n = 3$ |
| --- | --- | --- |
| $\frac1{10}$ | 6.277 | 12.593 |
| $\frac1{20}$ | 6.295 | 12.581 |
| $\frac1{40}$ | 6.281 | 12.563 |

::: pitfall pit:arco-thin-strip (Một dải quá hẹp)
Dải $|u - t| < \delta$ có bề rộng khoảng $\frac{2\delta}{|Du|}$. Nếu số này nhỏ hơn $h$, một số phần của dải không chứa tâm của hình lập phương nào, và tổng trở nên thất thường. Với $u = (x^2 - 1)^2 + y^2$ trên $[-4, 4]^2$ và $t = 9$, đường mức có độ dài $17.67$. Với $h = \frac1{25}$ và $\delta = \frac1{20}$, chương trình trả về $11.48$. Trên đường này, $|Du|$ lên đến $24$. Hãy lấy $\delta$ ít nhất bằng $2h \max |Du|$ gần tập mức, và lấy $h$ nhỏ hơn nếu $\delta$ này quá lớn.
:::

Phương pháp này không cần danh sách các mảnh của tập mức. Nó dùng được cả ở một mức mà tại đó các mảnh nối với nhau, nhưng khi ấy sai số lớn hơn. Với hầu hết mọi $t$, vế phải của @eq:arco-strip tiến tới $\mathcal{H}^{n-1}(\{u = t\})$ khi $\delta \to 0$, nếu $|Du|$ khả tích. Đây là định lý vi phân Lebesgue (@thm:ldiff-lebesgue-differentiation).

## Bóng trung bình

Bóng của một khối đa diện lồi là bao lồi của các hình chiếu của các đỉnh của nó. Theo @ex:arco-archimedes, một lưới đều theo độ cao $z$ và góc $\theta$ cho các hướng phân bố đều trên mặt cầu. Với $50$ độ cao và $100$ góc, chương trình của chương này trả về $1.501$ cho bóng trung bình của hình lập phương đơn vị. Theo @ex:arco-cube, giá trị đúng là $\frac32$.

::: check chk:arco-computing
1. Vì sao chương trình thứ nhất không cần đạo hàm chính xác của $f$?
2. Với $u(x) = |x|$ trong mặt phẳng và $\delta < t$, giá trị đúng của vế phải của @eq:arco-strip là gì?
3. @alg:arco-level-area trả về gì nếu không có giá trị $\bar u$ nào cách $t$ dưới $\delta$?
:::
