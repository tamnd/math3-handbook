---
title: "Lời giải"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/solutions.md
source_hash: "2cc412f1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdf-examples
1. Ta có $z \, dz = -dw/w^3$, với một không điểm đơn tại $0$ và một cực điểm bội ba tại $\infty$. Ta có $dz/z = -dw/w$, với các cực điểm đơn tại $0$ và $\infty$ và không có không điểm.
2. Theo @eq:sdf-genus-two-infinity, $x^2 \, dx/y = -du/(u v) = -2 \, dv/(u (1 - 6u^5))$. Vì $u$ có một không điểm kép tại $\infty$, đây là một cực điểm kép. Các không điểm là $(0, i)$ và $(0, -i)$, cả hai đều kép, vì ở đó $x$ là một bản đồ.
3. Ta có $dz' = 2 \, dz$, một bội hằng của $dz$, đúng như @prop:sdf-torus-dz khẳng định.
:::

::: answer chk:sdf-forms
1. Ta có $dx = \frac{1}{2} \, dz + \frac{1}{2} \, d\bar{z}$. Theo @eq:sdf-type-split với $P = x$ và $Q = y$, $x \, dx + y \, dy = \frac{1}{2} \bar{z} \, dz + \frac{1}{2} z \, d\bar{z}$.
2. Ta có $f = z \bar{z}$, nên $\bar{\partial} f = z \, d\bar{z}$ và $\partial \bar{\partial} f = dz \wedge d\bar{z} = -2i \, dx \wedge dy$. Điều này khớp với @eq:sdf-laplace, vì $\Delta f = 4$.
3. Ta có $d\bar{f} = \overline{df}$, và phép liên hợp đổi chỗ hai kiểu, nên $\bar{\partial} \bar{f} = \overline{\partial f} = 0$. Khi đó theo @prop:sdf-holomorphic-dbar, $\bar{f}$ chỉnh hình.
:::

::: answer chk:sdf-holomorphic
1. Cấp bằng $2$ tại $0$ và bằng $-1$ tại $1$. Tại $\infty$, dạng này là $-dw/(w^3 (1 - w))$, có cấp $-3$. Mọi cấp khác đều bằng $0$, và tổng bằng $-2$.
2. Ở đây $g = 3$, và cơ sở là $dx/y$, $x \, dx/y$, $x^2 \, dx/y$. Theo @eq:sdf-hyperelliptic-infinity, $dx/y = -u^2 \, du/v$, nên nó có một không điểm kép tại mỗi điểm trong hai điểm nằm trên $\infty$ và không có không điểm nào khác.
3. Sai khác thừa số $1/4$ đến từ $f_y = 4y^3$, chúng là $dx/y^3$, $x \, dx/y^3$ và $y \, dx/y^3 = dx/y^2$.
:::

::: answer chk:sdf-degree
1. Ta có $d\wp = \wp' \, dz$. Nó có một cực điểm bội ba tại $[0]$ và các không điểm đơn tại ba nửa chu kỳ (@exr:rsurf-torus-orders). Bậc bằng $3 - 3 = 0 = 2 \cdot 1 - 2$.
2. Ta có $2g - 2 = 1 + 5 = 6$, nên $g = 4$.
3. Các không điểm là các điểm của đường cong nằm trên đường thẳng $X = 0$, nơi $Y^3 Z = 0$. Tại $(0 : 0 : 1)$, hàm $y$ là một bản đồ và $x = -y^3 + \cdots$, nên cấp bằng $3$. Tại $(0 : 1 : 0)$, dùng bản đồ $r = X/Y$ của @ex:sdf-klein-zeros. Ở đó $t = Z/Y$ có cấp $3$, nên $x = r/t$ có cấp $-2$, và $\omega_1$ có cấp $3$. Vậy cấp bằng $1$, và tổng bằng $4$.
:::

::: answer chk:sdf-integration
1. Ta có $d(d\bar{z}) = 0$. Tích phân dọc một đường đi có vòng nâng từ $0$ đến $\lambda$ bằng $\bar{\lambda}$. Vậy các chu kỳ là các số $\bar{\lambda}$ với $\lambda \in \Lambda$.
2. Gần mỗi điểm, $df/f = d \log f$ với một nhánh chỉnh hình của $\log f$. Thác triển nhánh này dọc một đường đi kín. Ở cuối đường, $e^{\log f}$ vẫn là $f$, nên $\log f$ đã thay đổi một lượng $2 \pi i n$ với $n \in \mathbb{Z}$, và đó chính là tích phân.
3. Các nghiệm là $2, 1, -2$, và tích phân bằng $\pi/M(\sqrt{4}, \sqrt{1}) = \pi/M(2, 1)$. Các trung bình là $(1.5, \; 1.414214)$ và $(1.457107, \; 1.456475)$, nên $M(2, 1) \approx 1.45679$ và tích phân xấp xỉ $2.15652$.
:::

::: answer chk:sdf-residues
1. Ta có $z^3/(z^2 - 1) = z + \frac{1}{2} \big( \frac{1}{z - 1} + \frac{1}{z + 1} \big)$, nên thặng dư tại $1$ và $-1$ đều bằng $\frac{1}{2}$. Với $|z|$ lớn, hệ số của $1/z$ bằng $1$, nên thặng dư tại $\infty$ bằng $-1$. Tổng bằng $0$.
2. Trường hợp thứ nhất không thể xảy ra, vì thặng dư tại một cực điểm đơn khác $0$ và sẽ là toàn bộ tổng. Trường hợp thứ hai có thể xảy ra: $dz$ trên $\mathbb{P}^1$ có một cực điểm, là cực điểm kép tại $\infty$.
3. Cực điểm duy nhất là $\infty$, nên theo @thm:sdf-residue-theorem thặng dư ở đó bằng $0$. Tại mọi điểm khác, vi phân chỉnh hình, với thặng dư $0$.
:::

::: answer chk:sdf-star
1. Ta có $\star (dz/z) = -i \, dz/z = -i \, dr/r + d\theta$. Vì $dz/z = dr/r + i \, d\theta$ và $\star$ biến dạng thực thành dạng thực, nên $\star (dr/r) = d\theta$ và $\star d\theta = -dr/r$.
2. Theo @prop:sdf-star-conformal, $i \star \omega = \omega^{1,0} - \omega^{0,1}$. Vậy $\omega + i \star \omega = 2 \omega^{1,0} = (P - iQ) \, dz$.
3. Diện tích của xuyến bằng $1$. Theo @eq:sdf-pointwise, $\| dx \|^2 = 1$, và $\langle dx, dz \rangle = \langle dx, dx + i \, dy \rangle = 1$.
:::

## Bài tập

::: solution exr:sdf-dz-infinity
1. Dạng $dz = -dw/w^2$ có cấp $-2$ tại $\infty$. Dạng $z^n \, dz$ có cấp $n$ tại $0$, và nó bằng $-w^{-n - 2} \, dw$, nên cấp của nó tại $\infty$ là $-n - 2$.
2. Cho $a$ và $b$ là hệ số cao nhất của $p$ và $q$. Khi $w \to 0$, $R(1/w) = w^{\deg q - \deg p} (a/b + O(w))$. Nhân với $-dw/w^2$.
3. Các không điểm của $p$ và $q$ trong $\mathbb{C}$ cho các cấp tại các điểm hữu hạn, với tổng $\deg p - \deg q$. Cộng thêm $\operatorname{ord}_\infty (R \, dz) = \deg q - \deg p - 2$ ta được $-2$.
:::

::: solution exr:sdf-rational-residues
1. Ta có $\frac{1}{z^2 + 1} = \frac{1}{2i} \big( \frac{1}{z - i} - \frac{1}{z + i} \big)$, nên thặng dư bằng $\frac{1}{2i}$ tại $i$ và bằng $-\frac{1}{2i}$ tại $-i$. Trong bản đồ $w$, $\omega = -dw/(1 + w^2)$. Vậy tại $\infty$, cấp bằng $0$ và thặng dư bằng $0$.
2. Ta có $\frac{z}{z^2 + 1} = \frac{1}{2} \big( \frac{1}{z - i} + \frac{1}{z + i} \big)$, với thặng dư $\frac{1}{2}$ tại cả hai điểm. Tại $\infty$, $z \, \omega = -dw/(w (1 + w^2))$ có một cực điểm đơn với thặng dư $-1$. Các tổng là $\frac{1}{2i} - \frac{1}{2i} + 0 = 0$ và $\frac{1}{2} + \frac{1}{2} - 1 = 0$.
:::

::: solution exr:sdf-rotation-form
1. Ở đây $P = -y$ và $Q = x$, nên $\frac{1}{2} (P - iQ) = -\frac{i}{2} (x - iy) = -\frac{i}{2} \bar{z}$. Theo @eq:sdf-type-split, $\omega^{1,0} = -\frac{i}{2} \bar{z} \, dz$ và $\omega^{0,1} = \frac{i}{2} z \, d\bar{z}$. Cả hai đều khác $0$, nên $\omega$ không có kiểu nào.
2. Theo @eq:sdf-area, $\partial \omega = d(\omega^{0,1}) = \frac{i}{2} \, dz \wedge d\bar{z} = dx \wedge dy$. Tương tự, $\bar{\partial} \omega = d(\omega^{1,0}) = -\frac{i}{2} \, d\bar{z} \wedge dz = dx \wedge dy$. Tổng bằng $2 \, dx \wedge dy = d\omega$.
3. Ta có $\star \omega = -Q \, dx + P \, dy = -x \, dx - y \, dy$.
:::

::: solution exr:sdf-cubic
1. Tại ba điểm có $y = 0$, $y$ là một bản đồ, vì ở đó $h'(x) = 3x^2 - 1$ nhận các giá trị $-1$, $2$ và $2$. Từ $2y \, dy = (3x^2 - 1) \, dx$ ta được $dx/y = 2 \, dy/(3x^2 - 1)$, không có không điểm và không có cực điểm. Tại các điểm afin khác, $x$ là một bản đồ và $y \neq 0$. Với $\infty$, dùng @eq:sdf-hyperelliptic-infinity. Với $g = 1$ và $j = 0$, $dx/y = -du/v$ trên $v^2 = u^4 h(1/u) = u - u^3$. Tại $\infty$ ta có $u = v = 0$, $v$ là một bản đồ, và $du/v = 2 \, dv/(1 - 3u^2)$ không có không điểm cũng không có cực điểm.
2. Theo phần 1, $dx = y \cdot dx/y$ có các cấp của hàm $y$. Vậy nó có các không điểm đơn tại ba điểm có $y = 0$. Tại $\infty$, $y = v/u^2$ có cấp $1 - 4 = -3$, nên $dx$ có một cực điểm cấp $3$, và bậc bằng $0$. Với $dy = \frac{1}{2} (3x^2 - 1) \, dx/y$, các không điểm là các điểm có $x = \pm 1/\sqrt{3}$. Ở đó $y^2 = x(x^2 - 1) \neq 0$, nên đó là bốn không điểm đơn. Tại $\infty$, $x = 1/u$ có cấp $-2$, nên $dy$ có một cực điểm cấp $4$. Bậc bằng $4 - 4 = 0$.
:::

::: solution exr:sdf-dbar-rules
1. Ánh xạ $df_p = (\partial f)_p + (\bar{\partial} f)_p$ là tổng của một ánh xạ $\mathbb{C}$-tuyến tính và một ánh xạ phản tuyến tính $T_p X \to \mathbb{C}$. Nếu $\bar{\partial} f = 0$ thì $df_p$ là $\mathbb{C}$-tuyến tính. Nếu $df_p$ là $\mathbb{C}$-tuyến tính thì $(\bar{\partial} f)_p = df_p - (\partial f)_p$ vừa phản tuyến tính vừa $\mathbb{C}$-tuyến tính. Một ánh xạ $\ell$ như vậy thỏa $i \, \ell(v) = \ell(Jv) = -i \, \ell(v)$, nên nó bằng $0$.
2. Lấy các phần kiểu $(0, 1)$ trong $d(fg) = f \, dg + g \, df$. Phép nhân với một hàm bảo toàn kiểu.
:::

::: solution exr:sdf-orders-infinity
1. Hàm $x$ có một cực điểm cấp $2$ tại $\infty$, nên $\operatorname{ord}_\infty (dx) = -2 - 1 = -3$, và $\operatorname{ord}_\infty (dx/y) = -3 + 5 = 2$.
2. Ta có $\operatorname{ord}_\infty (x^i y^j \, dx) = -2i - 5j - 3$.
3. Tại một điểm $(a, 0)$ với $a^5 = 1$, $y$ là một bản đồ, $x \neq 0$, và $dx = 2y \, dy/(5x^4)$ có cấp $1$. Vậy cấp của $x^i y^j \, dx$ là $j + 1$, và ta cần $j \geq -1$. Tại các điểm afin khác không có cực điểm khi $i \geq 0$. Tại $\infty$ ta cần $2i + 5j + 3 \leq 0$. Với $j \geq 0$ điều này không đúng, và với $j = -1$ nó nói rằng $i \leq 1$. Vậy các dạng đó là $dx/y$ và $x \, dx/y$.
:::

::: solution exr:sdf-residue-algebra
1. Nếu $F = \sum a_n z^n$ thì $F' = \sum n a_n z^{n - 1}$, và hệ số của $z^{-1}$ là $0 \cdot a_0 = 0$. Với $n \neq -1$, ta có $w^n \, dw = dF$ với $F = w^{n + 1}/(n + 1)$, một hàm phân hình của $z$ tại $0$. Vậy trong bản đồ $z$, nó bằng $F'(z) \, dz$, với thặng dư $0$.
2. Ta có $dw = (h + z h') \, dz$, nên $dw/w = dz/z + (h'/h) \, dz$. Số hạng thứ hai chỉnh hình tại $0$, vì $h(0) \neq 0$.
3. Ta có $\omega = \sum_{n = -m}^{-1} c_n w^n \, dw + \omega_0$ với $\omega_0$ chỉnh hình tại $p$. Trong bản đồ $z$, thặng dư là tổng của hữu hạn thặng dư. Theo các phần 1 và 2, tổng này bằng $c_{-1} \cdot 1$, tức là thặng dư trong bản đồ $w$.
:::

::: solution exr:sdf-zeros-pencil
1. Theo @ex:sdf-genus-two, $dx/y$ không có không điểm tại điểm afin nào, và $x \, dx/y$ không có không điểm tại $\infty$. Vậy các không điểm của $x \, dx/y$ là các không điểm của hàm $x$, tức là các không điểm đơn tại $(0, i)$ và $(0, -i)$.
2. Tại $\infty$, hàm $x - a$ có một cực điểm cấp $2$ còn $dx/y$ có một không điểm kép, nên $\omega_a$ có cấp $0$. Tại các điểm afin, các không điểm là các không điểm của $x - a$. Với $a^5 \neq 1$, đó là hai không điểm đơn tại $(a, \pm \sqrt{a^5 - 1})$. Với $a^5 = 1$, $y$ là một bản đồ tại $(a, 0)$ và $x - a = y^2/(5a^4) + \cdots$, nên có một không điểm kép tại $(a, 0)$.
3. Cho $\omega = (c_0 + c_1 x) \, dx/y$. Tại một điểm afin $p = (x_0, y_0)$, nó triệt tiêu đúng khi $c_0 + c_1 x_0 = 0$, nên nó là một bội của $\omega_{x_0}$. Tại $\infty$, $dx/y$ triệt tiêu còn $x \, dx/y$ thì không, nên $\omega$ triệt tiêu đúng khi $c_1 = 0$, và nó là một bội của $dx/y$.
:::

::: solution exr:sdf-pullback
Đặt $e = e_p$. Lấy các bản đồ $z$ tại $p$ và $w$ tại $F(p)$ với $w = z^e$, và cho $\omega = \sum_{n \geq k} c_n w^n \, dw$ với $c_k \neq 0$. Khi đó
$$ F^* \omega = \sum_{n \geq k} e \, c_n \, z^{e(n + 1) - 1} \, dz . $$

1. Số mũ đầu tiên là $e(k + 1) - 1$. Chỉ các điểm nằm trên các cực điểm của $\omega$ mới có thể là cực điểm. Nếu chúng có một điểm giới hạn $q$ thì do tính liên tục, $F(q)$ là một cực điểm của $\omega$, và $q$ là một điểm giới hạn của thớ trên $F(q)$. Nhưng thớ đó rời rạc. Vậy $F^* \omega$ là một vi phân phân hình.
2. Số mũ $e(n + 1) - 1$ bằng $-1$ chỉ khi $n = -1$, và hệ số tương ứng là $e \, c_{-1}$.
3. Dạng $F^* dz = n z^{n - 1} \, dz$ có cấp $n - 1$ tại $0$ và $-(n - 1) - 2 = -n - 1$ tại $\infty$. Tại cả hai điểm, $e = n$. Công thức cho $n(0 + 1) - 1 = n - 1$ và $n(-2 + 1) - 1 = -n - 1$.
:::

::: solution exr:sdf-imaginary-period
1. Với $x = -t$, ta có $-h(-t) = (t + e_1)(t + e_2)(t + e_3)$, một đa thức bậc ba với các nghiệm $-e_3 > -e_2 > -e_1$, và $t$ chạy trên $[-e_3, \infty)$. Theo @eq:sdf-agm-period, tích phân bằng $\pi/M(\sqrt{-e_3 + e_1}, \sqrt{-e_3 + e_2})$.
2. Ta có $T'(x) = c/(x - e_2)^2 > 0$. Khi $x \to -\infty$ thì $T(x) \to e_2$, và $T(e_3) = e_1$. Tiếp theo
$$ T - e_1 = \frac{(e_1 - e_2)(e_3 - x)}{x - e_2} , \quad T - e_2 = \frac{(e_1 - e_2)(e_3 - e_2)}{x - e_2} , \quad T - e_3 = \frac{(e_2 - e_3)(x - e_1)}{x - e_2} . $$
Tích của chúng là $c^2 (x - e_1)(x - e_3)/(x - e_2)^3 = c^2 h(x)/(x - e_2)^4$. Vậy $T'(x) \, dx/\sqrt{-h(T(x))} = dx/\sqrt{-h(x)}$, và hai tích phân bằng nhau.
3. Trên $(e_2, e_1)$ ta có $h < 0$ và $y = \pm i \sqrt{-h}$. Hai vòng nâng của đoạn thẳng gặp nhau tại $(e_2, 0)$ và $(e_1, 0)$, nên cùng nhau chúng tạo thành một vòng kín. Trên đường đi tới, $dx/y = \mp i \, dx/\sqrt{-h}$. Trên đường đi về, cả $dx$ lẫn $y$ đều đổi dấu, nên tích phân không đổi. Chu kỳ bằng $\mp 2i$ nhân với tích phân của phần 2.
:::

::: solution exr:sdf-hurwitz-from-degree
1. Cộng công thức của @exr:sdf-pullback trên các điểm của $X$. Tổng trên thớ của $q \in Y$ là $\operatorname{ord}_q \omega \sum_{F(p) = q} e_p + \sum_{F(p) = q} (e_p - 1)$, và theo @thm:brc-degree thì $\sum_{F(p) = q} e_p = n$. Chỉ có hữu hạn số hạng khác $0$.
2. Nếu $f$ là một hàm phân hình khác hằng trên $Y$ thì $f \circ F$ cũng là một hàm phân hình khác hằng trên $X$, vì $F$ là toàn ánh. Theo @thm:sdf-degree trên $Y$ và trên $X$, $\deg \omega = 2h - 2$ và $\deg (F^* \omega) = 2g - 2$. Thay vào phần 1.
:::

::: solution exr:sdf-fermat-forms
1. Ở đây $f = x^d + y^d - 1$ và $dx/y^{d - 1} = d \, dx/f_y$, một dạng không có không điểm trên phần afin. Vậy ở đó các không điểm của $\omega_{a,b}$ là các không điểm của $x^a y^b$. Tại nơi $x = 0$ ta có $y^d = 1$, nên $f_y \neq 0$, $x$ là một bản đồ, và cấp bằng $a$ tại $d$ điểm này. Tương tự, cấp bằng $b$ tại $d$ điểm có $y = 0$. Các điểm ở vô cực là $(1 : \eta : 0)$ với $\eta^d = -1$. Trong bản đồ của @eq:sdf-plane-infinity, $G = 1 + s^d - t^d$ và $G_s = d s^{d - 1} \neq 0$, nên $t$ là một bản đồ. Với $P = x^a y^b$ ta có $Q = t^{d - 3 - a - b} s^b$, với $s = \eta \neq 0$ tại điểm đó. Vậy cấp bằng $d - 3 - a - b$.
2. Tổng bằng $d \, (a + b + d - 3 - a - b) = d(d - 3)$, và $2g - 2 = (d - 1)(d - 2) - 2 = d^2 - 3d$.
3. Cả hai ánh xạ đều đến từ các ánh xạ tuyến tính của $\mathbb{P}^2$, nên chúng là các tự đẳng cấu của $C$. Ánh xạ thứ nhất kéo lùi $\omega_{a,b}$ thành $\zeta^{a + 1} \omega_{a,b}$, và ánh xạ thứ hai kéo lùi nó thành $\zeta^{b - (d - 1)} \omega_{a,b} = \zeta^{b + 1} \omega_{a,b}$. Theo @prop:sdf-star-conformal, một tự đẳng cấu bảo toàn tích trong. Vậy $\langle \omega_{a,b}, \omega_{a',b'} \rangle$ bằng chính nó nhân với $\zeta^{a - a'}$, và cũng bằng chính nó nhân với $\zeta^{b - b'}$. Các số mũ nằm giữa $-(d - 3)$ và $d - 3$, nên các thừa số bằng $1$ chỉ khi $a = a'$ và $b = b'$. Trong các trường hợp khác, tích trong bằng $0$.
:::

::: solution exr:sdf-single-pole
1. Cho $f$ là một hàm như vậy. Khi đó $f \omega$ có đúng một cực điểm, là một cực điểm đơn tại $p$, và $\operatorname{Res}_p (f \omega) \neq 0$. Điều này mâu thuẫn với @thm:sdf-residue-theorem.
2. Tại một điểm afin, theo chứng minh của @prop:sdf-hyperelliptic-differentials, $dx/y$ có cấp $0$. Tại một điểm nằm trên $\infty$, lấy $x^{g - 1} \, dx/y = -du/v$, có cấp $0$ ở đó.
3. Theo @cor:brc-simple-pole, một hàm như vậy là một ánh xạ song chỉnh hình $X \to \mathbb{P}^1$. Khi đó $X$ có giống $0$, mâu thuẫn.
:::

::: solution exr:sdf-upper-bound
1. Dạng $\bar{\omega}$ đóng, nên $d(F \bar{\omega}) = dF \wedge \bar{\omega} = \omega \wedge \bar{\omega} + \bar{\eta} \wedge \bar{\omega}$. Số hạng cuối bằng $0$, vì cả hai thừa số đều có kiểu $(0, 1)$. Theo định lý Stokes trên $X$, một mặt không có biên, $i \int_X \omega \wedge \bar{\omega} = 0$, nên $\omega = 0$. Đẳng thức liên hợp là $\eta + \bar{\omega} = d\bar{F}$, và cùng lập luận đó cho $\eta = 0$.
2. Các dạng trong $\Omega(X)$ và $\overline{\Omega(X)}$ đều đóng, và theo @prop:sdf-orthogonal thì tổng là tổng trực tiếp. Ánh xạ là tuyến tính. Nếu mọi chu kỳ của $\omega + \bar{\eta}$ đều bằng $0$ thì theo @thm:sdf-period-map nó bằng $dF$, và theo phần 1 nó bằng $0$. Không gian $\operatorname{Hom}(\mathbb{Z}^{2g}, \mathbb{C})$ có số chiều $2g$. Phép liên hợp biến một cơ sở của $\Omega(X)$ thành một cơ sở của $\overline{\Omega(X)}$, nên $2 \dim \Omega(X) \leq 2g$.
:::

::: solution exr:sdf-three-kinds
1. Cho $\gamma_1$ và $\gamma_2$ là các đường đi từ $p_0$ đến $p$ trong $X \setminus P$. Hai tích phân sai khác nhau tích phân dọc đường đi kín $\gamma_1 \gamma_2^{-1}$, tức là một chu kỳ của dạng đóng $\omega$ trên $X \setminus P$. Theo @prop:sdf-residue-chart, một đường tròn nhỏ quanh $q$ cho $2 \pi i \operatorname{Res}_q \omega$.
2. Vi phân $dx/y$ thuộc loại một (@exr:sdf-cubic). Vi phân $x \, dx/y$ chỉnh hình trên phần afin. Tại $\infty$ nó bằng $-u^{-1} \, du/v$ với $\operatorname{ord} u = 2$, nên nó có một cực điểm kép. Đây là cực điểm duy nhất, nên thặng dư của nó bằng $0$, và vi phân thuộc loại hai. Vi phân $dx/((x - 2) y)$ có các cực điểm đơn tại $(2, \sqrt{6})$ và $(2, -\sqrt{6})$ với các thặng dư $1/\sqrt{6}$ và $-1/\sqrt{6}$. Tại $\infty$, thừa số $1/(x - 2)$ có một không điểm kép, nên ở đó không có cực điểm. Đây là một vi phân loại ba.
3. Trong một bản đồ có tâm tại cực điểm, $\omega = \sum_{n \geq -m} c_n z^n \, dz$ với $c_{-1} = 0$. Khi đó $\sum_{n \neq -1} c_n z^{n + 1}/(n + 1)$ là một nguyên hàm phân hình trên đĩa. Mỗi nhánh của $\int \omega$ trong đĩa thủng sai khác nguyên hàm này một hằng số.
4. Riemann cho trước các điểm và dạng của các chỗ tích phân trở nên vô hạn, với các số hạng logarit có tổng hệ số bằng $0$, cùng phần thực của $2g$ chu kỳ. Ông kết luận rằng tích phân tồn tại và được xác định sai khác một hằng số. Vậy tổng các thặng dư là điều kiện duy nhất đối với một tích phân. Một hàm là một tích phân loại hai có mọi chu kỳ đều bằng $0$. Đây là một đòi hỏi mạnh hơn, và @eq:sdf-pole-constraint phát biểu ý nghĩa của nó đối với các cực điểm. Chương 4 chứng minh sự tồn tại mà Riemann đã lấy từ nguyên lý Dirichlet.
:::

::: solution exr:sdf-fermat-periods
1. Trên $\gamma$ ta có $y = (1 - x^d)^{1/d}$. Với $t = x^d$, $x^{r - 1} \, dx = \frac{1}{d} t^{r/d - 1} \, dt$ và $y^{s - d} = (1 - t)^{s/d - 1}$. Vậy tích phân bằng $\frac{1}{d} \int_0^1 t^{r/d - 1} (1 - t)^{s/d - 1} \, dt$.
2. Đường $\gamma$ chạy từ $(0, 1)$ đến $(1, 0)$, $A \gamma$ từ $(0, 1)$ đến $(\zeta, 0)$, $B \gamma$ từ $(0, \zeta)$ đến $(1, 0)$, và $A B \gamma$ từ $(0, \zeta)$ đến $(\zeta, 0)$. Trong $\partial \kappa$, điểm $(0, 1)$ có hệ số $-1 + 1$, $(1, 0)$ có hệ số $1 - 1$, $(\zeta, 0)$ có hệ số $-1 + 1$ và $(0, \zeta)$ có hệ số $1 - 1$.
3. Ta có $A^* \omega_{r,s} = \zeta^r \omega_{r,s}$ và $B^* \omega_{r,s} = \zeta^{s - d} \omega_{r,s} = \zeta^s \omega_{r,s}$. Vậy tích phân dọc $\kappa$ bằng $1 - \zeta^r - \zeta^s + \zeta^{r + s} = (1 - \zeta^r)(1 - \zeta^s)$ nhân với tích phân dọc $\gamma$. Dọc $A^j B^k \kappa$ có thêm thừa số $\zeta^{jr + ks}$.
4. Với $d = 3$, dạng duy nhất là $\omega_{1,1} = dx/y^2$. Các thừa số $\zeta^{j + k}$ là $1, \zeta, \zeta^2$, sinh ra nhóm $\mathbb{Z}[\zeta] = \mathbb{Z} + \mathbb{Z} \zeta$. Vì $(1 - \zeta)^2 = - 3 \zeta$, lưới là $\frac{1}{3} (1 - \zeta)^2 B(\frac{1}{3}, \frac{1}{3}) \cdot \mathbb{Z}[\zeta] = B(\frac{1}{3}, \frac{1}{3}) \cdot \mathbb{Z}[\zeta]$.
:::

::: solution exr:sdf-compute
1. Ta có $I = 2.62205755429212$. Sai số của $\pi/a_n$ xấp xỉ $-1.9 \cdot 10^{-2}$, $-3.7 \cdot 10^{-5}$ và $-1.3 \cdot 10^{-10}$ với $n = 1, 2, 3$, và với $n = 4$ giá trị là chính xác trong độ chính xác kép. Vậy bốn bước là đủ, còn ba bước thì sai một đơn vị ở chữ số thập phân thứ mười.
2. Với $x = 1/\cos^2 s$, ta có $dx = 2 x \tan s \, ds$ và $x^3 - x = x (x - 1)(x + 1) = x \tan^2 s \, (x + 1)$. Vậy $dx/\sqrt{x^3 - x} = 2 \sqrt{x/(x + 1)} \, ds = 2 \, ds/\sqrt{1 + \cos^2 s}$. Công thức hình thang có sai số $7.8 \cdot 10^{-7}$ với $4$ bước và $4.2 \cdot 10^{-13}$ với $8$ bước, và với $16$ bước chỉ còn lại sai số làm tròn. Hàm dưới dấu tích phân chẵn và tuần hoàn với chu kỳ $\pi$. Vậy quy tắc trên $[0, \pi/2]$ bằng một nửa quy tắc trên một chu kỳ đầy đủ với số bước gấp đôi. Hàm này chỉnh hình trong một dải quanh trục thực, và với những hàm tuần hoàn như vậy, sai số giảm theo cấp số nhân theo số bước.
3. Chương trình trả về $\pm 5.24411510858424$, tức là $\pm 2I$, và $y$ trở về giá trị ban đầu. Co vòng về đoạn $[-1, 0]$ ta được $2 \int_{-1}^0 dx/\sqrt{x^3 - x}$, và ánh xạ $x \mapsto -1/x$ biến tích phân này thành $2I$.
:::

::: solution exr:sdf-lean
Bổ đề cần điều kiện $0$ nằm trong quả cầu mở bán kính $1$. Tích phân của $(z - 0)^{-1}$ trở thành tích phân của $z^{-1}$ nhờ `simp`.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral

open Complex

example : (∮ z in C(0, 1), z⁻¹) = 2 * Real.pi * I := by
  have h : (0 : ℂ) ∈ Metric.ball (0 : ℂ) 1 := by simp
  simpa using circleIntegral.integral_sub_inv_of_mem_ball h
```
:::
