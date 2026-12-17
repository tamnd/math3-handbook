---
title: Hình học hyperbolic bằng máy tính
source: content/G2-classical-geometry/10-hyperboloid/07-hyb-compute.md
source_hash: "fabf8e73"
translator: agent
reviewed_by: ""
---

Trong mô hình hyperboloid, một điểm là một vectơ gồm ba số, một đường thẳng là pháp vectơ đơn vị của nó, và một phép đẳng cự là một ma trận $3 \times 3$. Gói examples/G2/hyper tính toán với chúng bằng số dấu phẩy động, và Chương 11 và 12 dùng lại nó.

## Khoảng cách với độ chính xác đầy đủ

Công thức $d = \operatorname{arcosh}(-\langle x, y \rangle)$ mất một nửa số chữ số với các điểm gần nhau: gần $1$, $\operatorname{arcosh} t \approx \sqrt{2(t - 1)}$, nên một sai số làm tròn $10^{-16}$ ở $t$ cho một sai số $10^{-8}$ ở $d$. Chương trình dùng đẳng thức từ chứng minh của @lem:hyb-swap:
$$\langle x - y, x - y \rangle = 2 (\cosh d - 1) = 4 \sinh^2 \frac{d}{2}, \qquad d = 2 \operatorname{arsinh} \frac{\sqrt{\langle x - y, x - y \rangle}}{2}.$$
Hiệu $x - y$ giữ được độ chính xác tương đối đầy đủ, và $d$ cũng vậy. Đoạn mã cũng chứa phép phản xạ của @def:hyb-reflection và pháp vectơ của @lem:hyb-swap.

```go file=examples/G2/hyper/hyper.go region=reflection
// Form returns the Lorentz form <x, y> = x1 y1 + x2 y2 - x3 y3.
func Form(x, y Vec) float64 {
    return x[0]*y[0] + x[1]*y[1] - x[2]*y[2]
}

// Dist returns the distance of two points of the hyperboloid. It is
// arcosh(-<x, y>), computed as 2 arsinh(|x - y|/2) with |v|^2 = <v, v>,
// which keeps full accuracy when x and y are close.
func Dist(x, y Vec) float64 {
    d := Add(x, Scale(-1, y))
    return 2 * math.Asinh(math.Sqrt(math.Max(0, Form(d, d)))/2)
}

// Reflection returns the matrix of x -> x - 2 <x, n> n, the reflection in
// the line with the spacelike unit normal n.
func Reflection(n Vec) Mat {
    var r Mat
    jn := Vec{n[0], n[1], -n[2]} // <x, n> = jn . x
    for i := range 3 {
        for j := range 3 {
            r[i][j] = -2 * n[i] * jn[j]
        }
        r[i][i]++
    }
    return r
}

// Bisector returns the unit normal of the reflection that swaps the
// distinct points x and y: the vector x - y scaled to <n, n> = 1.
func Bisector(x, y Vec) Vec {
    d := Add(x, Scale(-1, y))
    return Scale(1/math.Sqrt(Form(d, d)), d)
}
```

## Ba phép phản xạ

Chứng minh của @thm:hyb-three-reflections trở thành các bước sau.

::: algorithm alg:hyb-decompose (Một phép đẳng cự dưới dạng các phép phản xạ)
1. cho $A$ thuộc $\mathrm{O}^+(2,1)$, tính $p = A e_3$
2. nếu $p \ne e_3$, đặt $n_1 = (p - e_3) / \sqrt{\langle p - e_3, p - e_3 \rangle}$ và thay $A$ bằng $r_{n_1} A$, ma trận này giữ cố định $e_3$
3. đọc khối $2 \times 2$ $Q$ ở góc trên bên trái của $A$
4. nếu $\det Q < 0$, $Q$ là phép phản xạ qua đường thẳng tạo góc $t$, trong đó $2t$ là góc của cột đầu tiên của $Q$; thêm pháp vectơ $(-\sin t, \cos t, 0)$
5. nếu không, $Q$ là một phép quay một góc $t$; nếu $t \ne 0$, thêm các pháp vectơ $(-\sin(t/2), \cos(t/2), 0)$ và $(0, 1, 0)$
:::

Các pháp vectơ của bước 5 thuộc về các đường thẳng tạo góc $t / 2$ và $0$, và tích các phép phản xạ qua chúng là một phép quay góc $t$ (@prop:hyb-two-reflections).

```go file=examples/G2/hyper/hyper.go region=decompose
// Decompose returns at most three unit normals n1, ..., nk such that
// A = R(n1) ... R(nk), for A in O+(2,1) and R = Reflection.
func Decompose(a Mat, tol float64) []Vec {
    var ns []Vec
    p := a.Apply(Origin)
    if Dist(p, Origin) > tol {
        n := Bisector(p, Origin) // R(n) swaps p and the origin
        ns = append(ns, n)
        a = Mul(Reflection(n), a) // now a fixes the origin
    }
    // a acts on the plane x3 = 0 by the 2 by 2 block q.
    q00, q01, q10 := a[0][0], a[0][1], a[1][0]
    if q00*a[1][1]-q01*q10 < 0 { // one reflection
        t := math.Atan2(q10, q00) / 2 // the mirror is at the angle t
        return append(ns, Vec{-math.Sin(t), math.Cos(t), 0})
    }
    t := math.Atan2(q10, q00) // a rotation by t
    if math.Abs(t) > tol {
        ns = append(ns, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
    }
    return ns
}
```

## Phân loại và giải

::: algorithm alg:hyb-classify (Loại của một phép đẳng cự)
1. cho $A$ thuộc $\mathrm{O}^+(2,1)$ và một dung sai $\varepsilon$, tính $\det A$ và $\operatorname{tr} A$
2. nếu $\det A < 0$, báo rằng $A$ đảo ngược hướng
3. nếu $\operatorname{tr} A < 3 - \varepsilon$, báo eliptic; nếu $\operatorname{tr} A > 3 + \varepsilon$, báo một phép tịnh tiến
4. nếu không, báo ánh xạ đồng nhất nếu $A$ cách $I$ không quá $\varepsilon$, và báo parabolic nếu ngược lại
:::

Đây là @thm:hyb-classification. Phép làm tròn đẩy vết của một ma trận parabolic ra khỏi $3$, nên phép kiểm tra cần một dung sai.

::: algorithm alg:hyb-solve (Giải một tam giác từ các cạnh của nó)
1. cho các cạnh $a$, $b$, $c$ của một tam giác, tính $\cos \alpha = (\cosh b \cosh c - \cosh a) / (\sinh b \sinh c)$
2. kẹp giá trị vào $[-1, 1]$ và lấy $\arccos$
3. làm tương tự cho $\beta$ và $\gamma$ với các cạnh được hoán vị
:::

Hàm Solve làm theo @thm:hyb-law-cosines. Với các cạnh $1$, $1.5$ và $2$, nó cho các góc $0.3295$, $0.6264$ và $1.6237$, với độ hụt $0.5620$.

Các phép kiểm thử kiểm tra các hàm tới $10^{-12}$. Chúng kiểm tra rằng mỗi phép phản xạ thuộc nhóm, có định thức $-1$, và đổi chỗ hai điểm dùng để dựng nó. Với $1000$ phép đẳng cự ngẫu nhiên, chúng nhân các phép phản xạ của Decompose và so sánh với ma trận. Với các tam giác ngẫu nhiên, chúng đặt các đỉnh, đo các góc, và so sánh với Solve, định lý sin và @thm:hyb-angle-sum.

::: check chk:hyb-compute
1. Tìm pháp vectơ mà bước 2 của @alg:hyb-decompose cho với $A = B_2$.
2. @alg:hyb-classify báo gì cho ma trận $J$ nhân $-1$, tức là $\operatorname{diag}(-1, -1, 1)$?
3. Vì sao chương trình không tính khoảng cách bằng $\operatorname{arcosh}(-\langle x, y \rangle)$?
:::
