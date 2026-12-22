---
title: "Tính đường trắc địa"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/09-rgeo-computing.md
source_hash: "fc239a6f"
translator: agent
reviewed_by: ""
---

Một chương trình cho các đường trắc địa giải hai bài toán. Trong bài toán thứ nhất, một điểm và một vận tốc được cho trước, và bạn đi theo đường trắc địa. Trong bài toán thứ hai, hai điểm được cho trước, và bạn tìm vận tốc dẫn từ điểm này đến điểm kia. Gói chương trình là `examples/G8/geodesics`.

## Dòng

::: algorithm alg:rgeo-flow (Dòng trắc địa)
Đầu vào: một mêtric $g$, một điểm $x$, một vectơ $v$, một thời gian $t$ và số bước $n$.

1. Đặt $a(x, v)^k = -\Gamma^k_{ij}(x) \, v^i v^j$, với các ký hiệu Christoffel của @alg:lcc-christoffel.
2. Trong mỗi bước có độ dài $h = t/n$, áp dụng quy tắc Runge-Kutta cho $\dot{x} = v$, $\dot{v} = a(x, v)$, tức là hệ @eq:rgeo-geodesic-field.
3. Trả về $x$ và $v$ sau $n$ bước. Với $t = 1$, điểm này là $\exp_x(v)$.
:::

```go file=examples/G8/geodesics/geodesics.go region=flow
// acceleration returns the second derivative of the coordinates of a geodesic: a^k = -G^k_ij v^i v^j.
func acceleration(g Metric, x, v []float64) []float64 {
    a := make([]float64, len(x))
    for k, Gk := range connection.Christoffel(g, x) {
        for i := range Gk {
            for j := range Gk[i] {
                a[k] -= Gk[i][j] * v[i] * v[j]
            }
        }
    }
    return a
}

// Flow follows the geodesic with the point x and the velocity v at the time 0. It returns the point and the
// velocity at the time t, by n steps of order 4.
func Flow(g Metric, x, v []float64, t float64, n int) ([]float64, []float64) {
    h := t / float64(n)
    for range n {
        a1 := acceleration(g, x, v)
        v2 := plus(v, h/2, a1)
        a2 := acceleration(g, plus(x, h/2, v), v2)
        v3 := plus(v, h/2, a2)
        a3 := acceleration(g, plus(x, h/2, v2), v3)
        v4 := plus(v, h, a3)
        a4 := acceleration(g, plus(x, h, v3), v4)
        x = plus(x, h/6, plus(plus(v, 2, v2), 1, plus(v4, 2, v3)))
        v = plus(v, h/6, plus(plus(a1, 2, a2), 1, plus(a4, 2, a3)))
    }
    return x, v
}
```

Ba phép thử dùng các kết quả của chương này.

- Trên mặt cầu, đường trắc địa chính xác là một đường tròn lớn. Tại thời điểm $3$, khoảng cách đến nó là $1.9 \cdot 10^{-8}$ với $100$ bước và $1.2 \cdot 10^{-9}$ với $200$ bước. Khi bạn giảm độ dài bước một nửa, sai số giảm khoảng $16$ lần.
- Trên ellipsoid có ba trục khác nhau, tốc độ không đổi. Với một đường trắc địa, tốc độ là $0.747155051797$ tại thời điểm $0$, và nó có cùng mười hai chữ số ấy tại thời điểm $10$.
- Trên mặt xuyến của @fig:rgeo-clairaut, số $f(r)^2 \, \theta'$ của @prop:rgeo-killing-clairaut không đổi với sai số dưới $10^{-9}$. Với $c = 1.5$ và $c = 2.5$, khoảng cách nhỏ nhất đến trục là $c$, với sai số không quá $10^{-3}$.

## Phương pháp bắn

Cho $p$ và $q$ là các điểm của cùng một bản đồ. Phương trình $\exp_p(v) = q$ là một hệ $n$ phương trình cho $n$ thành phần của $v$. Phương pháp bắn giải hệ này bằng các bước Newton.

::: algorithm alg:rgeo-shooting (Phương pháp bắn)
Đầu vào: một mêtric $g$, các điểm $p$ và $q$, và một vectơ đầu tiên $v$.

1. Tính $y = \exp_p(v)$ bằng @alg:rgeo-flow. Dừng nếu $|q - y|$ nhỏ.
2. Tính đạo hàm $D$ của $\exp_p$ tại $v$ từ các điểm $\exp_p(v \pm \varepsilon e_j)$.
3. Giải $D w = q - y$. Chia đôi $w$ cho đến khi $\exp_p(v + w)$ gần $q$ hơn so với $y$. Bỏ cuộc nếu phải chia đôi hơn bốn lần.
4. Thay $v$ bằng $v + w$ và trở về bước 1.
:::

```go file=examples/G8/geodesics/geodesics.go region=shooting
// Shoot looks for a vector v at p with exp_p(v) = q, by Newton steps that start from the vector v. A step is halved
// until it brings the end point closer to q. Shoot stops when the distance |exp_p(v) - q| in the coordinates is at
// most tol. It returns the last vector and these distances, one for each step.
func Shoot(g Metric, p, q, v []float64, n, steps int, tol float64) ([]float64, []float64) {
    miss := func(v []float64) []float64 { y, _ := Flow(g, p, v, 1, n); return plus(q, -1, y) }
    m := miss(v)
    misses := []float64{norm(m)}
    for len(misses) <= steps && norm(m) > tol {
        w, s := solve(derivative(miss, v), m), 1.0
        next := miss(plus(v, s, w))
        for !(norm(next) < norm(m)) {
            if s /= 2; s < 0.05 {
                return v, misses
            }
            next = miss(plus(v, s, w))
        }
        v, m = plus(v, s, w), next
        misses = append(misses, norm(m))
    }
    return v, misses
}
```

@fig:rgeo-shooting cho thấy một ví dụ trên ellipsoid. Vectơ đầu tiên là $q - p$ trong các tọa độ. Khoảng cách từ các điểm cuối đến $q$ là

| Bước | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Độ lệch | $4.4 \cdot 10^{-1}$ | $1.1 \cdot 10^{-1}$ | $1.5 \cdot 10^{-2}$ | $2.5 \cdot 10^{-4}$ | $5.2 \cdot 10^{-8}$ | $4.3 \cdot 10^{-15}$ |

Từ bước 2 trở đi, số chữ số đúng tăng khoảng gấp đôi sau mỗi bước.

::: figure fig:rgeo-shooting {fig=g8-rgeo-shooting width=1.0}
Phương pháp bắn trên ellipsoid với các bán trục $2$, $1.5$ và $1$, từ $p = (1.2, 0.2)$ đến $q = (1.9, 1.7)$ trong các tọa độ $(\varphi, \theta)$. (a) Các đường trắc địa của các bước $0$, $1$ và $2$ (màu xám) và của bước cuối cùng. Đường cuối cùng gần như che khuất đường cong của bước $2$. (b) Cùng các đường cong đó trong các tọa độ. Vectơ cuối cùng là $v = (-0.2002, 1.8988)$, và đường trắc địa có độ dài $2.7215$.
:::

Nửa mặt phẳng là một phép thử, vì @eq:rmet-half-space-distance cho khoảng cách. Từ $(0, 1)$ đến $(1, 1)$, chương trình tìm được độ dài $0.9624236501$. Giá trị chính xác $\operatorname{arcosh} \frac32$ có cùng mười chữ số ấy.

::: pitfall pit:rgeo-shooting
Phương pháp bắn tìm ra một đường trắc địa từ $p$ đến $q$, không phải lúc nào cũng là đường ngắn nhất. Vectơ đầu tiên quyết định đó là đường nào. Trên ellipsoid của @fig:rgeo-shooting, chương trình cũng tìm một đường trắc địa đến các tọa độ $(1.9, 1.7 - 2\pi)$ của cùng điểm đó. Đường mà nó tìm được đi vòng qua phía bên kia của mặt và có độ dài $7.3499$. Nếu khoảng cách giữa hai điểm nhỏ hơn $\operatorname{inj}(p)$, thì vectơ với $|v| < \operatorname{inj}(p)$ cho đường cong ngắn nhất (@thm:rgeo-locally-shortest). Tại một vectơ mà đạo hàm của $\exp_p$ không khả nghịch, bước 3 có thể thất bại. Chương 5 nghiên cứu các vectơ này.
:::

::: check chk:rgeo-computing
1. Vì sao phép thử trên ellipsoid dùng $|\gamma'|$ mà không dùng độ dài Euclid của $(\dot{x}^1, \dot{x}^2)$?
2. Trong một bước của @alg:rgeo-shooting ở số chiều $n$, chương trình đi theo một đường trắc địa bao nhiêu lần, nếu bước đó không bị chia đôi?
3. Phương pháp bắn làm gì trong $\mathbb{R}^n$ với các tọa độ $x^i$?
:::
