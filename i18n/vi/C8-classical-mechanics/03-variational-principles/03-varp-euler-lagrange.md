---
title: "Phương trình Euler-Lagrange"
source: content/C8-classical-mechanics/03-variational-principles/03-varp-euler-lagrange.md
source_hash: "6dbeb77a"
translator: agent
reviewed_by: ""
---

Công thức biến phân thứ nhất và bổ đề cơ bản biến một câu hỏi về mọi đường cong thành một phương trình vi phân cho một đường cong [@arnold1989, §12].

## Phương trình

::: theorem thm:varp-euler-lagrange (Phương trình Euler-Lagrange)
Cho $q \colon [a, b] \to \mathbb{R}^n$ là một đường cong chấp nhận được mà $t \mapsto L_v(q(t), q'(t), t)$ là $C^1$. Điều này đúng khi $L$ và $q$ là $C^2$. Khi đó $q$ là một đường cong dừng của $S$ khi và chỉ khi
$$ \frac{d}{dt} \frac{\partial L}{\partial v^i}(q, q', t) = \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n , \quad a \le t \le b . $$ {#eq:varp-euler-lagrange}
Đây là **phương trình Euler-Lagrange** của $L$.
:::

::: proof
Cho $f = L_q - \frac{d}{dt}L_v$ dọc theo $q$, một hàm liên tục. Với $h$ có $h(a) = h(b) = 0$, @eq:varp-first-variation-parts cho $\delta S(q)[h] = \int_a^b f \cdot h \, dt$. Nếu $f = 0$, thì $q$ là dừng. Nếu $q$ là dừng, thì tích phân triệt tiêu với mọi $h$ trơn triệt tiêu gần $a$ và $b$, và $f = 0$ theo @lem:varp-fundamental.
:::

::: lean thm:varp-euler-lagrange
:::

Phương trình này có tính địa phương: một mẩu của một đường cong dừng là dừng. Nó là phương trình Lagrange của Chương 2, giờ đây cho một hàm dưới dấu tích phân bất kỳ. Với $L = \frac12 v^2 - \frac12 q^2$ nó là $q'' = -q$, phương trình của dao động tử.

::: example ex:varp-lines (Đường thẳng)
Độ dài trong $\mathbb{R}^n$ có $L = \lvert v \rvert$ trên tập $v \ne 0$. Khi đó $L_q = 0$ và $L_v = v/\lvert v \rvert$. Một đường cong $C^2$ chính quy $\sigma$ là dừng khi và chỉ khi $\sigma'/\lvert\sigma'\rvert$ không đổi, tức là khi $\sigma$ là một đoạn thẳng, chạy theo một chiều với tốc độ bất kỳ. Với các đồ thị $y(x)$ trong mặt phẳng, @exr:varp-lines cho cùng kết quả.
:::

## Một tích phân đầu

::: proposition prop:varp-beltrami (Đồng nhất thức Beltrami)
Cho $L(q, v)$ là $C^2$ và không phụ thuộc vào $t$, và cho $q$ là một đường cong $C^2$ chấp nhận được. Nếu $q$ là nghiệm của @eq:varp-euler-lagrange, thì
$$ q' \cdot L_v(q, q') - L(q, q') = \text{const} . $$ {#eq:varp-beltrami}
Ngược lại, cho $n = 1$, giả sử @eq:varp-beltrami đúng, và mỗi khoảng con của $[a, b]$ chứa một điểm có $q' \ne 0$. Khi đó $q$ là nghiệm của @eq:varp-euler-lagrange.
:::

::: lean prop:varp-beltrami
:::

Chứng minh là @exr:varp-beltrami. Nó dựa trên đồng nhất thức
$$ \frac{d}{dt}\big( q' \cdot L_v - L \big) = q' \cdot \Big( \frac{d}{dt} L_v - L_q \Big) . $$ {#eq:varp-beltrami-identity}
Trong cơ học, vế trái của @eq:varp-beltrami là hàm năng lượng (@def:lagm-energy-function). Với $n = 1$ nó đưa phương trình Euler-Lagrange về một phương trình cấp một.

::: pitfall pit:varp-constants (Nghiệm hằng của tích phân đầu)
Một đường cong hằng có $q' = 0$, nên nó thỏa mãn @eq:varp-beltrami với mọi $L$. Nó chỉ là nghiệm của phương trình Euler-Lagrange nếu $L_q = 0$ ở đó. Sau mỗi lần dùng @eq:varp-beltrami, hãy kiểm tra những chỗ có $q' = 0$.
:::

## Đường đoản thời

Với một sợi dây là một đồ thị $y(x)$ trên $0 \le x \le a$, @eq:varp-descent-time là tích phân của
$$ L(y, y') = \sqrt{\frac{1 + y'^2}{2gy}} , \qquad y > 0 . $$ {#eq:varp-brachistochrone-l}
Tại $x = 0$ sợi dây có $y = 0$, và ở đó $L$ không xác định.

::: proposition prop:varp-brachistochrone (Đường đoản thời) {lean="none: chứng minh cần một phép đổi biến cho các đường cong không trơn tại điểm đầu, điều chưa được làm trong Lean"}
Cho $a > 0$, $b > 0$ và $r > 0$.

1. Đồ thị của đường xicloit $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$, $0 < \theta < 2\pi$, là nghiệm của phương trình Euler-Lagrange của @eq:varp-brachistochrone-l trên $0 < x < 2\pi r$.
2. Đúng một $r > 0$ và một $\theta_1 \in (0, 2\pi)$ cho một đường xicloit có $(x(\theta_1), y(\theta_1)) = (a, b)$. Thời gian đi xuống của nó là $\theta_1\sqrt{r/g}$.
3. Xét mọi hàm liên tục $y \colon [0, a] \to \mathbb{R}$ có $y(0) = 0$ và $y(a) = b$, dương và $C^1$ trên $(0, a]$. Trong chúng, đường xicloit của phần 2 có thời gian đi xuống nhỏ nhất, và nó là đường duy nhất có thời gian này.
:::

Ba trong số các đường cong này nằm trong @fig:varp-cycloid.

::: figure fig:varp-cycloid {fig=c8-varp-cycloid width=0.8}
Một đường tròn bán kính $r = 1$ lăn bên dưới đường thẳng $y = 0$, và một điểm trên vành của nó vẽ ra đường xicloit. Các đường xicloit được co giãn là các đường đoản thời đến các điểm được đánh dấu. Đường đến $(5, 1)$ đi xuống đến độ sâu $1.789660$ rồi đi lên trở lại.
:::

::: proof
*Phần 1.* Trên $0 < \theta < 2\pi$ ta có $dx/d\theta = r(1 - \cos\theta) > 0$. Vậy $y$ là một hàm trơn dương của $x$, với $y' = \sin\theta/(1 - \cos\theta) = \cot(\theta/2)$. Theo @eq:varp-brachistochrone-l,
$$ y' L_v - L = \frac{1}{\sqrt{2gy}} \Big( \frac{y'^2}{\sqrt{1 + y'^2}} - \sqrt{1 + y'^2} \Big) = \frac{-1}{\sqrt{2g\,y(1 + y'^2)}} . $$ {#eq:varp-brachistochrone-integral}
Trên đường xicloit $y(1 + y'^2) = 2r\sin^2(\theta/2)/\sin^2(\theta/2) = 2r$, nên biểu thức này không đổi. Vì $y' = 0$ chỉ tại $\theta = \pi$, phần đảo trong @prop:varp-beltrami áp dụng được.

*Phần 2.* Thương $x/y = (\theta - \sin\theta)/(1 - \cos\theta)$ không phụ thuộc vào $r$. Đạo hàm của nó có dấu của
$$ (1 - \cos\theta)^2 - (\theta - \sin\theta)\sin\theta = 4\sin\tfrac\theta2 \, \Big( \sin\tfrac\theta2 - \tfrac\theta2\cos\tfrac\theta2 \Big) . $$
Với $\varphi = \theta/2 \in (0, \pi)$, hàm $\sin\varphi - \varphi\cos\varphi$ bằng $0$ tại $0$ và có đạo hàm $\varphi\sin\varphi > 0$. Vậy $x/y$ tăng nghiêm ngặt. Nó tiến đến $0$ khi $\theta \to 0$ và đến $\infty$ khi $\theta \to 2\pi$. Nó nhận giá trị $a/b$ tại đúng một $\theta_1$, và khi đó $r = b/(1 - \cos\theta_1)$. Thời gian là @eq:varp-cycloid-time.

*Phần 3.* Đặt $z = \sqrt y$. Khi đó $y' = 2zz'$, và $\sqrt{2g} \, T = \int_0^a F(z, z') \, dx$ với
$$ F(z, w) = \sqrt{z^{-2} + 4w^2} , \qquad z > 0 . $$ {#eq:varp-convex-integrand}
Hàm $F$ này là độ dài của vectơ $(1/z, 2w)$. Vì $1/z$ lồi ngặt, độ dài tăng theo thành phần thứ nhất $1/z > 0$, và độ dài là một hàm lồi, nên $F$ lồi. Nó lồi ngặt trên các đoạn thẳng mà dọc theo đó $z$ không phải là hằng số. Cho $z$ thuộc về đường xicloit của phần 2, và cho $u \ne z$ thuộc về một đường cong khác có thời gian hữu hạn. Theo @prop:ext-convex-tangent, tại mỗi $x \in (0, a]$,
$$ F(u, u') - F(z, z') \ge F_z \cdot (u - z) + F_w \cdot (u' - z') , $$ {#eq:varp-tangent-inequality}
với các đạo hàm lấy tại $(z, z')$, và với bất đẳng thức nghiêm ngặt ở những chỗ $u(x) \ne z(x)$, do tính lồi ngặt và cùng bất đẳng thức ấy tại trung điểm.

Cho $0 < \delta < a$. Một biến phân $z_s$ của $z$ trên $[\delta, a]$ cho biến phân $z_s^2$ của $y$. Vậy $z$ là dừng đối với $F$ trên $[\delta, a]$, vì $y$ là dừng theo phần 1. Do đó $F_z = \frac{d}{dx} F_w$, và vế phải của @eq:varp-tangent-inequality là đạo hàm của $F_w \cdot (u - z)$. Vì $u(a) = z(a)$, tích phân của vế trái trên $[\delta, a]$ ít nhất là $-F_w(\delta)\,(u(\delta) - z(\delta))$. Mà $\lvert F_w \rvert = 4\lvert w \rvert/F \le 2$, và $u(\delta) - z(\delta) \to 0$ khi $\delta \to 0$. Vậy tích phân trên $[0, a]$ ít nhất là $0$. Nó dương, vì @eq:varp-tangent-inequality là nghiêm ngặt trên một khoảng nào đó.
:::

Vậy ta không chỉ biết rằng đường xicloit là dừng trên mỗi khoảng cách xa điểm xuất phát. Ta biết rằng nó là đồ thị nhanh nhất. Chứng minh này không bao gồm các đường cong không phải là đồ thị trên trục $x$. Với điểm $(\pi, 2)$ của @fig:varp-cycloid, phần 2 cho $\theta_1 = \pi$ và $r = 1$. Với $(1, 1)$ nó cho $\theta_1 = 2.412011$ và $r = 0.572917$, với thời gian $0.582895$ s so với $0.638551$ s trên đường thẳng. Với $(5, 1)$ nó cho $\theta_1 = 4.594586 > \pi$, $r = 0.894830$ và $1.387657$ s so với $2.302328$ s.

## Đường dây xích

::: example ex:varp-catenary (Một màng xà phòng giữa hai vòng)
Một màng xà phòng giữa hai vòng bán kính $1$ có tâm $(\pm\ell, 0)$ trên trục $x$ là một mặt có diện tích nhỏ nhất. Một mặt tròn xoay có đường sinh $y(x) > 0$ có diện tích $2\pi\int_{-\ell}^{\ell} y\sqrt{1 + y'^2} \, dx$. Phương trình Euler-Lagrange của $L = y\sqrt{1 + y'^2}$ là
$$ y\,y'' = 1 + y'^2 , $$ {#eq:varp-catenary}
theo @exr:varp-catenary. Các nghiệm của nó là các đường dây xích $y = c\cosh((x - x_0)/c)$ với $c > 0$. Hai đầu bằng nhau cho $x_0 = 0$ và $c\cosh(\ell/c) = 1$. Với $u = \ell/c$ điều này là
$$ \ell = \frac{u}{\cosh u} , \qquad c = \frac{1}{\cosh u} . $$ {#eq:varp-catenary-ends}
Đạo hàm của $u/\cosh u$ có dấu của $1 - u\tanh u$, và $u\tanh u$ tăng từ $0$ đến $\infty$. Vậy $\ell$ tăng cho đến $u^* = 1.199679$ rồi giảm về $0$. Giá trị lớn nhất của nó là $\ell^* = 0.662743$. Có hai đường dây xích với $\ell < \ell^*$, một với $\ell = \ell^*$ và không có đường nào với $\ell > \ell^*$ (@fig:varp-catenary).

Với $\ell = 0.5$ bán kính của các cổ là $c = 0.848338$ và $0.235095$, với các diện tích $5.991797$ và $6.845655$. Hai đĩa lấp kín hai vòng có diện tích $2\pi = 6.283185$. Cả hai đường dây xích đều dừng, nhưng đường thứ hai thậm chí không tốt hơn hai đĩa.
:::

::: figure fig:varp-catenary {fig=c8-varp-catenary width=0.8}
Trái: hai đường dây xích qua $(\pm 0.5, 1)$. Phải: nửa khoảng cách $\ell = u/\cosh u$ giữa hai vòng theo $u = \ell/c$. Một đường nằm ngang cắt đồ thị hai lần ở dưới $\ell^* = 0.662743$ và không cắt lần nào ở trên nó.
:::

::: check chk:varp-euler-lagrange
1. Viết phương trình Euler-Lagrange của $L = \frac12 t\,v^2$ với $t > 0$ và giải nó. Vì sao @prop:varp-beltrami không áp dụng được?
2. Đường cong $y = c$ thỏa mãn @eq:varp-beltrami với đường đoản thời. Nó có dừng không?
3. Tìm đường đoản thời từ $(0, 0)$ đến $(\pi/2 - 1, 1)$ và thời gian của nó.
:::
