---
title: "Tính các điểm liên hợp"
source: content/G8-riemannian-geometry/05-jacobi-fields/09-jac-computing.md
source_hash: "bc5847a7"
translator: agent
reviewed_by: ""
---

## Phương trình Jacobi dọc theo một đường trắc địa tính bằng số

Trong một bản đồ, phương trình đường trắc địa, các trường song song $E_1, \dots, E_{n-1}$ và ma trận $A$ của @eq:jac-matrix tạo thành một hệ cấp một. Ta giải hệ này bằng các bước cấp $4$, như trong @alg:rgeo-flow.

::: algorithm alg:jac-integrate (Trường Jacobi trong một khung song song)
Đầu vào: một mêtric $g$, một điểm $x$, một vectơ đơn vị $v$, một thời gian $t$ và số bước $N$.

1. Chọn các vectơ $E_1, \dots, E_{n-1}$ tại $x$ tạo thành một cơ sở trực chuẩn của $v^\perp$. Đặt $A = 0$ và $B = 1$.
2. Tính tensor $R$ tại điểm hiện tại bằng @alg:rcur-riemann, và ma trận đối xứng $r_{ab} = R(E_b, v, v, E_a)$.
3. Áp dụng quy tắc Runge-Kutta cho hệ
$$ \dot{x}^k = v^k , \quad \dot{v}^k = -\Gamma^k_{ij} v^i v^j , \quad \dot{E}_a^k = -\Gamma^k_{ij} v^i E_a^j , \quad \dot{A} = B , \quad \dot{B} = -rA . $$ {#eq:jac-program}
4. Trả về $x, v, E_a, A, B$ tại thời điểm $t$.
:::

```go file=examples/G8/jacobi/jacobi.go region=integrate

// State is a geodesic at one time: the point X, the velocity V, parallel fields E[a] that form an orthonormal basis
// of the complement of V, and n - 1 fields J_c = sum_a A[a][c] E[a] with the derivatives sum_a B[a][c] E[a].
type State struct {
    X, V    []float64
    E, A, B [][]float64
}

// rate returns the time derivative of s: x' = v, the equations of a parallel field for v and the E[a], A' = B, and
// B' = -R_v A with the matrix R_v = (<R(E_a, v)v, E_b>).
func rate(g Metric, s State) State {
    _, inv, R := curvature.Riemann(g, s.X)
    G := christoffel(g, s.X, inv)
    d := State{X: s.V, V: turn(G, s.V, s.V), A: s.B, B: zero(len(s.A), len(s.A[0]))}
    for a := range s.E {
        d.E = append(d.E, turn(G, s.V, s.E[a]))
        for b := range s.E {
            r := value(R, s.E[a], s.V, s.V, s.E[b])
            for c := range s.B[a] {
                d.B[a][c] -= r * s.A[b][c]
            }
        }
    }
    return d
}

// Integrate follows the state s for the time t, by n steps of order 4.
func Integrate(g Metric, s State, t float64, n int) State {
    h := t / float64(n)
    for range n {
        k1 := rate(g, s)
        k2 := rate(g, s.plus(h/2, k1))
        k3 := rate(g, s.plus(h/2, k2))
        k4 := rate(g, s.plus(h, k3))
        s = s.plus(h/6, k1).plus(h/3, k2).plus(h/3, k3).plus(h/6, k4)
    }
    return s
}
```

Ma trận $B$ là $A'$. Đẳng thức $B^{\mathsf{T}} A = A^{\mathsf{T}} B$ của @eq:jac-lagrange là một phép kiểm tra kết quả, vì chương trình không dùng nó.

::: algorithm alg:jac-conjugate (Điểm liên hợp đầu tiên)
Đầu vào: $g$, $x$, $v$ như trên, một thời gian $b$ và số bước $N$.

1. Đặt $h = b/N$, và tính $A(h)$. Ở đó $\det A > 0$ nếu $h$ nhỏ.
2. Với $i = 1, 2, \dots$, đi một bước từ $ih$ đến $(i+1)h$, cho đến khi $\det A$ đổi dấu.
3. Chia đôi trong bước này. Với mỗi thời gian thử $m \in [0, h]$, đi một bước có độ dài $m$ từ trạng thái tại $ih$. Dừng khi khoảng ngắn hơn $10^{-12}$.
4. Trả về thời điểm tìm được. Nếu không có lần đổi dấu nào cho đến $b$, hãy báo điều đó.
:::

```go file=examples/G8/jacobi/jacobi.go region=conjugate

// Conjugate looks for the first t in (0, end] at which det A changes its sign, along the geodesic with the point x
// and the unit velocity v. It takes n steps, and halves the step with the change until its length is below 1e-12.
func Conjugate(g Metric, x, v []float64, end float64, n int) (float64, bool) {
    h := end / float64(n)
    s := Integrate(g, Start(g, x, v), h, 4)
    for i := 1; i < n; i++ {
        next := Integrate(g, s, h, 1)
        if det(next.A)*det(s.A) <= 0 {
            a, b := 0.0, h
            for b-a > 1e-12 {
                m := (a + b) / 2
                if det(Integrate(g, s, m, 1).A)*det(s.A) > 0 {
                    a = m
                } else {
                    b = m
                }
            }
            return float64(i)*h + b, true
        }
        s = next
    }
    return 0, false
}
```

::: pitfall pit:jac-even (Bội chẵn)
Theo @eq:jac-order, định thức đổi dấu tại $t_0$ chỉ khi bội là số lẻ. Trên $S^3$, ta có $\det A = \sin^2 t$. Thuật toán đi qua điểm liên hợp tại $\pi$ và không báo gì, mặc dù chương trình tìm được $|\det A(\pi)| < 10^{-18}$. Vậy “không đổi dấu” không phải là một chứng minh rằng không có điểm liên hợp. Với số chiều $2$, bội luôn là $1$, và phép thử này đáng tin nếu các bước ngắn.
:::

## Phép thử

Với độ cong hằng, ma trận $A$ khớp với $\mathrm{sn}_k(t) \cdot 1$ cho đến $t = 2$ với sai số dưới $6 \cdot 10^{-10}$, với các số chiều $2$ và $3$. Với ellipsoid tròn xoay của @ex:jac-spheroid có $c = 2$, điểm liên hợp đầu tiên trên xích đạo được tìm thấy tại $6.28318531$, tức là $2\pi$. Trong $\mathbb{C}P^2$, định thức khớp với $\sin^3 t \cos t$ (@eq:jac-cpn) với sai số không quá $4 \cdot 10^{-9}$, và điểm liên hợp đầu tiên ở $1.570796$. Các hằng số của @lem:jac-wronskian thay đổi ít hơn $10^{-9}$ cho đến $t = 2$, trên một ellipsoid tròn xoay, trên một mặt cầu Berger và trên $\mathbb{C}P^2$.

## Quỹ tích liên hợp của một điểm trên ellipsoid

Các tọa độ $\varphi, \theta$ không dùng được tại các cực. Vậy với ellipsoid $\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1$, chương trình đi theo đường trắc địa $\gamma = (x, y, z)$ trong $\mathbb{R}^3$. Gia tốc là bội của $m = (\frac{x}{a^2}, \frac{y}{b^2}, \frac{z}{c^2})$ giữ cho đường cong nằm trên mặt:
$$ \gamma'' = -\frac{\frac{x'^2}{a^2} + \frac{y'^2}{b^2} + \frac{z'^2}{c^2}}{|m|^2} \, m , \qquad K = \frac{1}{a^2 b^2 c^2 |m|^4} , \qquad f'' + Kf = 0 . $$ {#eq:jac-ellipsoid}
Ellipsoid là compact, nên mỗi đường trắc địa chạy với mọi thời gian (@thm:rgeo-geodesic-flow). Vì $K$ có một giá trị nhỏ nhất dương, $f$ có một không điểm trên đường trắc địa đó (xem @exr:jac-hundred). Không điểm đầu tiên $\rho(\alpha)$ theo hướng $\alpha$ cho điểm $c(\alpha)$ của quỹ tích liên hợp. Theo @eq:jac-envelope, các điểm lùi ứng với các lần đổi dấu của $\rho'$.

```go file=examples/G8/jacobi/ellipsoid.go region=locus

// Lengths returns the lengths to the first conjugate points of x in n directions with equal angles between them.
func (e Ellipsoid) Lengths(x [3]float64, n int, h float64) []float64 {
    var rho []float64
    for i := range n {
        t, _ := e.First(x, e.Direction(x, 2*math.Pi*float64(i)/float64(n)), h)
        rho = append(rho, t)
    }
    return rho
}

// Cusps counts the cusps of the conjugate locus: the changes of sign of the differences of the lengths.
func Cusps(rho []float64) int {
    n, last, count := len(rho), 0.0, 0
    for i := range 2 * n { // the first round only finds the last difference that is not 0
        if d := rho[(i+1)%n] - rho[i%n]; d != 0 {
            if i >= n && d*last < 0 {
                count++
            }
            last = d
        }
    }
    return count
}
```

Với các bán trục $1, 1.2, 1.5$ và điểm $(0.7821, 0.5127, 0.6804)$, các độ dài đi từ $2.92683$ đến $4.69344$, và chương trình đếm được bốn điểm lùi (@fig:jac-conjugate). Nó cũng tìm thấy bốn điểm lùi với các bán trục $2, 1.5, 1$ và $1, 1.1, 3$ tại các điểm không phải là điểm rốn. Với điểm rốn $(0.59330, 0, 1.20748)$, mọi độ dài khớp với $3.96635990$ sai khác sai số làm tròn, và mọi đường trắc địa tính được gặp nhau tại điểm đối diện, sai khác không quá $10^{-9}$. Ở đó quỹ tích liên hợp là một điểm, như trên mặt cầu.

::: check chk:jac-computing
1. Với những $n$ nào thì @alg:jac-conjugate tìm được điểm liên hợp đầu tiên trên $S^n$?
2. Điểm liên hợp đầu tiên trong $\mathbb{C}P^n$ có bội $1$. Dấu của $\det A$ có đổi cả tại $\pi$ không?
3. Bạn sẽ sửa thuật toán thế nào để tìm các tiêu điểm của một siêu mặt?
:::
