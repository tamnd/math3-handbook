---
title: "Các dạng trong tọa độ"
source: content/G3-curves-and-surfaces/05-gauss-map/06-gmap-coordinates.md
source_hash: "bb904d2c"
translator: agent
reviewed_by: ""
---

Toán tử hình dạng được định nghĩa không cần tọa độ, nhưng ta tính nó trong một bản đồ. Mục này viết ma trận của nó theo $E$, $F$, $G$ và $e$, $f$, $g$. Nó tìm các độ cong chính như là nghiệm của một phương trình bậc hai, và tính toán cụ thể cho các mặt tròn xoay và mặt xuyến.

## Các phương trình Weingarten

Trong một bản đồ $\mathbf{x}$, các vectơ $\mathbf{N}_u$ và $\mathbf{N}_v$ nằm trong mặt phẳng tiếp xúc, nên chúng là tổ hợp của $\mathbf{x}_u$ và $\mathbf{x}_v$:
$$ \mathbf{N}_u = a_{11}\,\mathbf{x}_u + a_{21}\,\mathbf{x}_v , \qquad \mathbf{N}_v = a_{12}\,\mathbf{x}_u + a_{22}\,\mathbf{x}_v . $$ {#eq:gmap-weingarten}
Ma trận $A = (a_{ij})$ là ma trận của $d\mathbf{N}_{\mathbf{p}}$ trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$, và $-A$ là ma trận của $W_{\mathbf{p}}$.

::: theorem thm:gmap-weingarten (Các phương trình Weingarten)
Với các ma trận $M$ của @eq:ffm-matrix và $B$ của @eq:gmap-matrix,
$$ A = -M^{-1} B , $$
tức là
$$ a_{11} = \frac{fF - eG}{EG - F^2} , \quad a_{12} = \frac{gF - fG}{EG - F^2} , \quad a_{21} = \frac{eF - fE}{EG - F^2} , \quad a_{22} = \frac{fF - gE}{EG - F^2} . $$
:::

::: proof
Lấy tích trong của @eq:gmap-weingarten với $\mathbf{x}_u$ và $\mathbf{x}_v$ và dùng @lem:gmap-second-form-coefficients:
$$ -e = \langle \mathbf{N}_u, \mathbf{x}_u \rangle = a_{11}E + a_{21}F , \qquad -f = \langle \mathbf{N}_u, \mathbf{x}_v \rangle = a_{11}F + a_{21}G , $$
$$ -f = \langle \mathbf{N}_v, \mathbf{x}_u \rangle = a_{12}E + a_{22}F , \qquad -g = \langle \mathbf{N}_v, \mathbf{x}_v \rangle = a_{12}F + a_{22}G . $$
Bốn phương trình này nói rằng $MA = -B$. Ma trận $M$ khả nghịch, với $M^{-1} = \frac{1}{EG - F^2}\begin{pmatrix} G & -F \\ -F & E \end{pmatrix}$, và nhân $-M^{-1}B$ ra ta được bốn phần tử.
:::

::: lean thm:gmap-weingarten
:::

Ma trận $M^{-1}B$ của $W_{\mathbf{p}}$ không nhất thiết đối xứng. Dù vậy ánh xạ vẫn tự liên hợp, đối với tích trong $M$ của các tọa độ, như @thm:gmap-self-adjoint đã nói.

## Độ cong chính trong một bản đồ

Một số $k$ là trị riêng của $M^{-1}B$ khi và chỉ khi $\det(M^{-1}B - kI) = 0$, tức là khi $\det(B - kM) = 0$. Viết ra, đây là phương trình bậc hai
$$ (EG - F^2)\,k^2 - (eG - 2fF + gE)\,k + (eg - f^2) = 0 . $$ {#eq:gmap-principal-equation}
Các nghiệm của nó là $k_1$ và $k_2$, nên theo hệ thức Vi-ét
$$ k_1 k_2 = \frac{eg - f^2}{EG - F^2} , \qquad k_1 + k_2 = \frac{eG - 2fF + gE}{EG - F^2} . $$ {#eq:gmap-det-trace}
Đây là [[determinant|định thức]] và [[trace|vết]] của $W_{\mathbf{p}}$, và Chương 6 biến chúng thành hai bất biến chính của một mặt. Vì $EG - F^2 > 0$, điểm là eliptic, hyperbolic hay parabolic tùy theo $eg - f^2$ dương, âm hay bằng không, miễn là $B \ne 0$.

Một vectơ tiếp xúc $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v \ne \mathbf{0}$ là phương chính khi $B\binom{a}{b} = k\,M\binom{a}{b}$ với một $k$ nào đó. Vì $M\binom{a}{b} \ne \mathbf{0}$, điều này đúng khi hai vectơ $M\binom{a}{b}$ và $B\binom{a}{b}$ song song, tức là
$$ (fE - eF)\,a^2 + (gE - eG)\,ab + (gF - fG)\,b^2 = 0 . $$ {#eq:gmap-lines-equation}
Một đường cong $t \mapsto \mathbf{x}(u(t), v(t))$ là một đường cong chính khi $(a, b) = (u', v')$ là nghiệm của @eq:gmap-lines-equation tại mỗi $t$. Tương tự, nó là một đường tiệm cận khi
$$ e\,u'^2 + 2f\,u'v' + g\,v'^2 = 0 . $$ {#eq:gmap-asymptotic-equation}
Khi $F = f = 0$, phương trình @eq:gmap-lines-equation trở thành $(gE - eG)\,ab = 0$. Vậy các đường tọa độ là các đường cong chính, với các độ cong chính $e/E$ dọc theo $\mathbf{x}_u$ và $g/G$ dọc theo $\mathbf{x}_v$.

## Mặt tròn xoay và mặt xuyến

Ở đây $e$, $f$, $g$ là tên các hệ số của dạng thứ hai, nên ta viết đường cong sinh của @eq:rsf-revolution là $(\varphi(v), \psi(v))$, với $\varphi > 0$ và tốc độ đơn vị, $\varphi'^2 + \psi'^2 = 1$.

::: example ex:gmap-revolution (Một mặt tròn xoay)
Bản đồ $\mathbf{x}(u, v) = (\varphi(v)\cos u, \ \varphi(v)\sin u, \ \psi(v))$ có $E = \varphi^2$, $F = 0$, $G = 1$ theo @prop:ffm-revolution. Các đạo hàm riêng của nó là $\mathbf{x}_u = (-\varphi\sin u, \varphi\cos u, 0)$ và $\mathbf{x}_v = (\varphi'\cos u, \varphi'\sin u, \psi')$, với
$$ \mathbf{x}_u \times \mathbf{x}_v = \varphi\,(\psi'\cos u, \ \psi'\sin u, \ -\varphi') , \qquad \mathbf{N} = (\psi'\cos u, \ \psi'\sin u, \ -\varphi') . $$
Từ $\mathbf{x}_{uu} = (-\varphi\cos u, -\varphi\sin u, 0)$, $\mathbf{x}_{uv} = (-\varphi'\sin u, \varphi'\cos u, 0)$ và $\mathbf{x}_{vv} = (\varphi''\cos u, \varphi''\sin u, \psi'')$,
$$ e = -\varphi\,\psi' , \qquad f = 0 , \qquad g = \varphi''\psi' - \varphi'\psi'' . $$
Vậy các độ cong chính là $-\psi'/\varphi$ dọc theo các vĩ tuyến và $\varphi''\psi' - \varphi'\psi''$ dọc theo các kinh tuyến. Độ cong thứ hai bằng đối của độ cong có dấu của đường cong sinh trong mặt phẳng $xz$.
:::

Mặt xuyến với $\varphi = A + R\cos v$ và $\psi = R\sin v$, $A > R > 0$, không có đường cong sinh với tốc độ đơn vị, nên ta tính trực tiếp. Pháp tuyến bản đồ của nó là $\mathbf{N} = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$, tức pháp tuyến hướng ra ngoài, và
$$ E = (A + R\cos v)^2 , \quad F = 0 , \quad G = R^2 , \qquad e = -\cos v\,(A + R\cos v) , \quad f = 0 , \quad g = -R . $$ {#eq:gmap-torus}
Các độ cong chính là $-\cos v/(A + R\cos v)$ dọc theo các vĩ tuyến và $-1/R$ dọc theo các kinh tuyến. Tích của chúng $\cos v / (R(A + R\cos v))$ cùng dấu với $\cos v$. Vậy nửa ngoài của mặt xuyến là eliptic, nửa trong là hyperbolic, còn đường tròn trên cùng và đường tròn dưới cùng $v = \pm\pi/2$ là parabolic, như @fig:gmap-point-types cho thấy. Các đường tiệm cận của @fig:gmap-asymptotic là nghiệm của @eq:gmap-asymptotic-equation, mà ở đây có dạng $\cos v\,(A + R\cos v)\,u'^2 + R\,v'^2 = 0$.

::: figure fig:gmap-point-types {fig=g3-gmap-point-types width=0.7}
Mặt xuyến với $A = 2$ và $R = 0.8$. Nửa ngoài, màu đậm, là eliptic; nửa trong, màu nhạt, là hyperbolic; hai đường tròn nơi chúng gặp nhau là parabolic.
:::

## Tính độ cong chính bằng máy tính

::: algorithm alg:gmap-principal (Độ cong chính trong một bản đồ)
Đầu vào: một bản đồ $\mathbf{x}$, một điểm $(u, v)$ và một bước $h$.

1. Tính $E$, $F$, $G$ như trong @alg:ffm-coefficients, và pháp tuyến bản đồ $\mathbf{N}$.
2. Tính $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$, $\mathbf{x}_{vv}$ bằng sai phân trung tâm với bước $h$, và $e$, $f$, $g$ theo @eq:gmap-efg.
3. Đặt $m = (eG - 2fF + gE)/(2(EG - F^2))$ và $d = (eg - f^2)/(EG - F^2)$, tức nửa vết và định thức của $M^{-1}B$. Trả về $k_{1,2} = m \pm \sqrt{\max(m^2 - d, 0)}$.
4. Với phương của $k_1$, lấy hàng $(r, s)$ lớn hơn của $B - k_1 M$; nghiệm của $(B - k_1M)\binom{a}{b} = \mathbf{0}$ là $(a, b) = (s, -r)$. Tại một điểm rốn cả hai hàng đều triệt tiêu và mọi phương đều là phương chính. Trả về $a\,\mathbf{x}_u + b\,\mathbf{x}_v$ chuẩn hóa về độ dài $1$, và tích có hướng của nó với $\mathbf{N}$.
:::

::: lean alg:gmap-principal
:::

```go file=examples/G3/surface/shape.go region=second
// SecondForm returns the coefficients e = <N, x_uu>, f = <N, x_uv> and g = <N, x_vv> of the second fundamental
// form at (u, v), with the unit normal N = x_u x x_v / |x_u x x_v| and the second partial derivatives by central
// differences with the step h. The errors are of order h^2 plus rounding errors of order 1e-16 / h^2, so h near
// 1e-4 is a good choice.
func SecondForm(x Patch, u, v, h float64) (e, f, g float64) {
    n, _, _ := Normal(x, u, v, h, 0)
    c := x(u, v)
    xuu := x(u+h, v).Add(x(u-h, v)).Sub(c.Scale(2)).Scale(1 / (h * h))
    xvv := x(u, v+h).Add(x(u, v-h)).Sub(c.Scale(2)).Scale(1 / (h * h))
    xuv := x(u+h, v+h).Sub(x(u+h, v-h)).Sub(x(u-h, v+h)).Add(x(u-h, v-h)).Scale(1 / (4 * h * h))
    return n.Dot(xuu), n.Dot(xuv), n.Dot(xvv)
}
```

```go file=examples/G3/surface/shape.go region=principal
// Principal returns the principal curvatures k1 >= k2 of x at (u, v) for the normal x_u x x_v, and unit principal
// directions d1 and d2 in R^3. The curvatures are the eigenvalues of M^{-1}B, where M and B are the matrices of
// the first and the second fundamental form, and a direction for k is a nonzero solution of (B - kM)c = 0. At an
// umbilic, where B = kM, every direction is principal, and d1 is x_u / |x_u|.
func Principal(x Patch, u, v, h float64) (k1, k2 float64, d1, d2 Vec) {
    E, F, G := FirstForm(x, u, v, h)
    e, f, g := SecondForm(x, u, v, h)
    det := E*G - F*F
    H := (e*G - 2*f*F + g*E) / (2 * det) // half the trace of M^{-1}B
    K := (e*g - f*f) / det               // the determinant of M^{-1}B
    r := math.Sqrt(math.Max(H*H-K, 0))
    k1, k2 = H+r, H-r
    xu, xv := Partials(x, u, v, h)
    n, _, _ := Normal(x, u, v, h, 0)
    // The two rows of B - k1 M. Each is orthogonal to the solution c, so c is the row turned by a right angle.
    a1, b1 := e-k1*E, f-k1*F
    a2, b2 := f-k1*F, g-k1*G
    if a2*a2+b2*b2 > a1*a1+b1*b1 {
        a1, b1 = a2, b2
    }
    if a1*a1+b1*b1 < 1e-18*(e*e+f*f+g*g+1) {
        d1 = xu.Scale(1 / xu.Norm())
    } else {
        w := xu.Scale(b1).Sub(xv.Scale(a1))
        d1 = w.Scale(1 / w.Norm())
    }
    return k1, k2, d1, n.Cross(d1)
}
```

Số hạng $\max(m^2 - d, 0)$ phòng trường hợp một số âm nhỏ sinh ra do làm tròn gần một điểm rốn, nơi $m^2 - d = ((k_1 - k_2)/2)^2$ gần $0$. Các sai phân cấp hai có sai số cỡ $h^2$ từ công thức và cỡ $10^{-16}/h^2$ từ làm tròn, nên $h = 10^{-4}$ cân bằng chúng ở khoảng $10^{-8}$. Các kiểm thử của gói kiểm tra mặt cầu đơn vị ($k_1 = k_2 = -1$) và mặt trụ bán kính $2$ ($0$ và $-1/2$, với đường sinh là phương thứ nhất). Chúng cũng kiểm tra mặt xuyến của @eq:gmap-torus tại năm giá trị của $v$, mặt yên ngựa $z = xy$ ($\pm 1$) và một điểm rốn của ellipsoid với các bán trục $3$, $2$, $1$. Tất cả đều khớp đến $10^{-5}$ hoặc tốt hơn.

::: check chk:gmap-coordinates
1. Dùng @eq:gmap-principal-equation để tìm các độ cong chính của mặt trụ $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ từ $E$, $F$, $G$ và $e$, $f$, $g$.
2. Trên mặt xuyến @eq:gmap-torus, tại những điểm nào độ cong pháp tuyến của vĩ tuyến bằng độ cong pháp tuyến của kinh tuyến?
:::
