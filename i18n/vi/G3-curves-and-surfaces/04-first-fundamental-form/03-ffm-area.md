---
title: "Diện tích"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/03-ffm-area.md
source_hash: "fa8c13ac"
translator: agent
reviewed_by: ""
---

Cuốn N2 đã định nghĩa [[surface-area|diện tích mặt]] của một mảnh là tích phân của $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ (@def:surface-area). Theo @eq:ffm-gram, hàm dưới dấu tích phân này là $\sqrt{EG - F^2}$. Vậy diện tích của một miền trên một mặt là một hàm của dạng cơ bản thứ nhất, và nó không phụ thuộc vào bản đồ.

## Diện tích của một miền

Một hình chữ nhật tham số nhỏ $[u, u + \Delta u] \times [v, v + \Delta v]$ được ánh xạ thành một mảnh của $S$ gần với hình bình hành dựng trên $\Delta u\,\mathbf{x}_u$ và $\Delta v\,\mathbf{x}_v$, như trong @fig:ffm-area. Diện tích của nó là $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, \Delta u \, \Delta v = \sqrt{EG - F^2}\,\Delta u\,\Delta v$.

::: figure fig:ffm-area {fig=g3-ffm-area width=0.8}
Một miền $R$ trên một mặt xuyến, ảnh của một hình chữ nhật tham số $Q$. Một ô nhỏ của $Q$ được ánh xạ thành một mảnh của $R$ gần với hình bình hành dựng trên $\Delta u\,\mathbf{x}_u$ và $\Delta v\,\mathbf{x}_v$.
:::

::: definition def:ffm-area (Diện tích của một miền)
Cho $\mathbf{x} \colon U \to S$ là một bản đồ, và cho $Q \subseteq U$ là một miền đóng và bị chặn trên đó tích phân kép được định nghĩa. Diện tích của $R = \mathbf{x}(Q)$ là
$$ A(R) = \iint_Q \sqrt{EG - F^2} \, du \, dv . $$ {#eq:ffm-area}
:::

::: lean def:ffm-area
:::

::: theorem thm:ffm-area-invariant (Diện tích không phụ thuộc vào bản đồ)
Cho $\bar{\mathbf{x}} \colon \bar U \to S$ là một bản đồ thứ hai và $\bar Q \subseteq \bar U$ là một miền với $\bar{\mathbf{x}}(\bar Q) = R$. Khi đó @eq:ffm-area cho cùng một số với $\bar{\mathbf{x}}$ và $\bar Q$ như với $\mathbf{x}$ và $Q$.
:::

::: proof
Theo @thm:rsf-change-of-parameters, phép đổi tham số $\boldsymbol{\phi} = \mathbf{x}^{-1} \circ \bar{\mathbf{x}}$ là một vi phôi từ một tập mở chứa $\bar Q$ lên một tập mở chứa $Q$, và $\boldsymbol{\phi}(\bar Q) = Q$. Theo @eq:ffm-change,
$$ \sqrt{\bar E \bar G - \bar F^2} = \big( \sqrt{EG - F^2} \circ \boldsymbol{\phi} \big) \, \lvert \det D\boldsymbol{\phi} \rvert . $$
Định lý đổi biến (@thm:change-of-variables) biến tích phân của vế phải trên $\bar Q$ thành tích phân của $\sqrt{EG - F^2}$ trên $Q$.
:::

Đây là @thm:surface-area-reparametrization của cuốn N2 trong ngôn ngữ của chương này. Một miền không nằm trong một bản đồ được cắt thành các mảnh nằm trong một bản đồ, có các cạnh chung là các đường cong. Các cạnh có diện tích $0$, nên tổng diện tích của các mảnh không phụ thuộc vào cách cắt.

::: example ex:ffm-torus-area (Mặt xuyến và mặt dây xích)
1. Mặt xuyến của @prop:ffm-revolution có $EG - F^2 = R^2 (A + R\cos v)^2$. Một bản đồ phủ nó trừ hai đường tròn, vốn có diện tích $0$. Vậy diện tích của nó là $\int_0^{2\pi}\!\int_0^{2\pi} R(A + R\cos v)\,du\,dv = 4\pi^2 AR$.
2. Mảnh $\lvert v \rvert \le c$ của mặt dây xích trong @ex:ffm-catenoid có $\sqrt{EG - F^2} = \cosh^2 v$. Vì $\cosh^2 v = (1 + \cosh 2v)/2$, diện tích của nó là
$$ 2\pi \int_{-c}^{c} \cosh^2 v \, dv = 2\pi \big( c + \sinh c \cosh c \big) . $$
Mảnh $0 \le u \le 2\pi$, $\lvert v \rvert \le c$ của mặt đinh ốc $\mathbf{y}$ có cùng các hệ số, nên nó có cùng diện tích.
:::

::: example ex:ffm-cap (Một chỏm cầu)
Chỏm của mặt cầu đơn vị phía trên vĩ độ $\varphi_0$, nếu bỏ qua một nửa kinh tuyến có diện tích $0$, là ảnh của $[0, 2\pi] \times [\varphi_0, \pi/2]$ trong bản đồ @eq:rsf-spherical. Theo @eq:ffm-sphere, $\sqrt{EG - F^2} = \cos\varphi$, và
$$ A = \int_0^{2\pi} \!\! \int_{\varphi_0}^{\pi/2} \cos\varphi \, d\varphi \, d\theta = 2\pi \, (1 - \sin\varphi_0) . $$
Chỏm có chiều cao $h = 1 - \sin\varphi_0$, nên diện tích của nó là $2\pi h$. Cuốn N2 đã gặp quy tắc này của Archimedes, và @thm:ffm-archimedes giải thích nó.
:::

## Tính diện tích bằng máy tính

Công thức trung điểm áp dụng cho @eq:ffm-area cho một cách thứ hai để tính diện tích, bên cạnh lưới của @alg:rsf-mesh.

```go file=examples/G3/surface/form.go region=area
// Area returns the area of x on [u0, u1] x [v0, v1] by the midpoint rule on an nu x nv grid, with the integrand
// sqrt(EG - F^2).
func Area(x Patch, u0, u1, v0, v1 float64, nu, nv int, h float64) float64 {
    du, dv := (u1-u0)/float64(nu), (v1-v0)/float64(nv)
    sum := 0.0
    for i := 0; i < nu; i++ {
        for j := 0; j < nv; j++ {
            e, f, g := FirstForm(x, u0+(float64(i)+0.5)*du, v0+(float64(j)+0.5)*dv, h)
            sum += math.Sqrt(math.Max(e*g-f*f, 0))
        }
    }
    return sum * du * dv
}
```

Trên mặt cầu với $2n \times n$ ô, công thức trung điểm cho $4\pi + 8.27 \cdot 10^{-3}$ với $n = 25$ và $4\pi + 1.29 \cdot 10^{-4}$ với $n = 200$. Sai số gần với $\pi^3/(6n^2)$, khoảng một phần năm sai số của lưới và ngược dấu với nó (@exr:ffm-mesh-area). Trên mặt xuyến, hàm dưới dấu tích phân là một đa thức lượng giác theo $v$, và một lưới $60 \times 30$ cho $4\pi^2 AR$ chính xác tới $10^{-7}$.

::: check chk:ffm-area
1. Viết diện tích của phần $0 < u < 1$, $0 < v < 1$ của bản đồ đồ thị $\mathbf{x}(u, v) = (u, v, uv)$ dưới dạng một tích phân, và giải thích vì sao nó lớn hơn $1$.
2. Phần nào của mặt cầu đơn vị nằm giữa các vĩ độ $-30^\circ$ và $30^\circ$?
:::
