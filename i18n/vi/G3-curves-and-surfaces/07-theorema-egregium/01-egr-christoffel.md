---
title: Hệ khung của một bản đồ và các ký hiệu Christoffel
source: content/G3-curves-and-surfaces/07-theorema-egregium/01-egr-christoffel.md
source_hash: "28056942"
translator: agent
reviewed_by: ""
---

Một đường cong trong không gian có hệ khung Frenet, và các phương trình Frenet của Chương 1 cho đạo hàm của hệ khung theo chính hệ khung đó. Một bản đồ của một mặt cũng có một hệ khung. Tại mỗi điểm của một bản đồ $\mathbf{x}$, các vectơ $\mathbf{x}_u$, $\mathbf{x}_v$ và pháp tuyến bản đồ $\mathbf{N}$ là một cơ sở của $\mathbb{R}^3$. Ta viết các đạo hàm của ba vectơ này trong cơ sở đó. Trong chương này mọi bản đồ đều trơn, để ta có thể lấy đạo hàm mọi cấp và đổi thứ tự của chúng theo @thm:schwarz.

## Các đạo hàm của hệ khung

Các đạo hàm của $\mathbf{N}$ là tiếp xúc, vì $\langle \mathbf{N}, \mathbf{N} \rangle = 1$, và @eq:gmap-weingarten cho chúng trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$. Các đạo hàm của $\mathbf{x}_u$ và $\mathbf{x}_v$ là các đạo hàm cấp hai $\mathbf{x}_{uu}$, $\mathbf{x}_{uv} = \mathbf{x}_{vu}$ và $\mathbf{x}_{vv}$. Chúng có một phần pháp tuyến và một phần tiếp xúc. Các phần pháp tuyến là $e$, $f$, $g$ theo @eq:gmap-efg, vì $\langle \mathbf{N}, \mathbf{x}_u \rangle = \langle \mathbf{N}, \mathbf{x}_v \rangle = 0$. Ta đặt tên cho các hệ số của các phần tiếp xúc.

::: definition def:egr-christoffel (Ký hiệu Christoffel)
Cho $\mathbf{x} \colon U \to S$ là một bản đồ với pháp tuyến bản đồ $\mathbf{N}$. Các **ký hiệu Christoffel** của $\mathbf{x}$ là sáu hàm $\Gamma^k_{ij}$ trên $U$, với $k = 1, 2$ và $ij = 11, 12, 22$, sao cho
$$ \begin{aligned} \mathbf{x}_{uu} &= \Gamma^1_{11}\,\mathbf{x}_u + \Gamma^2_{11}\,\mathbf{x}_v + e\,\mathbf{N} , \\ \mathbf{x}_{uv} &= \Gamma^1_{12}\,\mathbf{x}_u + \Gamma^2_{12}\,\mathbf{x}_v + f\,\mathbf{N} , \\ \mathbf{x}_{vv} &= \Gamma^1_{22}\,\mathbf{x}_u + \Gamma^2_{22}\,\mathbf{x}_v + g\,\mathbf{N} . \end{aligned} $$ {#eq:egr-frame}
Ta cũng viết $\Gamma^k_{21} = \Gamma^k_{12}$, vì $\mathbf{x}_{vu} = \mathbf{x}_{uv}$.
:::

::: lean def:egr-christoffel
:::

Chỉ số $1$ thay cho $u$ và chỉ số $2$ thay cho $v$. Vậy $\Gamma^k_{ij}$ là hệ số của vectơ cơ sở thứ $k$ trong đạo hàm của vectơ cơ sở thứ $i$ theo hướng thứ $j$. Cùng nhau, @eq:egr-frame và @eq:gmap-weingarten cho các đạo hàm của toàn bộ hệ khung. Chúng là các [phương trình Gauss-Weingarten]{.idx}, và chúng đóng vai trò của các phương trình Frenet. @fig:egr-frame cho thấy hệ khung dọc theo một đường tọa độ.

::: figure fig:egr-frame {fig=g3-egr-frame width=1.0}
Hệ khung $\mathbf{x}_u$ (xanh lam), $\mathbf{x}_v$ (cam) và $\mathbf{N}$ (xanh lục) của bản đồ mặt xuyến tại năm điểm của đường tọa độ $v = 0.6$ (trái). Hệ khung quay và các vectơ của nó đổi độ dài dọc theo đường cong. Phải: ba thành phần của $\mathbf{x}_{uu}$ trong hệ khung, $\Gamma^1_{11} = 0$, $\Gamma^2_{11} = (A + R\cos v)\sin v/R$ và $e$, như các hàm của $v$, với $A = 2$ và $R = 0.8$. Chúng không phụ thuộc vào $u$, vì mặt xuyến là một mặt tròn xoay, nên chúng không đổi dọc theo đường cong ở bên trái. Các chấm đánh dấu $v = 0.6$.
:::

## Các ký hiệu từ dạng cơ bản thứ nhất

Các phương trình Gauss-Weingarten trông như dữ liệu ngoại tại. Các hệ số $e$, $f$, $g$ và $a_{ij}$ phụ thuộc vào pháp tuyến. Các ký hiệu Christoffel thì không: chúng được xác định bởi $E$, $F$, $G$ và các đạo hàm cấp một của chúng.

::: proposition prop:egr-christoffel-formulas (Các ký hiệu Christoffel từ E, F, G)
Các ký hiệu Christoffel của một bản đồ là nghiệm của ba hệ tuyến tính
$$ \begin{aligned} E\,\Gamma^1_{11} + F\,\Gamma^2_{11} &= \tfrac12 E_u , & F\,\Gamma^1_{11} + G\,\Gamma^2_{11} &= F_u - \tfrac12 E_v , \\ E\,\Gamma^1_{12} + F\,\Gamma^2_{12} &= \tfrac12 E_v , & F\,\Gamma^1_{12} + G\,\Gamma^2_{12} &= \tfrac12 G_u , \\ E\,\Gamma^1_{22} + F\,\Gamma^2_{22} &= F_v - \tfrac12 G_u , & F\,\Gamma^1_{22} + G\,\Gamma^2_{22} &= \tfrac12 G_v . \end{aligned} $$ {#eq:egr-christoffel-systems}
Mỗi hệ có ma trận $M$ của @eq:ffm-matrix, nên nó có đúng một nghiệm. Nếu $F = 0$, thì
$$ \Gamma^1_{11} = \frac{E_u}{2E} , \quad \Gamma^2_{11} = -\frac{E_v}{2G} , \quad \Gamma^1_{12} = \frac{E_v}{2E} , \quad \Gamma^2_{12} = \frac{G_u}{2G} , \quad \Gamma^1_{22} = -\frac{G_u}{2E} , \quad \Gamma^2_{22} = \frac{G_v}{2G} . $$ {#eq:egr-christoffel-orthogonal}
:::

::: proof
Lấy tích vô hướng của mỗi dòng của @eq:egr-frame với $\mathbf{x}_u$ và với $\mathbf{x}_v$. Số hạng pháp tuyến biến mất, và còn lại vế trái của @eq:egr-christoffel-systems. Với vế phải ta cần sáu tích của các đạo hàm cấp hai với $\mathbf{x}_u$ và $\mathbf{x}_v$. Các đạo hàm của $E = \langle \mathbf{x}_u, \mathbf{x}_u \rangle$ và $G = \langle \mathbf{x}_v, \mathbf{x}_v \rangle$ cho
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_u \rangle = \tfrac12 E_u , \quad \langle \mathbf{x}_{uv}, \mathbf{x}_u \rangle = \tfrac12 E_v , \quad \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \tfrac12 G_u , \quad \langle \mathbf{x}_{vv}, \mathbf{x}_v \rangle = \tfrac12 G_v . $$
Các đạo hàm của $F = \langle \mathbf{x}_u, \mathbf{x}_v \rangle$ cho $F_u = \langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{uv} \rangle$ và $F_v = \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{vv} \rangle$. Vậy
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \tfrac12 E_v , \qquad \langle \mathbf{x}_{vv}, \mathbf{x}_u \rangle = F_v - \tfrac12 G_u . $$ {#eq:egr-second-products}
Điều này cho @eq:egr-christoffel-systems. Định thức của mỗi hệ là $EG - F^2 > 0$. Khi $F = 0$ mỗi hệ tách thành hai phương trình, mỗi phương trình một ẩn, và nghiệm của chúng là @eq:egr-christoffel-orthogonal.
:::

::: lean prop:egr-christoffel-formulas
:::

::: example ex:egr-polar (Mặt phẳng trong tọa độ cực)
Bản đồ $\mathbf{x}(r, \theta) = (r\cos\theta, r\sin\theta, 0)$ với $r > 0$ có $E = 1$, $F = 0$, $G = r^2$. Theo @eq:egr-christoffel-orthogonal các ký hiệu khác không duy nhất là
$$ \Gamma^1_{22} = -r , \qquad \Gamma^2_{12} = \frac1r . $$
Ta có thể thấy điều này trực tiếp: $\mathbf{x}_{\theta\theta} = -(r\cos\theta, r\sin\theta, 0) = -r\,\mathbf{x}_r$ và $\mathbf{x}_{r\theta} = (-\sin\theta, \cos\theta, 0) = \frac1r\,\mathbf{x}_\theta$. Vậy các ký hiệu Christoffel của một mặt phẳng dẹt không nhất thiết bằng không. Chúng phụ thuộc vào tọa độ cũng như vào mặt.
:::

::: example ex:egr-revolution (Mặt tròn xoay)
Với bản đồ $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ của @prop:gcv-revolution, $E = \varphi^2$, $F = 0$, $G = 1$. Vậy $E_u = 0$ và $E_v = 2\varphi\varphi'$, và @eq:egr-christoffel-orthogonal cho
$$ \Gamma^1_{12} = \frac{\varphi'}{\varphi} , \qquad \Gamma^2_{11} = -\varphi\varphi' , $$
với bốn ký hiệu còn lại bằng không. Với mặt xuyến, $\varphi(v) = A + R\cos v$ là một hàm của góc $v$, mà góc này không phải độ dài cung. Khi đó $G = R^2$, và ký hiệu thứ hai là $-\varphi\varphi'/R^2$.
:::

Một phép đẳng cự địa phương $\boldsymbol{\varphi}$ biến một bản đồ $\mathbf{x}$ thành một bản đồ $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ có cùng $E$, $F$, $G$ (@thm:ffm-isometry-criterion). Theo @prop:egr-christoffel-formulas, hai bản đồ cũng có cùng các ký hiệu Christoffel. Một con bọ sống trên mặt và chỉ đo được độ dài có thể tính chúng. Chương 8 cho thấy ý nghĩa của chúng đối với con bọ: chúng cho phần tiếp xúc của gia tốc của một đường cong.

## Tính các ký hiệu

Mệnh đề cho một thuật toán chỉ cần ba hàm $E$, $F$, $G$. Nó không cần một ánh xạ vào không gian.

::: algorithm alg:egr-christoffel (Các ký hiệu Christoffel từ một mêtric)
Đầu vào: các hàm $E$, $F$, $G$ trên $U$, một điểm $(u, v)$ và một bước $h$.

1. Tính sáu đạo hàm cấp một của $E$, $F$, $G$ tại $(u, v)$ bằng sai phân trung tâm với bước $h$.
2. Với mỗi $ij = 11, 12, 22$, lập vế phải của @eq:egr-christoffel-systems và giải hệ với ma trận $M$ bằng quy tắc Cramer.
3. Trả về sáu ký hiệu.
:::

::: lean alg:egr-christoffel
:::

```go file=examples/G3/surface/intrinsic.go region=christoffel
// Christoffel returns the symbols Gamma^k_ij at (u, v) as gam[k][i][j], where the index 0 stands for u and
// 1 for v. For each pair i, j it solves the two equations E Gamma^1 + F Gamma^2 = a, F Gamma^1 + G Gamma^2 = b,
// whose right sides a, b are the derivatives of E, F, G, found by central differences with the step h.
func Christoffel(m Metric, u, v, h float64) (gam [2][2][2]float64) {
    s := sample(m, u, v, h)
    E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
    Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
    Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
    rhs := [2][2][2]float64{
        {{Eu / 2, Fu - Ev/2}, {Ev / 2, Gu / 2}},
        {{Ev / 2, Gu / 2}, {Fv - Gu/2, Gv / 2}},
    }
    det := E*G - F*F
    for i := 0; i < 2; i++ {
        for j := 0; j < 2; j++ {
            a, b := rhs[i][j][0], rhs[i][j][1]
            gam[0][i][j] = (G*a - F*b) / det
            gam[1][i][j] = (E*b - F*a) / det
        }
    }
    return gam
}
```

Một `Metric` là một hàm Go trả về $E$, $F$, $G$ tại một điểm. Hàm `Induced` biến một bản đồ thành mêtric mà @alg:ffm-coefficients tính. Các phép kiểm thử kiểm tra mặt phẳng tọa độ cực của @ex:egr-polar tới $10^{-7}$. Trên mặt xuyến chúng còn kiểm tra @eq:egr-frame: vectơ $\mathbf{x}_{uu} - \Gamma^1_{11}\mathbf{x}_u - \Gamma^2_{11}\mathbf{x}_v$ pháp tuyến với mặt.

::: check chk:egr-christoffel
1. Tìm các ký hiệu Christoffel của bản đồ $(u, v, 0)$ của mặt phẳng và của bản đồ $(\cos u, \sin u, v)$ của mặt trụ.
2. Một bản đồ có $E = G = \lambda(u, v)$ và $F = 0$. Viết sáu ký hiệu Christoffel của nó bằng $\lambda$ và các đạo hàm của nó.
:::
