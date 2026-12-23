---
title: Mặt bằng máy tính
source: content/G3-curves-and-surfaces/03-regular-surfaces/07-rsf-numeric.md
source_hash: "94a688b0"
translator: agent
reviewed_by: ""
---

Một chương trình nhìn một mặt qua một bản đồ: một hàm trả về điểm $\mathbf{x}(u, v)$. Từ một hàm như vậy, nó có thể tìm các đạo hàm riêng, pháp tuyến đơn vị và phần tử diện tích, kiểm tra tính chính quy của bản đồ, và phủ một mảnh của mặt bằng các tam giác. Mục này làm bốn việc đó. Các Chương 4 đến 8 và 11 mở rộng gói Go `surface` được xây dựng ở đây.

## Pháp tuyến và tính chính quy

Một sai phân trung tâm với bước $h$ cho $\mathbf{x}_u$ và $\mathbf{x}_v$ với sai số bậc $h^2$, như với đường cong trong Chương 1.

::: algorithm alg:rsf-surface (Pháp tuyến, phần tử diện tích và tính chính quy của một bản đồ)
Đầu vào: một bản đồ $\mathbf{x}$, một điểm $(u, v)$, một bước $h$ và một dung sai $\epsilon$.

1. Tính $\mathbf{x}_u \approx (\mathbf{x}(u + h, v) - \mathbf{x}(u - h, v))/2h$ và $\mathbf{x}_v$ theo cùng cách.
2. Tính $\mathbf{c} = \mathbf{x}_u \times \mathbf{x}_v$ và phần tử diện tích $a = \lVert \mathbf{c} \rVert$.
3. Nếu $a \le \epsilon$, báo rằng bản đồ không chính quy tại $(u, v)$ với dung sai này. Ngược lại trả về $\mathbf{c}/a$ và $a$.
4. Để kiểm tra một hình chữ nhật, chạy các bước 1 và 2 trên một lưới điểm và trả về giá trị $a$ nhỏ nhất cùng điểm nơi nó xảy ra.
:::

::: lean alg:rsf-surface
:::

```go file=examples/G3/surface/surface.go region=normal
// Partials returns central difference approximations of x_u and x_v at (u, v) with the step h. The errors are
// of order h^2.
func Partials(x Patch, u, v, h float64) (xu, xv Vec) {
    xu = x(u+h, v).Sub(x(u-h, v)).Scale(1 / (2 * h))
    xv = x(u, v+h).Sub(x(u, v-h)).Scale(1 / (2 * h))
    return xu, xv
}

// Normal returns the unit normal x_u x x_v / |x_u x x_v| at (u, v) and the area element |x_u x x_v|. The third
// result is false when the area element is at most eps, so that x is not regular there to this tolerance.
func Normal(x Patch, u, v, h, eps float64) (Vec, float64, bool) {
    xu, xv := Partials(x, u, v, h)
    c := xu.Cross(xv)
    a := c.Norm()
    if a <= eps {
        return Vec{}, a, false
    }
    return c.Scale(1 / a), a, true
}
```

Một phép kiểm tra trên lưới không chứng minh được tính chính quy, vì $a$ có thể triệt tiêu giữa các điểm lưới. Nó tìm ra những nơi bản đồ gần suy biến, và nó kiểm tra các công thức của chương này. Với bản đồ mặt cầu theo kinh độ và vĩ độ, các phép kiểm tra cho $\mathbf{N} = \mathbf{p}$ và $a = \cos v$ tới $10^{-8}$, và kết quả thứ ba là false tại hai cực. Với mặt xuyến có $A = 2$ và $R = 0.8$, phần tử diện tích nhỏ nhất trên một lưới $60 \times 60$ là $R(A - R) = 0.96$, trên đường tròn trong $v = \pi$, như @prop:rsf-revolution khẳng định.

Tính chính quy không cho một bản đồ đơn ánh. [Mặt Enneper]{.idx}
$$ \mathbf{x}(u, v) = \Big( u - \frac{u^3}{3} + uv^2, \ v - \frac{v^3}{3} + vu^2, \ u^2 - v^2 \Big) $$ {#eq:rsf-enneper}
có phần tử diện tích $(1 + u^2 + v^2)^2 \ge 1$, và phép kiểm tra tìm được giá trị nhỏ nhất $1$ tại gốc tọa độ. Nhưng trên các hình vuông lớn nó tự cắt. Hàm `MinSeparation` của gói tìm khoảng cách nhỏ nhất giữa ảnh của hai điểm lưới có tham số cách nhau ít nhất $0.5$. Nó là $0.49$ trên $[-1, 1]^2$ và $0.005$ trên $[-2.5, 2.5]^2$. @exr:rsf-enneper tìm nơi sự tự cắt bắt đầu.

## Lưới và diện tích

Một [lưới tam giác]{.idx} của một bản đồ lấy mẫu nó trên một lưới điểm, cắt mỗi ô dọc theo một đường chéo và giữ lại các tam giác. Diện tích của nó xấp xỉ diện tích của mảnh mặt.

::: algorithm alg:rsf-mesh (Lưới tam giác và diện tích của nó)
Đầu vào: một bản đồ $\mathbf{x}$, một hình chữ nhật $[u_0, u_1] \times [v_0, v_1]$ và các số $n_u$, $n_v$.

1. Đặt $\mathbf{p}_{ij} = \mathbf{x}(u_i, v_j)$ trên lưới gồm $(n_u + 1)(n_v + 1)$ điểm cách đều.
2. Cắt mỗi ô thành các tam giác $\mathbf{p}_{ij}\mathbf{p}_{i+1,j}\mathbf{p}_{i+1,j+1}$ và $\mathbf{p}_{ij}\mathbf{p}_{i+1,j+1}\mathbf{p}_{i,j+1}$.
3. Trả về tổng diện tích các tam giác $\tfrac12 \lVert (\mathbf{b} - \mathbf{a}) \times (\mathbf{c} - \mathbf{a}) \rVert$.
:::

::: lean alg:rsf-mesh
:::

```go file=examples/G3/surface/surface.go region=mesh
// Mesh is a grid of points of a patch: P[i][j] = x(u_i, v_j) with u_i and v_j equally spaced.
type Mesh struct {
    P [][]Vec
}

// Grid samples x on the grid of (nu+1)(nv+1) points of the rectangle [u0, u1] x [v0, v1].
func Grid(x Patch, u0, u1, v0, v1 float64, nu, nv int) Mesh {
    p := make([][]Vec, nu+1)
    for i := range p {
        u := u0 + (u1-u0)*float64(i)/float64(nu)
        p[i] = make([]Vec, nv+1)
        for j := range p[i] {
            p[i][j] = x(u, v0+(v1-v0)*float64(j)/float64(nv))
        }
    }
    return Mesh{P: p}
}

// triangle returns the area of the triangle a, b, c.
func triangle(a, b, c Vec) float64 {
    return b.Sub(a).Cross(c.Sub(a)).Norm() / 2
}

// Area returns the area of the mesh: each cell of the grid is cut along a diagonal into two triangles, and the
// areas of the triangles are added.
func (m Mesh) Area() float64 {
    s := 0.0
    for i := 0; i+1 < len(m.P); i++ {
        for j := 0; j+1 < len(m.P[i]); j++ {
            a, b, c, d := m.P[i][j], m.P[i+1][j], m.P[i+1][j+1], m.P[i][j+1]
            s += triangle(a, b, c) + triangle(a, c, d)
        }
    }
    return s
}
```

@fig:rsf-mesh cho thấy một lưới như vậy trên mặt cầu. Với $2n \times n$ ô theo kinh độ và vĩ độ, sai số của diện tích mặt cầu $4\pi$ là $4.13 \cdot 10^{-2}$, $1.03 \cdot 10^{-2}$, $2.58 \cdot 10^{-3}$ và $6.46 \cdot 10^{-4}$ với $n = 25, 50, 100, 200$. Mỗi lần nhân đôi chia nó cho $4$, nên sai số có bậc $1/n^2$. Mặt xuyến với $A = 2$, $R = 0.8$ trên một lưới $200 \times 100$ cho $63.1486$, so với giá trị đúng $4\pi^2AR = 63.1655$.

::: figure fig:rsf-mesh {fig=g3-rsf-mesh width=1.0}
Bên trái: một lưới của mặt cầu với $16 \times 8$ ô được cắt thành các tam giác. Bên phải: sai số của diện tích lưới theo $n$, trên các trục lôgarit, với một đường nét đứt có hệ số góc $-2$.
:::

Lưới phải luôn là một lưới tốt. Đèn lồng Schwarz của N2 (@prop:schwarz-lantern) đặt các đỉnh của nó trên một mặt trụ. Khi các đường tròn xích lại gần nhau nhanh hơn nhiều so với các điểm trên mỗi đường tròn, như với $L(m, m^3)$, các tam giác bị gấp lại và diện tích dần tới vô cùng. Trong @alg:rsf-mesh, mỗi tam giác có hai cạnh dọc theo các đường tọa độ, có độ dài bậc $1/n$, và góc giữa chúng dần tới góc giữa $\mathbf{x}_u$ và $\mathbf{x}_v$. Điều này giữ cho các tam giác gần với các mặt phẳng tiếp xúc.

::: check chk:rsf-numeric
1. Vì sao một phép kiểm tra trên lưới với $a > 0$ tại mỗi điểm lưới không chứng minh được rằng một bản đồ là chính quy?
2. Sai số của diện tích mặt cầu có bậc $1/n^2$. Cần bao nhiêu ô để sai số nhỏ hơn $10^{-6}$?
:::
