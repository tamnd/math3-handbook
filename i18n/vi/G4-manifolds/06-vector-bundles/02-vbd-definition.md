---
title: Phân thớ vectơ
source: content/G4-manifolds/06-vector-bundles/02-vbd-definition.md
source_hash: "66ff78d4"
translator: agent
reviewed_by: ""
---

Định nghĩa đòi hỏi hai đặc điểm của @sec:vbd-pictures: một không gian vectơ phía trên mỗi điểm, và một cấu trúc tích trên các tập mở nhỏ tôn trọng các phép toán.

::: definition def:vbd-vector-bundle (Phân thớ vectơ)
Cho $M$ là một đa tạp trơn và $k \ge 0$ là một số nguyên. Một **phân thớ vectơ** trơn hạng $k$ trên $M$ là một đa tạp trơn $E$ cùng với một toàn ánh trơn $\pi \colon E \to M$ sao cho:

1. mỗi thớ $E_p = \pi^{-1}(p)$ là một không gian vectơ thực có số chiều $k$;
2. mỗi điểm của $M$ có một lân cận mở $U$ với một vi phôi $\Phi \colon \pi^{-1}(U) \to U \times \mathbb{R}^k$ biến mỗi thớ $E_p$, $p \in U$, lên $\{ p \} \times \mathbb{R}^k$ bằng một đẳng cấu tuyến tính.

Đa tạp $E$ là không gian toàn phần, $M$ là không gian đáy và $\pi$ là phép chiếu. Một phân thớ hạng $1$ là một phân thớ đường thẳng.
:::

::: definition def:vbd-trivialization (Tầm thường hóa địa phương)
Một ánh xạ $\Phi$ như trong điều kiện 2 của @def:vbd-vector-bundle là một **tầm thường hóa địa phương** của $E$ trên $U$. Ta viết $\Phi(\xi) = (\pi(\xi), \Phi_p(\xi))$ với $\xi \in E_p$, để $\Phi_p \colon E_p \to \mathbb{R}^k$ là một đẳng cấu tuyến tính. Một tầm thường hóa địa phương trên toàn bộ $M$ là một tầm thường hóa toàn cục.
:::

@fig:vbd-trivialization vẽ hai tầm thường hóa địa phương của cùng một phân thớ đường thẳng trên hai khoảng giao nhau. Mỗi tầm thường hóa làm thẳng phân thớ trên khoảng của riêng nó, và chúng sai khác nhau một thừa số trên mỗi thớ.

::: figure fig:vbd-trivialization {fig=g4-vbd-trivialization width=1.0}
Một phân thớ đường thẳng trên một khoảng $U_\alpha \cup U_\beta$, được vẽ thành một dải các đường thẳng. (a) Tầm thường hóa $\Phi_\alpha$ trên $U_\alpha$ làm cho các đường thẳng trên $U_\alpha$ thẳng đứng và đánh dấu các độ cao $\pm 1$. (b) Tầm thường hóa $\Phi_\beta$ trên $U_\beta$ làm điều tương tự với các vạch đánh dấu khác. (c) Trên phần giao, độ cao theo $\Phi_\alpha$ bằng $g_{\alpha\beta}(p)$ nhân với độ cao theo $\Phi_\beta$, và thừa số $g_{\alpha\beta}(p)$ thay đổi theo $p$.
:::

## Các ví dụ đầu tiên

::: example ex:vbd-product (Các phân thớ tích)
$M \times \mathbb{R}^k$ với $\pi(p, v) = p$ là một phân thớ hạng $k$, với ánh xạ đồng nhất là một tầm thường hóa toàn cục. Mặt trụ $E_0$ của @ex:vbd-cylinder là trường hợp $M = S^1$, $k = 1$.
:::

::: example ex:vbd-tangent (Phân thớ tiếp xúc và phân thớ đối tiếp xúc)
Cho $M$ là một đa tạp trơn $n$ chiều và $(U, \varphi) = (x^i)$ là một bản đồ trơn. Ánh xạ
$$ \Phi \Big( p, \sum_{i=1}^n v^i \frac{\partial}{\partial x^i}\Big|_p \Big) = \big( p, \, (v^1, \dots, v^n) \big) $$ {#eq:vbd-tangent-trivialization}
biến $\pi^{-1}(U) \subseteq TM$ lên $U \times \mathbb{R}^n$, và nó tuyến tính trên mỗi không gian tiếp xúc. Hợp tiếp với $\varphi \times \mathrm{id}$, nó là bản đồ tự nhiên @eq:tgt-natural-chart của $TM$, nên nó là một vi phôi. Do đó $TM$ là một phân thớ vectơ hạng $n$ theo @thm:tgt-tangent-bundle, và mỗi bản đồ cho một tầm thường hóa địa phương. Tương tự, các thành phần $(\xi_1, \dots, \xi_n)$ của $\sum_i \xi_i \, dx^i|_p$ cho các tầm thường hóa địa phương của $T^*M$ (@def:tgt-cotangent-bundle).
:::

Dải Möbius $E_1$ có các tầm thường hóa địa phương @eq:vbd-mobius-chart, nhưng ta chưa biến nó thành một đa tạp trơn. @prop:vbd-mobius dưới đây làm việc này bằng một cách dựng tổng quát.

## Hàm chuyển

Hai tầm thường hóa địa phương trên hai tập giao nhau so sánh cùng một thớ với $\mathbb{R}^k$ theo hai cách. Chúng sai khác nhau một ma trận khả nghịch tại mỗi điểm. Ta viết $\mathrm{GL}(k, \mathbb{R})$ cho nhóm các ma trận thực khả nghịch cỡ $k \times k$, một tập mở của $\mathbb{R}^{k^2}$.

::: definition def:vbd-transition (Hàm chuyển)
Cho $\Phi_\alpha$ và $\Phi_\beta$ là các tầm thường hóa địa phương của $E$ trên $U_\alpha$ và $U_\beta$. Với $p \in U_\alpha \cap U_\beta$, ánh xạ $\Phi_{\alpha, p} \circ \Phi_{\beta, p}^{-1}$ là một đẳng cấu tuyến tính của $\mathbb{R}^k$. Ma trận $g_{\alpha\beta}(p)$ của nó được định nghĩa bởi
$$ \Phi_\alpha \circ \Phi_\beta^{-1}(p, v) = \big( p, \, g_{\alpha\beta}(p) \, v \big) , \qquad p \in U_\alpha \cap U_\beta , \ v \in \mathbb{R}^k . $$ {#eq:vbd-transition}
Ánh xạ $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}(k, \mathbb{R})$ là **hàm chuyển** từ $\Phi_\beta$ sang $\Phi_\alpha$.
:::

Hàm chuyển là trơn. Cột thứ $j$ của nó tại $p$ là thành phần thứ hai của $\Phi_\alpha \circ \Phi_\beta^{-1}(p, \mathbf{e}_j)$, một hàm trơn theo $p$.

::: example ex:vbd-tangent-transition (Các hàm chuyển của TM)
Cho $(U_\alpha, (x^i))$ và $(U_\beta, (\tilde{x}^j))$ là các bản đồ, với các tầm thường hóa @eq:vbd-tangent-trivialization. Theo @eq:tgt-change-components, các thành phần $v^i$ trong bản đồ $\tilde{x}$ trở thành $\sum_i (\partial x^j/\partial \tilde{x}^i) \, v^i$ trong bản đồ $x$. Vậy hàm chuyển $g_{\alpha\beta}(p)$ của $TM$ là ma trận Jacobi của $\varphi_\alpha \circ \varphi_\beta^{-1}$ tại $\varphi_\beta(p)$. Với $T^*M$, nó là nghịch đảo của chuyển vị của ma trận này, theo @eq:tgt-covector-change.
:::

Với $TS^2$ và các bản đồ chiếu nổi $\varphi_N$ và $\varphi_S$, hàm chuyển từ $\varphi_N$ sang $\varphi_S$ là ma trận Jacobi của phép nghịch đảo @eq:smf-inversion. Với $\mathbf{u} = \varphi_N(p)$, nó là
$$ g_{SN}(p) = D\Big( \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} \Big) = \frac{1}{\lVert \mathbf{u} \rVert^4} \big( \lVert \mathbf{u} \rVert^2 I - 2 \mathbf{u}\mathbf{u}^{\mathsf T} \big) . $$ {#eq:vbd-ts2-transition}
Trên xích đạo $\lVert \mathbf{u} \rVert = 1$, ma trận này là $I - 2\mathbf{u}\mathbf{u}^{\mathsf T}$, phép phản xạ qua đường thẳng trực giao với $\mathbf{u}$. @sec:vbd-clutching đọc ra một số vòng quấn từ nó.

## Điều kiện đối chu trình

::: theorem thm:vbd-cocycle (Hàm chuyển và điều kiện đối chu trình)
1. Cho $(\Phi_\alpha)$ là các tầm thường hóa địa phương của một phân thớ vectơ hạng $k$ trên các tập $U_\alpha$, với các hàm chuyển $g_{\alpha\beta}$. Khi đó $g_{\alpha\alpha}(p) = I$ với $p \in U_\alpha$, và
$$ g_{\alpha\beta}(p) \, g_{\beta\gamma}(p) = g_{\alpha\gamma}(p) , \qquad p \in U_\alpha \cap U_\beta \cap U_\gamma . $$ {#eq:vbd-cocycle}
2. Ngược lại, cho $(U_\alpha)$ là một phủ mở của một đa tạp trơn $n$ chiều $M$, và cho $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}(k, \mathbb{R})$ là các ánh xạ trơn với $g_{\alpha\alpha} = I$ và @eq:vbd-cocycle. Khi đó có một phân thớ vectơ $\pi \colon E \to M$ hạng $k$ với các tầm thường hóa địa phương $\Phi_\alpha$ trên $U_\alpha$ có các hàm chuyển là các ánh xạ $g_{\alpha\beta}$.
:::

Quy tắc @eq:vbd-cocycle là **điều kiện đối chu trình**, và một họ $(g_{\alpha\beta})$ thỏa nó là một đối chu trình. Với $\gamma = \alpha$, nó cho $g_{\alpha\beta} \, g_{\beta\alpha} = I$, nên $g_{\beta\alpha}(p) = g_{\alpha\beta}(p)^{-1}$.

::: proof
1. $\Phi_\alpha \circ \Phi_\alpha^{-1}$ là ánh xạ đồng nhất, và $(\Phi_\alpha \circ \Phi_\beta^{-1}) \circ (\Phi_\beta \circ \Phi_\gamma^{-1}) = \Phi_\alpha \circ \Phi_\gamma^{-1}$ trên $U_\alpha \cap U_\beta \cap U_\gamma$. Ta so sánh các ma trận ở hai vế.

2. Trên các bộ ba $(\alpha, p, v)$ với $p \in U_\alpha$ và $v \in \mathbb{R}^k$, đặt $(\beta, p, w) \sim (\alpha, p, g_{\alpha\beta}(p) w)$. Quan hệ này có tính phản xạ vì $g_{\alpha\alpha} = I$, đối xứng vì $g_{\beta\alpha} = g_{\alpha\beta}^{-1}$, và bắc cầu theo @eq:vbd-cocycle. Gọi $E$ là tập các lớp $[\alpha, p, v]$, và đặt $\pi[\alpha, p, v] = p$. Thớ $E_p$ là một không gian vectơ thông qua một $\alpha$ bất kỳ có $p \in U_\alpha$, bởi $[\alpha, p, v] + [\alpha, p, w] = [\alpha, p, v + w]$. Điều này không phụ thuộc vào $\alpha$, vì $g_{\alpha\beta}(p)$ tuyến tính.

Với mỗi $\alpha$ và mỗi bản đồ $(V, \varphi)$ của $M$ có $V \subseteq U_\alpha$, đặt $\psi[\alpha, p, v] = (\varphi(p), v)$ trên $\pi^{-1}(V)$. Ta kiểm tra các điều kiện của @thm:smf-chart-lemma cho các ánh xạ này vào $\mathbb{R}^{n + k}$. Mỗi $\psi$ là một song ánh lên tập mở $\varphi(V) \times \mathbb{R}^k$. Ảnh của một phần giao là $\varphi(V \cap V') \times \mathbb{R}^k$, là một tập mở. Với một ánh xạ thứ hai $\psi'$ như vậy, có $V' \subseteq U_\beta$, ánh xạ chuyển là
$$ \psi' \circ \psi^{-1}(\mathbf{x}, v) = \big( \varphi' \circ \varphi^{-1}(\mathbf{x}), \ g_{\beta\alpha}(\varphi^{-1}(\mathbf{x})) \, v \big) , $$
và nó trơn. Có đếm được tập $V$ như vậy phủ $M$, vì $M$ đếm được thứ hai. Hai điểm của $E$ trong cùng một thớ nằm trong cùng một miền, và hai điểm ở hai thớ khác nhau nằm trong nghịch ảnh của hai tập $V$ rời nhau, vì $M$ Hausdorff. Vậy $E$ là một đa tạp trơn có số chiều $n + k$.

Trong các bản đồ này, $\pi$ là $(\mathbf{x}, v) \mapsto \mathbf{x}$ hợp tiếp với $\varphi^{-1}$, nên nó trơn. Ánh xạ $\Phi_\alpha[\alpha, p, v] = (p, v)$ là một song ánh từ $\pi^{-1}(U_\alpha)$ lên $U_\alpha \times \mathbb{R}^k$, tuyến tính trên các thớ. Trong các bản đồ, nó là ánh xạ đồng nhất, nên nó là một vi phôi. Cuối cùng $\Phi_\alpha \circ \Phi_\beta^{-1}(p, w) = \Phi_\alpha[\beta, p, w] = \Phi_\alpha[\alpha, p, g_{\alpha\beta}(p) w] = (p, g_{\alpha\beta}(p) w)$.
:::

Với $TM$, điều kiện đối chu trình chính là quy tắc dây chuyền: ma trận Jacobi của $\varphi_\alpha \circ \varphi_\gamma^{-1}$ là tích của các ma trận Jacobi của $\varphi_\alpha \circ \varphi_\beta^{-1}$ và $\varphi_\beta \circ \varphi_\gamma^{-1}$. Ta có thể kiểm tra nó bằng số trên $TS^2$. Ngoài $\varphi_N$ và $\varphi_S$, mặt cầu còn có sáu bản đồ đồ thị: trên bán cầu mà tọa độ $x^i$ có dấu cố định, ta bỏ tọa độ đó đi.

::: algorithm alg:vbd-cocycle (Điều kiện đối chu trình cho TS^2)
Đầu vào: ba bản đồ $a$, $b$, $c$ của $S^2$, mỗi bản đồ cho bởi một công thức $\varphi$ trơn trên một tập mở của $\mathbb{R}^3$, cùng với nghịch đảo $\psi$ của nó; một điểm $p$ thuộc miền chung của chúng.

1. Với hai trong các bản đồ, tính $g_{ba}(p) = D\varphi_b(p) \, D\psi_a(\varphi_a(p))$, một ma trận $2 \times 3$ nhân với một ma trận $3 \times 2$. Theo quy tắc dây chuyền, đây là ma trận Jacobi của $\varphi_b \circ \psi_a$ tại $\varphi_a(p)$.
2. Tính $g_{ca}(p)$, $g_{cb}(p)$ và $g_{ba}(p)$ theo cách này.

Đầu ra: phần tử lớn nhất của $\lvert g_{ca}(p) - g_{cb}(p) \, g_{ba}(p) \rvert$, mà theo @thm:vbd-cocycle thì bằng $0$.
:::

```go file=examples/G4/bundle/bundle.go region=cocycle
// Chart is a chart of S^2 with the derivatives that the transition functions of TS^2 need. Phi is the chart, given
// by a formula that is smooth on an open set of R^3, and DPhi is the 2 by 3 matrix of its derivative there. Psi is
// the inverse of the chart, and DPsi the 3 by 2 matrix of its derivative, whose columns span the tangent plane.
type Chart struct {
    Name string
    In   func(p Vec3) bool
    Phi  func(p Vec3) Vec2
    Psi  func(u Vec2) Vec3
    DPhi func(p Vec3) [2][3]float64
    DPsi func(u Vec2) [3][2]float64
}

// North is the stereographic chart (x, y)/(1 - z) from the north pole, defined off the north pole.
var North = Chart{
    Name: "N",
    In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
    Psi: func(u Vec2) Vec3 {
        s := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (s - 1) / (s + 1)}
    },
    DPhi: func(p Vec3) [2][3]float64 {
        d := 1 - p[2]
        return [2][3]float64{{1 / d, 0, p[0] / (d * d)}, {0, 1 / d, p[1] / (d * d)}}
    },
    DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, 1) },
}

// South is the stereographic chart (x, y)/(1 + z) from the south pole, defined off the south pole.
var South = Chart{
    Name: "S",
    In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
    Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
    Psi: func(u Vec2) Vec3 {
        s := u[0]*u[0] + u[1]*u[1]
        return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (1 - s) / (s + 1)}
    },
    DPhi: func(p Vec3) [2][3]float64 {
        d := 1 + p[2]
        return [2][3]float64{{1 / d, 0, -p[0] / (d * d)}, {0, 1 / d, -p[1] / (d * d)}}
    },
    DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, -1) },
}

// stereoInvD is the derivative of u -> (2u, e(|u|^2 - 1))/(|u|^2 + 1), the inverse of North for e = 1 and of
// South for e = -1.
func stereoInvD(u Vec2, e float64) [3][2]float64 {
    s := u[0]*u[0] + u[1]*u[1]
    q := (s + 1) * (s + 1)
    var d [3][2]float64
    for j := 0; j < 2; j++ {
        for i := 0; i < 2; i++ {
            d[i][j] = -4 * u[i] * u[j] / q
        }
        d[j][j] += 2 / (s + 1)
        d[2][j] = e * 4 * u[j] / q
    }
    return d
}

// Graph returns the graph chart of the hemisphere where the coordinate i has the sign s (1 or -1): it drops the
// coordinate i, and its inverse puts back s*sqrt(1 - |u|^2) in that place.
func Graph(i int, s float64) Chart {
    keep := [2]int{(i + 1) % 3, (i + 2) % 3}
    if keep[0] > keep[1] {
        keep[0], keep[1] = keep[1], keep[0]
    }
    var dphi [2][3]float64
    dphi[0][keep[0]], dphi[1][keep[1]] = 1, 1
    name := []string{"x", "y", "z"}[i] + map[bool]string{true: "+", false: "-"}[s > 0]
    return Chart{
        Name: name,
        In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
        Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
        Psi: func(u Vec2) Vec3 {
            var p Vec3
            p[keep[0]], p[keep[1]] = u[0], u[1]
            p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
            return p
        },
        DPhi: func(Vec3) [2][3]float64 { return dphi },
        DPsi: func(u Vec2) [3][2]float64 {
            var d [3][2]float64
            d[keep[0]][0], d[keep[1]][1] = 1, 1
            r := math.Sqrt(1 - u[0]*u[0] - u[1]*u[1])
            d[i][0], d[i][1] = -s*u[0]/r, -s*u[1]/r
            return d
        },
    }
}

// Transition returns the transition function g_ba(p) of TS^2 at a point p of the overlap of the charts a and b:
// the Jacobian matrix of Phi_b o Psi_a at Phi_a(p), as the product DPhi_b(p) DPsi_a(Phi_a(p)) by the chain rule.
// It sends the components of a tangent vector in the chart a to its components in the chart b.
func Transition(a, b Chart, p Vec3) Mat2 {
    db, da := b.DPhi(p), a.DPsi(a.Phi(p))
    var g Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            for k := 0; k < 3; k++ {
                g[i][j] += db[i][k] * da[k][j]
            }
        }
    }
    return g
}

// Mul returns the product AB.
func Mul(A, B Mat2) Mat2 {
    var C Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            C[i][j] = A[i][0]*B[0][j] + A[i][1]*B[1][j]
        }
    }
    return C
}

// CocycleDefect returns the largest entry of |g_ca(p) - g_cb(p) g_ba(p)| at a point p of the three charts, which
// the cocycle condition says is 0.
func CocycleDefect(a, b, c Chart, p Vec3) float64 {
    lhs, rhs := Transition(a, c, p), Mul(Transition(b, c, p), Transition(a, b, p))
    d := 0.0
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            d = math.Max(d, math.Abs(lhs[i][j]-rhs[i][j]))
        }
    }
    return d
}

// InversionJacobian is the closed form of the transition from North to South, the Jacobian of u -> u/|u|^2:
// (|u|^2 I - 2 u u^T)/|u|^4.
func InversionJacobian(u Vec2) Mat2 {
    s := u[0]*u[0] + u[1]*u[1]
    var g Mat2
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            g[i][j] = -2 * u[i] * u[j] / (s * s)
        }
        g[i][i] += 1 / s
    }
    return g
}
```

Phép thử `TestCocycle` lấy mẫu $1000$ điểm ngẫu nhiên trên mỗi phần giao bộ ba của các bản đồ đồ thị $x^+, y^+, z^+$, của $x^-, y^+, z^-$ và của $z^-, x^+, y^-$, và của $\varphi_N, \varphi_S$ và $x^+$. Các sai lệch lớn nhất vào khoảng $4 \times 10^{-14}$, $6 \times 10^{-14}$, $5 \times 10^{-14}$ và $5 \times 10^{-15}$, tức là các sai số làm tròn. Tích theo thứ tự sai, $g_{ba} \, g_{cb}$, lệch khỏi $g_{ca}$ hơn $10^{-3}$ tại một điểm thử. Phép thử `TestStereographicTransition` so sánh $g_{SN}$ với công thức dạng đóng @eq:vbd-ts2-transition.

## Ánh xạ phân thớ

::: definition def:vbd-bundle-map (Đồng cấu phân thớ)
Cho $\pi \colon E \to M$ và $\pi' \colon E' \to M'$ là các phân thớ vectơ. Một **đồng cấu phân thớ** trên một ánh xạ trơn $f \colon M \to M'$ là một ánh xạ trơn $F \colon E \to E'$ với $\pi' \circ F = f \circ \pi$ và tuyến tính trên mỗi thớ, như một ánh xạ $E_p \to E'_{f(p)}$. Khi $M' = M$ và $f = \mathrm{id}$, nó là một đồng cấu phân thớ trên $M$. Một đẳng cấu phân thớ là một đồng cấu phân thớ trên $M$ có nghịch đảo cũng là một đồng cấu phân thớ. Các phân thớ đẳng cấu được ký hiệu $E \cong E'$.
:::

Trong các tầm thường hóa địa phương trên $U$, một đồng cấu phân thớ trên $M$ có dạng $(p, v) \mapsto (p, A(p) v)$ với một ánh xạ trơn $A$ từ $U$ vào tập các ma trận cỡ $k' \times k$.

::: lemma lem:vbd-fibrewise-iso (Đẳng cấu trên các thớ)
Một đồng cấu phân thớ $F \colon E \to E'$ trên $M$ là đẳng cấu tuyến tính trên mỗi thớ thì là một đẳng cấu phân thớ.
:::

::: proof
$F$ là một song ánh, và nghịch đảo của nó tuyến tính trên mỗi thớ. Gần mỗi điểm, chọn các tầm thường hóa địa phương $\Phi$ của $E$ và $\Phi'$ của $E'$ trên cùng một tập $U$. Khi đó $\Phi' \circ F \circ \Phi^{-1}(p, v) = (p, A(p) v)$ với $A(p)$ khả nghịch, và $\Phi \circ F^{-1} \circ \Phi'^{-1}(p, w) = (p, A(p)^{-1} w)$. Các phần tử của $A(p)^{-1}$ trơn theo quy tắc Cramer, nên $F^{-1}$ trơn.
:::

Hai đối chu trình trên cùng một phủ cho các phân thớ đẳng cấu khi $g'_{\alpha\beta} = \lambda_\alpha \, g_{\alpha\beta} \, \lambda_\beta^{-1}$ với các ánh xạ trơn $\lambda_\alpha \colon U_\alpha \to \mathrm{GL}(k, \mathbb{R})$: các ánh xạ $[\alpha, p, v] \mapsto [\alpha, p, \lambda_\alpha(p) v]$ khớp với nhau thành một đẳng cấu. Một phân thớ $E$ với các tầm thường hóa $\Phi_\alpha$ đẳng cấu với phân thớ mà @thm:vbd-cocycle dựng từ các hàm chuyển của nó, qua $\xi \mapsto [\alpha, \pi(\xi), \Phi_{\alpha, \pi(\xi)}(\xi)]$. Vậy phân thớ đó là duy nhất sai khác một đẳng cấu. Bây giờ ta có thể biến dải Möbius thành một phân thớ trơn, từ một đối chu trình trên hai cung.

::: proposition prop:vbd-mobius (Phân thớ Möbius)
Phủ $S^1$ bởi $U_1 = S^1 \setminus \{ (1, 0) \}$ và $U_2 = S^1 \setminus \{ (-1, 0) \}$. Phần giao của chúng là hợp của nửa trên mở $A$ và nửa dưới mở $B$ của đường tròn. Đặt
$$ g_{12} = 1 \ \text{trên } A , \qquad g_{12} = -1 \ \text{trên } B , $$ {#eq:vbd-mobius-cocycle}
với $g_{21} = g_{12}^{-1} = g_{12}$ và $g_{11} = g_{22} = 1$. Đây là một đối chu trình, và phân thớ của nó là dải Möbius $E_1$: các ánh xạ @eq:vbd-mobius-chart với $t_0 = 0$ và $t_0 = -\pi$ là các tầm thường hóa địa phương có hàm chuyển này. Đối chu trình hằng $1$ cho mặt trụ $E_0$. Hai phân thớ này không đẳng cấu.
:::

::: proof
Với hai tập, mỗi bộ ba chỉ số dưới đều có một chỉ số lặp lại, và @eq:vbd-cocycle rút về $g_{12} g_{21} = 1$, điều này đúng. Cho $\Phi_1$ và $\Phi_2$ là các ánh xạ @eq:vbd-mobius-chart với $t_0 = 0$ và $t_0 = -\pi$, trên $U_1$ và $U_2$. Một điểm $[t, v]$ trên $A$ có góc $t \in (0, \pi)$, góc này nằm trong cả hai khoảng $(0, 2\pi)$ và $(-\pi, \pi)$, nên $\Phi_1$ và $\Phi_2$ đều cho độ cao $v$, và $g_{12} = 1$. Một điểm trên $B$ có góc $t \in (\pi, 2\pi)$ đối với $\Phi_1$. Đối với $\Phi_2$, ta phải viết nó thành $[t - 2\pi, -v]$, với $t - 2\pi \in (-\pi, 0)$. Vậy $\Phi_1 \circ \Phi_2^{-1}(p, w) = (p, -w)$, và $g_{12} = -1$. Ta cho $E_1$ cấu trúc trơn của phân thớ của @thm:vbd-cocycle, qua song ánh biến $[t, v]$ thành $[i, p, \Phi_{i, p}[t, v]]$ với $p \in U_i$. Các tầm thường hóa $(p, v) \mapsto (p, v)$ trên $U_1$ và $U_2$ có hàm chuyển $1$, nên đối chu trình hằng cho $E_0$. Một đẳng cấu $E_0 \to E_1$ sẽ biến lát cắt $(p, 1)$ thành một lát cắt của $E_1$ không triệt tiêu tại điểm nào, điều mà @ex:vbd-mobius-section loại trừ.
:::

@fig:vbd-mobius-cocycle cho thấy cách dán: hai dải, mỗi dải nằm trên một cung, được dán thẳng trên $A$ và dán có lật trên $B$.

::: figure fig:vbd-mobius-cocycle {fig=g4-vbd-mobius-cocycle width=1.0}
Dải Möbius từ đối chu trình @eq:vbd-mobius-cocycle. (a) Các dải $U_1 \times \mathbb{R}$ và $U_2 \times \mathbb{R}$ được vẽ thành hai hình chữ nhật trên các cung có góc $(0, 2\pi)$ và $(-\pi, \pi)$. Trên nửa trên $A$, các độ cao khớp nhau. Trên nửa dưới $B$, độ cao $v$ của một dải được dán với độ cao $-v$ của dải kia. (b) Dải thu được, với các độ cao đã đánh dấu ở hình (a).
:::

::: check chk:vbd-definition
1. Cho $\Phi_\alpha$ và $\Phi_\beta$ là các tầm thường hóa của một phân thớ đường thẳng trên $U$ với $\Phi_\beta = 2\Phi_\alpha$ trên mỗi thớ. Hỏi $g_{\alpha\beta}$ bằng bao nhiêu?
2. Tìm $g_{SN}$ của @eq:vbd-ts2-transition tại $\mathbf{u} = (2, 0)$, và kiểm tra rằng định thức của nó bằng $-1/\lVert \mathbf{u} \rVert^4$.
3. Trên phủ của @prop:vbd-mobius, đặt $g_{12} = -1$ trên $A$ và $g_{12} = 1$ trên $B$. Đây là phân thớ nào?
:::
