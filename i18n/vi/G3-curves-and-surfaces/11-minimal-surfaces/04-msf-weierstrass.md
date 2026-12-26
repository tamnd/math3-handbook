---
title: "Các công thức Weierstrass-Enneper"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/04-msf-weierstrass.md
source_hash: "f9426500"
translator: agent
reviewed_by: ""
---

Các tọa độ của một mặt cực tiểu trong tọa độ đẳng nhiệt là điều hòa, và các hàm điều hòa trong mặt phẳng là phần thực của các hàm phức. Mục này biến điều đó thành một công thức: hai đa thức $f$ và $g$ với hệ số phức cho một mặt cực tiểu. Mọi thành viên của họ mặt dây xích và mặt đinh ốc đều đến từ một mặt bằng cách quay một pha phức.

## Ba đạo hàm phức

Ta đồng nhất điểm $(u, v)$ của mặt phẳng với $z = u + iv \in \mathbb{C}$. Với một bản đồ $\mathbf{x} = (x_1, x_2, x_3)$ đặt
$$ \phi_k = \frac{\partial x_k}{\partial u} - i\,\frac{\partial x_k}{\partial v} , \qquad k = 1, 2, 3 . $$ {#eq:msf-phi}
Khi đó $\sum_k \phi_k^2 = \lVert \mathbf{x}_u \rVert^2 - \lVert \mathbf{x}_v \rVert^2 - 2i\langle \mathbf{x}_u, \mathbf{x}_v \rangle = E - G - 2iF$ và $\sum_k \lvert \phi_k \rvert^2 = E + G$. Vậy
$$ \mathbf{x} \text{ đẳng nhiệt} \iff \phi_1^2 + \phi_2^2 + \phi_3^2 = 0 , \qquad \text{và khi đó } \lambda^2 = \tfrac12 \big( \lvert \phi_1 \rvert^2 + \lvert \phi_2 \rvert^2 + \lvert \phi_3 \rvert^2 \big) . $$ {#eq:msf-isotropic}

Các đa thức của $z$ là nguồn đơn giản nhất của các hàm điều hòa. Cho $P(z) = \sum_n c_n z^n$ với $c_n \in \mathbb{C}$, và gọi $P'$ là đạo hàm của nó, tính theo từng số hạng. Theo các biến $u$ và $v$, quy tắc dây chuyền cho $\partial_u z^n = n z^{n-1}$ và $\partial_v z^n = i n z^{n-1}$, nên
$$ \partial_u P = P' , \qquad \partial_v P = iP' , \qquad \Delta P = P'' + i^2 P'' = 0 . $$ {#eq:msf-polynomial}
Viết $P = A + iB$ với $A$ và $B$ thực. Khi đó $A$ và $B$ điều hòa, và hai phương trình đầu nói rằng $A_u + iB_u = P'$ và $A_v + iB_v = iP'$. Vậy $A_u = \operatorname{Re} P'$ và $A_v = -\operatorname{Im} P'$, tức là
$$ \frac{\partial A}{\partial u} - i \frac{\partial A}{\partial v} = P' . $$
Vậy với $\mathbf{x} = \operatorname{Re}(P_1, P_2, P_3)$ các số $\phi_k$ của @eq:msf-phi là $P_k'$.

## Các công thức

::: definition def:msf-weierstrass-data (Dữ liệu Weierstrass)
**Dữ liệu Weierstrass** là hai đa thức $f$ và $g$ với hệ số phức, với $f \ne 0$. Mặt của chúng là $\mathbf{x} = \operatorname{Re}(\Phi_1, \Phi_2, \Phi_3)$, trong đó $\Phi_k$ là đa thức với $\Phi_k(0) = 0$ và $\Phi_k' = \phi_k$ cho
$$ \phi_1 = \tfrac12 f \, (1 - g^2) , \qquad \phi_2 = \tfrac{i}{2} f \, (1 + g^2) , \qquad \phi_3 = f g . $$ {#eq:msf-weierstrass}
:::

::: lean def:msf-weierstrass-data
:::

::: theorem thm:msf-weierstrass (Các công thức Weierstrass-Enneper) {lean="none: thư viện này chỉ có dạng cơ bản thứ nhất tại một điểm, chưa có việc mặt là cực tiểu và chưa có pháp tuyến"}
Cho $(f, g)$ là dữ liệu Weierstrass với mặt $\mathbf{x}$. Khi đó
$$ E = G = \lambda^2 = \tfrac14 \lvert f \rvert^2 \big( 1 + \lvert g \rvert^2 \big)^2 , \qquad F = 0 . $$
Vậy $\mathbf{x}$ chính quy đúng tại các điểm có $f(z) \ne 0$. Ở đó nó là cực tiểu, và pháp tuyến đơn vị của nó là
$$ N = \frac{1}{1 + \lvert g \rvert^2} \big( 2\operatorname{Re} g, \ 2\operatorname{Im} g, \ \lvert g \rvert^2 - 1 \big) . $$ {#eq:msf-normal}
:::

::: proof
Theo @eq:msf-polynomial các $\phi_k$ của @eq:msf-phi cho $\mathbf{x}$ chính là các số của @eq:msf-weierstrass. Tổng các bình phương của chúng là
$$ \tfrac14 f^2 \big( (1 - g^2)^2 - (1 + g^2)^2 \big) + f^2 g^2 = \tfrac14 f^2 \cdot (-4g^2) + f^2 g^2 = 0 . $$
Vậy $\mathbf{x}$ đẳng nhiệt theo @eq:msf-isotropic, với
$$ 2\lambda^2 = \tfrac14 \lvert f \rvert^2 \big( \lvert 1 - g^2 \rvert^2 + \lvert 1 + g^2 \rvert^2 \big) + \lvert f \rvert^2 \lvert g \rvert^2 = \tfrac12 \lvert f \rvert^2 \big( 1 + \lvert g \rvert^4 \big) + \lvert f \rvert^2 \lvert g \rvert^2 , $$
vì $\lvert 1 - w \rvert^2 + \lvert 1 + w \rvert^2 = 2 + 2\lvert w \rvert^2$. Đây là công thức cho $\lambda^2$, bằng $0$ đúng tại nơi $f = 0$. Các tọa độ của $\mathbf{x}$ là phần thực của các đa thức, nên chúng điều hòa, và $\mathbf{x}$ là cực tiểu theo @thm:msf-harmonic.

Với pháp tuyến, đặt $\mathbf{n} = (2\operatorname{Re} g, 2\operatorname{Im} g, \lvert g \rvert^2 - 1)$ và $\phi = (\phi_1, \phi_2, \phi_3)$. Với $\operatorname{Re} g + i\operatorname{Im} g = g$ và $\operatorname{Re} g - i\operatorname{Im} g = \bar g$,
$$ \sum_k n_k \phi_k = f \big( (1 - g^2)\operatorname{Re} g + i(1 + g^2)\operatorname{Im} g + (\lvert g \rvert^2 - 1) g \big) = f \big( g - g^2 \bar g + \lvert g \rvert^2 g - g \big) = 0 . $$
Phần thực và phần ảo của tổng này là $\langle \mathbf{n}, \mathbf{x}_u \rangle$ và $-\langle \mathbf{n}, \mathbf{x}_v \rangle$. Vậy $\mathbf{n}$ pháp tuyến với mặt, và $\lVert \mathbf{n} \rVert = 1 + \lvert g \rvert^2$. Về dấu, tọa độ thứ ba của $\mathbf{x}_u \times \mathbf{x}_v$ là
$$ \operatorname{Re}\phi_2 \operatorname{Im}\phi_1 - \operatorname{Re}\phi_1 \operatorname{Im}\phi_2 = \operatorname{Im}\big( \phi_1 \bar\phi_2 \big) = \tfrac14 \lvert f \rvert^2 \big( \lvert g \rvert^4 - 1 \big) = \lambda^2 \, \frac{\lvert g \rvert^2 - 1}{1 + \lvert g \rvert^2} , $$
chính là tọa độ thứ ba của $\lambda^2 \mathbf{n}/\lVert \mathbf{n} \rVert$. Điều này xác định dấu tại nơi $\lvert g \rvert \ne 1$. Nếu $g$ không là hằng số, các điểm này trù mật, và dấu đúng ở khắp nơi theo tính liên tục. Nếu $g$ là hằng số, mặt nằm trong một mặt phẳng, và một phép tính trực tiếp $\mathbf{x}_u \times \mathbf{x}_v$ cho dấu.
:::

Pháp tuyến @eq:msf-normal là điểm của mặt cầu đơn vị có phép chiếu nổi @eq:rsf-stereo là $g(z)$, theo @eq:rsf-stereo-inverse. Vậy $g$ là ánh xạ Gauss, đọc trong bản đồ chiếu nổi, và $f$ xác định kích thước của mặt.

::: example ex:msf-enneper-data (Mặt Enneper từ $f = 1$, $g = z$)
Với $f = 1$ và $g = z$ các đạo hàm là $\phi = \big( \frac12(1 - z^2), \frac{i}{2}(1 + z^2), z \big)$, nên
$$ \Phi_1 = \tfrac12 \Big( z - \frac{z^3}{3} \Big) , \qquad \Phi_2 = \tfrac{i}{2} \Big( z + \frac{z^3}{3} \Big) , \qquad \Phi_3 = \tfrac12 z^2 . $$
Với $z^3 = u^3 - 3uv^2 + i(3u^2 v - v^3)$ các phần thực là
$$ \mathbf{x}(u, v) = \tfrac12 \Big( u - \frac{u^3}{3} + uv^2, \ -v + \frac{v^3}{3} - u^2 v, \ u^2 - v^2 \Big) . $$
Đây là một nửa ánh xạ của @def:msf-enneper tại điểm $(u, -v)$. Vậy dữ liệu $(1, z)$ cho mặt Enneper với một nửa kích thước, và $\lambda = \frac12(1 + u^2 + v^2)$. Chúng tôi vẽ @fig:msf-enneper từ các công thức này.
:::

## Thuật toán

Gói `minimal` tính mặt của dữ liệu đa thức. Nó lưu một đa thức dưới dạng danh sách các hệ số phức của nó, lập các tích của @eq:msf-weierstrass, và tích phân theo từng số hạng.

::: algorithm alg:msf-weierstrass (Mặt cực tiểu từ dữ liệu đa thức)
Đầu vào: các hệ số của các đa thức $f$ và $g$, một điểm $(u, v)$ và một góc $t$.

1. Lập các đa thức $\phi_1$, $\phi_2$, $\phi_3$ của @eq:msf-weierstrass.
2. Thay $c_n z^n$ bằng $c_n z^{n+1}/(n + 1)$ trong mỗi đa thức, để được $\Phi_1$, $\Phi_2$, $\Phi_3$.
3. Trả về $\operatorname{Re}\big( e^{it} \Phi_k(u + iv) \big)$ với $k = 1, 2, 3$, mỗi đa thức được tính giá trị bằng quy tắc Horner.
:::

::: lean alg:msf-weierstrass
:::

```go file=examples/G3/minimal/minimal.go region=weierstrass
// Weierstrass returns the antiderivatives Phi_1, Phi_2, Phi_3 with Phi_k(0) = 0 of
// phi_1 = f(1 - g^2)/2, phi_2 = i f(1 + g^2)/2 and phi_3 = f g, for polynomial data f and g.
func Weierstrass(f, g Poly) [3]Poly {
    one := Poly{1}
    g2 := g.Mul(g)
    phi := [3]Poly{
        f.Mul(Add(0.5, one, -0.5, g2)),
        f.Mul(Add(0.5i, one, 0.5i, g2)),
        f.Mul(g),
    }
    var out [3]Poly
    for k, p := range phi {
        q := make(Poly, len(p)+1)
        for j, c := range p {
            q[j+1] = c / complex(float64(j+1), 0)
        }
        out[k] = q
    }
    return out
}

// Patch returns the surface x(u, v) = Re(e^{it} Phi(u + iv)) of the associate family of the data with the
// antiderivatives Phi. The value t = 0 gives the surface of the data.
func Patch(phi [3]Poly, t float64) surface.Patch {
    rot := cmplx.Exp(complex(0, t))
    return func(u, v float64) Vec {
        z := complex(u, v)
        var x Vec
        for k := range phi {
            x[k] = real(rot * phi[k].Eval(z))
        }
        return x
    }
}
```

Các phép thử so sánh kết quả với @def:msf-enneper cho dữ liệu $(1, z)$. Với dữ liệu $f = 1 + z^2$ và $g = z^2$ chúng tính $H$ bằng sai phân trung tâm với bước $10^{-4}$ trên hình vuông $[-0.8, 0.8]^2$, với $t = 0$, $0.4$, $\pi/2$ và $2$. Giá trị lớn nhất của $\lvert H \rvert$ là $1.6 \cdot 10^{-7}$, cỡ sai số của các sai phân, và $E$, $F$, $G$ khớp với @thm:msf-weierstrass tới $10^{-7}$.

## Họ liên kết

Góc $t$ của @alg:msf-weierstrass nhân mỗi $\phi_k$ với $e^{it}$. Điều này giữ nguyên cả hai tổng của @eq:msf-isotropic, nên nó cho một mặt cực tiểu mới với cùng $\lambda$. Mặt với $t = \pi/2$ là [mặt liên hợp]{.idx}, và cả họ là **họ liên kết**. Họ này tồn tại cho mọi mặt cực tiểu, không chỉ cho dữ liệu đa thức.

::: proposition prop:msf-associate-family (Họ liên kết) {lean="none: thư viện này chỉ có việc dạng cơ bản thứ nhất không đổi tại một điểm, chưa có sự tồn tại của bản đồ liên hợp"}
Cho $\mathbf{x} \colon B \to \mathbb{R}^3$ là một bản đồ cực tiểu với tọa độ đẳng nhiệt trên một đĩa mở $B$. Khi đó có một bản đồ cực tiểu $\mathbf{x}^*$ trên $B$ với $\phi^* = i\phi$ theo ký hiệu của @eq:msf-phi, duy nhất sai khác một phép tịnh tiến. Với mỗi $t$ ánh xạ
$$ \mathbf{x}_t = \cos t \, \mathbf{x} + \sin t \, \mathbf{x}^* $$
là cực tiểu và đẳng nhiệt với cùng $\lambda$ như $\mathbf{x}$, và nó có cùng pháp tuyến đơn vị $N(u, v)$. Vậy các ánh xạ $\mathbf{x}(u, v) \mapsto \mathbf{x}_t(u, v)$ là các phép đẳng cự địa phương.
:::

::: proof
Mỗi tọa độ $x_k$ điều hòa theo @thm:msf-harmonic, nên trường $(\partial_v x_k, -\partial_u x_k)$ trên $B$ là đóng: $\partial_v \partial_v x_k = \partial_u(-\partial_u x_k)$. Theo @thm:poincare-lemma nó có một hàm thế $x^*_k$, duy nhất sai khác một hằng số, với $\partial_u x^*_k = \partial_v x_k$ và $\partial_v x^*_k = -\partial_u x_k$. Khi đó
$$ \phi^*_k = \partial_v x_k + i\,\partial_u x_k = i\big( \partial_u x_k - i\,\partial_v x_k \big) = i\phi_k , $$
và $\Delta x^*_k = \partial_u\partial_v x_k - \partial_v\partial_u x_k = 0$. Ánh xạ $\mathbf{x}_t$ có $\phi_t = (\cos t + i\sin t)\phi = e^{it}\phi$ và các tọa độ điều hòa. Cả hai tổng của @eq:msf-isotropic là như nhau cho $\phi_t$ và $\phi$, nên $\mathbf{x}_t$ đẳng nhiệt với cùng $\lambda$, và nó là cực tiểu theo @thm:msf-harmonic.

Với pháp tuyến, viết $\phi = \mathbf{a} + i\mathbf{b}$ với các vectơ thực $\mathbf{a} = \mathbf{x}_u$ và $\mathbf{b} = -\mathbf{x}_v$. Tích có hướng, mở rộng cho các vectơ phức bằng cùng công thức, cho $\phi \times \bar\phi = -2i \, \mathbf{a} \times \mathbf{b}$, nên
$$ \mathbf{x}_u \times \mathbf{x}_v = -\mathbf{a} \times \mathbf{b} = -\tfrac{i}{2} \, \phi \times \bar\phi . $$
Với $\phi_t = e^{it}\phi$ thừa số $e^{it} e^{-it} = 1$ biến mất, nên $\mathbf{x}_{t,u} \times \mathbf{x}_{t,v} = \mathbf{x}_u \times \mathbf{x}_v$. Khẳng định cuối suy ra từ @thm:ffm-isometry-criterion.
:::

Với dữ liệu đa thức, mặt liên hợp là mặt của dữ liệu $(if, g)$, và $\mathbf{x}_t$ là mặt của $(e^{it} f, g)$. Với mặt dây xích $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ các số @eq:msf-phi là
$$ \phi^{\mathbf c} = \big( -\cosh v\sin u - i\sinh v\cos u , \ \cosh v\cos u - i\sinh v\sin u , \ -i \big) . $$
Mặt đinh ốc $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$ có $\phi^{\mathbf h} = (\sinh v\cos u - i\cosh v\sin u, \ \sinh v\sin u + i\cosh v\cos u, \ 1)$, và so sánh từng số hạng cho thấy $\phi^{\mathbf h} = i\phi^{\mathbf c}$. Vậy mặt đinh ốc là mặt liên hợp của mặt dây xích, và @eq:ffm-family là họ liên kết của nó. Họ này được vẽ trong @fig:msf-associate.

::: figure fig:msf-associate {fig=g3-msf-associate width=1.0}
Họ liên kết $\mathbf{x}_t = \cos t\,\mathbf{c} + \sin t\,\mathbf{h}$ từ mặt dây xích ($t = 0$) tới mặt đinh ốc ($t = \pi/2$), trên $0 \le u \le 2\pi$ và $\lvert v \rvert \le 1$. Cùng một đường cong $v = 0.6$ được vẽ trên mỗi mặt. Nó có cùng độ dài trên tất cả các mặt, và pháp tuyến dọc theo nó là như nhau.
:::

::: check chk:msf-weierstrass
1. Tìm mặt của dữ liệu $f = 2$, $g = 0$.
2. Tìm mặt liên hợp của mặt trong câu 1.
3. Chứng minh rằng $\phi = (1, i, 0)$ thỏa mãn @eq:msf-isotropic, và tìm một bản đồ với các $\phi_k$ này.
:::
