---
title: "Tính toán"
source: content/G9-differential-topology/11-immersions-h-principle/09-hpri-computing.md
source_hash: "3444cf3c"
translator: agent
reviewed_by: ""
---

Các chứng minh trong chương này là các phép dựng. Mục này tạo ra một đường cong có nếp gợn, viết một phép lộn mặt cầu dưới dạng một công thức, và để một chương trình chứng minh rằng công thức đó không có nếp gãy.

## Một đường cong có độ dài cho trước

::: algorithm alg:hpri-corrugate (Tạo nếp gợn)
**Đầu vào:** một ánh xạ $f$, một hướng $j$, các vòng $\gamma_q$ với $\overline{\gamma_q} = \partial_jf(q)$, một số tự nhiên $N$, một điểm $q = (p, x)$.

**Đầu ra:** giá trị $f_N(q)$ của @eq:hpri-corrugation với $\chi = 1$.

1. Gọi $u$ là phần lẻ của $N x_j$. Ta được phép làm như vậy vì $\Gamma(q, u)$ có chu kỳ $1$ theo $u$.
2. Tính $I_1 = \int_0^u \gamma_q(s) \, ds$ và $I_2 = \int_0^1 \gamma_q(s) \, ds$ bằng một quy tắc tính tích phân số.
3. Trả về $f(q) + \frac{1}{N} (I_1 - u I_2)$.
:::

Trong bước 3, ta dùng trung bình $I_2$ chứ không dùng $\partial_jf(q)$. Vậy ta không cần đạo hàm nào của $f$, và kết quả liên tục theo $x_j$ ngay cả khi $I_2$ có sai số.

```go file=examples/G9/immersions/corrugate.go region=corrugate
func Corrugate(f func(float64) complex128, gamma Loops, N int) func(float64) complex128 {
    n := float64(N)
    return func(x float64) complex128 {
        g := func(s float64) complex128 { return gamma(x, s) }
        u := n*x - math.Floor(n*x)
        wave := integral(g, u) - complex(u, 0)*integral(g, 1)
        return f(x) + wave/complex(n, 0)
    }
}
```

Bảng trong @ex:hpri-long-curve là kết quả của chương trình này. Số $\alpha$ được tìm bằng phương pháp chia đôi, vì $J$ giảm trên $[0, \pi]$. Một chương trình khác đi theo đồng luân chính quy của @eq:hpri-wg trong $100$ bước. Đồng luân này đi từ đường tròn chạy hai vòng đến đường cong $e^{2\pi i s} + 2 e^{4\pi i s}$, và chương trình cộng các góc nhỏ giữa các đạo hàm kề nhau. Ở mỗi bước, chỉ số quay là $2$.

## Một phép lộn mặt cầu bằng công thức

Các công thức dưới đây dựa theo Bednorz và Bednorz [@bednorz2019]. Hình trụ với các tham số của nó, tọa độ $h$, các ánh xạ đóng hai đầu và thành phần thứ nhất của phép tháo xoắn là của họ. Phép tính vectơ pháp tuyến trong @lem:hpri-cylinder cũng vậy. Ngoài một phép tịnh tiến theo phương thẳng đứng, chúng tôi đã thay đổi ba điều. Nhân tử $1 + 2az$ đứng thay cho một hàm mũ, các tham số $a$ và $p$ thay đổi cùng nhau, và độ cao trong phép tháo xoắn đơn giản hơn.

*Một hình trụ.* Mặt cầu bỏ đi hai cực là một hình trụ. Viết một điểm của $S^2$ là $(\zeta, s)$ với $\zeta \in \mathbb{C}$, $s \in \mathbb{R}$ và $|\zeta|^2 + s^2 = 1$. Với $\zeta \neq 0$, gọi $\varphi$ là góc của $\zeta$ và đặt $h = 2s/|\zeta|^2$. Vì $h = 2s/(1 - s^2)$ tăng từ $-\infty$ đến $\infty$, cặp $(h, \varphi)$ là các tọa độ trên mặt cầu bỏ đi hai cực. Với $t$ thực và $p \in [0, 1]$, đặt $u = e^{i\varphi}$, $\kappa = 1 - p$ và
$$ G_{t,p}(h, \varphi) = (w, z), \qquad w = tu + i(hu + p \overline{u}), \qquad z = h \sin 2\varphi - \frac{t}{2} \cos 2\varphi - \kappa h . $$ {#eq:hpri-cylinder}
Ta chỉ dùng các cặp có $p = 1$, $|t| \leq 3/2$ và các cặp có $t = 3/2$, $0 \leq p \leq 1$. Với $\varphi$ cố định, ảnh là một đường thẳng. Vậy mỗi mặt được tạo thành từ các đường thẳng, mỗi giá trị $\varphi$ cho một đường.

::: lemma lem:hpri-cylinder (Hình trụ không có nếp gãy) {lean="none: một phép tính cho một họ ánh xạ; phép tính này chưa được hình thức hóa"}
Với các cặp $(t, p)$ này, ánh xạ $G_{t,p}$ là một phép dìm. Với $t = 3/2$, ta có $|w| \geq 1/2$.
:::

::: proof
Các đạo hàm của $w$ là $w_h = iu$ và $w_\varphi = itu - hu + p\overline{u}$. Thành phần thẳng đứng của vectơ pháp tuyến $G_h \times G_\varphi$ là phần ảo của $\overline{w_h} w_\varphi$, bằng $h - p \cos 2\varphi$. Ở nơi thành phần này khác $0$, ánh xạ là một phép dìm. Giả sử $h = p \cos 2\varphi$. Khi đó $w_\varphi = iu(t - p \sin 2\varphi)$. Ta viết thành phần nằm ngang của vectơ pháp tuyến dưới dạng một số phức:
$$ \begin{aligned} i(z_h w_\varphi - z_\varphi w_h) &= -u \bigl( (\sin 2\varphi - \kappa)(t - p \sin 2\varphi) - 2p \cos^2 2\varphi - t \sin 2\varphi \bigr) \\ &= u \bigl( p(2 - \sin^2 2\varphi - \kappa \sin 2\varphi) + \kappa t \bigr) . \end{aligned} $$
Với $p = 1$, ta có $\kappa = 0$, và nhân tử đi với $u$ ít nhất là $1$. Với $t = 3/2$, nhân tử này ít nhất là $p(1 - \kappa) + \kappa t = p^2 + \frac{3}{2}(1 - p) > 0$. Vậy vectơ pháp tuyến không bao giờ bằng $\mathbf{0}$.

Từ $w \overline{u} = t + ih + ip\overline{u}^2$, ta được $|w|^2 = (t + p \sin 2\varphi)^2 + (h + p \cos 2\varphi)^2$. Với $t = 3/2$, bình phương thứ nhất ít nhất là $1/4$.
:::

*Đóng hai đầu.* Khi $h \to \pm\infty$, hình trụ chạy ra vô cực. Hai ánh xạ đưa nó trở lại. Với $a = p/4$, đặt
$$ C(w, z) = \Bigl( \frac{w}{(p + |w|^2)^{1/4}}, \ \frac{z}{p + |w|^2} \Bigr), \qquad E(w, z) = \Bigl( \frac{(1 + 2az) w}{a^2 + |w|^2}, \ \frac{z(a^2 - |w|^2) + a}{a^2 + |w|^2} \Bigr) . $$ {#eq:hpri-closing}
Ánh xạ $C$ làm cho mặt trở nên phẳng ở xa, còn $E$ tương tự một phép nghịch đảo: nó đưa vô cực về điểm $(0, 0)$. Đặt $F_{t,p} = E \circ C \circ G_{t,p}$. Trong các tọa độ $(\zeta, s)$, mọi mẫu số bằng $0$ tại hai cực đều được rút gọn hết. Với
$$ \begin{aligned} A &= t|\zeta|^2 + 2is + ip \overline{\zeta}^2, & Z &= 2s \operatorname{Im} \zeta^2 - \tfrac{t}{2} |\zeta|^2 \operatorname{Re} \zeta^2 - 2 \kappa s |\zeta|^2 , \\ S &= p|\zeta|^4 + |A|^2, & D &= \tfrac{p^2}{16} |\zeta|^2 \sqrt{S} + |A|^2 \end{aligned} $$
ta được
$$ F_{t,p}(\zeta, s) = \frac{1}{D} \Bigl( \Bigl( 1 + \frac{pZ}{2S} \Bigr) S^{1/4} A \zeta, \ \frac{Z}{S} \Bigl( \frac{p^2}{16} |\zeta|^2 \sqrt{S} - |A|^2 \Bigr) + \frac{p}{4} |\zeta|^2 \sqrt{S} \Bigr) . $$ {#eq:hpri-explicit}
Để kiểm tra công thức này, hãy chú ý rằng $A\zeta = |\zeta|^3 w$, $Z = |\zeta|^4 z$ và $S = |\zeta|^4 (p + |w|^2)$ với $(w, z) = G_{t,p}(h, \varphi)$.

*Tháo xoắn.* Với $p = 0$ và $t = 3/2$, mặt này chưa phải là một mặt cầu tròn. Với $\lambda \in [0, 1]$ và $\mu = 1 - \lambda$, lấy $t = 3/2$ và lấy $Z$ ứng với $p = 0$, rồi đặt
$$ A_\lambda = t(\mu |\zeta|^2 + \lambda) + 2i\mu s, \qquad F^\lambda(\zeta, s) = \Bigl( \frac{A_\lambda \zeta}{|A_\lambda|^{3/2}}, \ -\frac{\mu Z}{|A_0|^2} + \frac{\lambda s}{\sqrt{t}} \Bigr) . $$ {#eq:hpri-unwind}
Khi đó $F^0 = F_{3/2, 0}$, và $F^1(\zeta, s) = (\zeta, s)/\sqrt{t}$ là mặt cầu tròn bán kính $\sqrt{2/3}$.

::: proposition prop:hpri-explicit (Một phép lộn mặt cầu tường minh) {lean="none: một phép tính cho một họ ánh xạ; phép tính này chưa được hình thức hóa"}
Mọi ánh xạ $F_{t,p}$ với các cặp $(t, p)$ ở trên và mọi ánh xạ $F^\lambda$ là các phép dìm trơn $S^2 \to \mathbb{R}^3$, và chúng phụ thuộc trơn vào các tham số. Đặt $R(w, z) = (iw, z)$. Khi đó $F_{-t,1}(\zeta, s) = R \bigl( F_{t,1}(i\zeta, -s) \bigr)$. Đường đi
$$ \iota/\sqrt{t} = F^1 \to F^0 = F_{3/2,0} \to F_{3/2,1} \to F_{-3/2,1} \to -\iota/\sqrt{t} $$
là một phép lộn mặt cầu, sai khác một tỉ lệ. Phần cuối của đường đi là phần đầu chạy ngược lại, với $(\zeta, s)$ được thay bằng $(i\zeta, -s)$ và với $R$ áp dụng cho các giá trị.
:::

::: proof
*Kế hoạch.* Ở ngoài hai cực, ta chứng tỏ rằng $C$ và $E$ là các phép dìm đơn ánh ở những nơi ta dùng chúng. Tại hai cực, ta tính vi phân. Với phép tháo xoắn, ta tính trực tiếp.

*Ánh xạ $C$.* Ánh xạ này nhân $z$ với một hàm dương của $|w|$ và biến $|w| = \varrho$ thành $\varrho (p + \varrho^2)^{-1/4}$. Đạo hàm của hàm này là $(p + \varrho^2)^{-5/4} (p + \varrho^2/2)$, và đạo hàm đó dương khi $p > 0$, và cũng dương khi $p = 0$ nếu $\varrho > 0$. Vậy với $p > 0$, ánh xạ $C$ là một vi phôi từ $\mathbb{R}^3$ lên ảnh của nó. Với $p = 0$, nó là một vi phôi trên tập $w \neq 0$, và theo @lem:hpri-cylinder, các giá trị của $G_{3/2,0}$ nằm trong tập đó.

*Ánh xạ $E$.* Với $a = 0$, nó là $(w, z) \mapsto (w/|w|^2, -z)$, một vi phôi của tập $w \neq 0$. Với $a > 0$, gọi $\sigma(v) = (2v, 1 - |v|^2)/(1 + |v|^2)$ là ánh xạ ngược của một phép chiếu nổi lên $S^2$. Khi đó
$$ E(w, z) = \Bigl( 0, \frac{1}{2a} \Bigr) + \frac{1 + 2az}{2a} \, \sigma \Bigl( \frac{w}{a} \Bigr) . $$
Đây là các tọa độ cực quanh điểm $(0, 1/2a)$, với khoảng cách $(1 + 2az)/2a$ và hướng $\sigma(w/a)$. Vậy $E$ là một phép dìm đơn ánh trên tập $1 + 2az > 0$.

*Các giá trị của $C \circ G$ nằm trong tập này.* Với $(w, z) = G_{t,p}(h, \varphi)$, ta phải chứng tỏ rằng $\frac{p}{2} |z| < p + |w|^2$. Đặt $y = |h + p \cos 2\varphi|$. Khi đó $|h| \leq y + p$ và $|z| \leq (y + p)(1 + \kappa) + \frac{3}{4}$, trong đó $1 + \kappa = 2 - p$. Vì $p(2 - p) \leq 1$, ta được
$$ \frac{p}{2} |z| \leq \frac{y}{2} + \frac{p}{2} + \frac{3p}{8} \leq y^2 + \frac{1}{16} + \frac{7p}{8} . $$
Với $p = 1$, vế phải nhỏ hơn $1 + y^2 \leq p + |w|^2$. Với $t = 3/2$, vế phải nhỏ hơn $p + y^2 + \frac{1}{4} \leq p + |w|^2$. Vậy $F_{t,p}$ là một phép dìm ở ngoài hai cực.

*Hai cực.* Tại $\zeta = 0$, ta có $s = \pm 1$, $A = 2is$, $Z = 0$ và $S = D = 4$. Ở ngoài hai cực, $S = |\zeta|^4 (p + |w|^2)$ là dương, vì $p > 0$ hoặc $|w| \geq \frac{1}{2}$, và khi đó cũng có $D > 0$. Vậy $S$ và $D$ dương trên toàn bộ mặt cầu, và @eq:hpri-explicit trơn. Ở gần một cực, $\zeta$ là một tọa độ. Vi phân của thành phần thứ nhất tại $\zeta = 0$ là phép nhân với $S^{1/4} A / D = is/\sqrt{2} \neq 0$. Vậy $F_{t,p}$ là một phép dìm tại hai cực.

*Phép tháo xoắn.* Số $A_\lambda$ không bao giờ bằng $0$: tại $s = 0$ nó bằng $t$, và với $s \neq 0$ thì hoặc $\mu s \neq 0$, hoặc $\mu = 0$ và $A_\lambda = t$. Tại hai cực, vi phân của thành phần thứ nhất là phép nhân với $A_\lambda/|A_\lambda|^{3/2} \neq 0$. Với các điểm khác, viết thành phần thứ nhất là $w = \varrho e^{i(\varphi + \theta)}$, trong đó $\varrho$ và góc $\theta$ của $A_\lambda$ chỉ phụ thuộc vào $s$. Khi đó $w_\varphi = iw$ và $w_s = (\varrho'/\varrho + i\theta')w$. Thành phần thẳng đứng của vectơ pháp tuyến là $\operatorname{Im}(\overline{w_s} w_\varphi) = \varrho \varrho'$. Với $x = |\zeta|^2 = 1 - s^2$, ta có
$$ \varrho^4 = \frac{x^2}{t^2 (\mu x + \lambda)^2 + 4\mu^2 (1 - x)} , $$
và đạo hàm của nó theo $x$ cùng dấu với $t^2 \lambda (\mu x + \lambda) + 4\mu^2 - 2\mu^2 x$. Biểu thức này dương khi $0 < x \leq 1$. Vậy $\varrho' \neq 0$, trừ trên xích đạo $s = 0$, nơi $x' = 0$.

Trên xích đạo, ta có $w_s = i\theta' w$, và phần nằm ngang của vectơ pháp tuyến là $i(H_s w_\varphi - H_\varphi w_s) = -(H_s - \theta' H_\varphi) w$, trong đó $H$ là độ cao. Ta cũng có $\theta' = 2\mu/t$ trên xích đạo. Trong các tọa độ của hình trụ, $Z/|A_0|^2 = (h \sin 2\varphi - \frac{t}{2} \cos 2\varphi - h)/(t^2 + h^2)$, và $dh/ds = 2$ tại $s = 0$. Vậy
$$ H_\varphi = -\frac{\mu}{t} \sin 2\varphi, \qquad H_s = \frac{2\mu}{t^2} (1 - \sin 2\varphi) + \frac{\lambda}{\sqrt{t}}, \qquad H_s - \theta' H_\varphi = \frac{2\mu}{t^2} (1 - \lambda \sin 2\varphi) + \frac{\lambda}{\sqrt{t}} > 0 . $$

*Tính đối xứng.* Ở một bên, thay $(t, \zeta, s)$ bằng $(-t, \zeta, s)$, và ở bên kia, thay bằng $(t, i\zeta, -s)$, với $p = 1$. Vì $(i\zeta)^2 = -\zeta^2$, ta được $A(t; i\zeta, -s) = -A(-t; \zeta, s)$ và $Z(t; i\zeta, -s) = Z(-t; \zeta, s)$, còn $S$ và $D$ bằng nhau ở hai bên. Vậy các độ cao bằng nhau, và thành phần thứ nhất của $F_{t,1}(i\zeta, -s)$ bằng $-i$ lần thành phần thứ nhất của $F_{-t,1}(\zeta, s)$. Đây là khẳng định cần chứng minh.

*Đường đi.* Mỗi phần là một đồng luân chính quy, và khi dùng hàm bậc thang trơn của @lem:pou-step theo mỗi tham số thì chúng khớp trơn với nhau. Phần cuối bắt đầu tại $R(F_{3/2,1}(i\zeta, -s)) = F_{-3/2,1}(\zeta, s)$, và nó kết thúc tại $R(F^1(i\zeta, -s)) = (i \cdot i\zeta, -s)/\sqrt{t} = -(\zeta, s)/\sqrt{t}$.
:::

@fig:hpri-eversion cho thấy sáu giai đoạn. Ở giữa, với $t = 0$, tính đối xứng nói rằng $F_{0,1}(\zeta, s) = R(F_{0,1}(i\zeta, -s))$. Phép quay không gian một phần tư vòng biến mặt này thành chính nó, và nó đổi chỗ mặt màu đỏ và mặt màu xanh. Vậy ở giữa phép lộn, hai phía có vai trò như nhau.

::: figure fig:hpri-eversion {fig=g9-hpri-eversion width=1.0}
Sáu giai đoạn của phép lộn trong @prop:hpri-explicit, được cắt mở ra. Mặt ngoài của mặt cầu đầu tiên có màu đỏ, mặt trong có màu xanh. (a) Mặt cầu tròn $F^1$. (b) Mặt cầu bị xoắn $F^0$. (c) $F_{3/2,1}$. (d) $F_{3/4,1}$. (e) Giai đoạn giữa $F_{0,1}$. (f) $F_{-3/2,1}$: bây giờ phần lớn mặt ngoài có màu xanh.
:::

Đây là chương trình cho $F_{t,p}$. Kiểu `T` có thể là một kiểu số. Trong chứng minh, nó là một kiểu hàm với các khoảng. Tệp này còn có một hàm thứ hai cho $F^\lambda$.

```go file=examples/G9/immersions/eversion.go region=bend
func Bend[T Real[T]](a, b, s, t, p T) [3]T {
    r := a.Sq().Add(b.Sq())
    c, d := a.Sq().Sub(b.Sq()), a.Mul(b).Scale(2) // zeta^2 = c + id
    x := t.Mul(r).Add(p.Mul(d))                   // A = x + iy
    y := s.Scale(2).Add(p.Mul(c))
    z := s.Mul(d).Scale(2).Sub(t.Mul(r).Mul(c).Scale(0.5)).
        Sub(t.Const(1).Sub(p).Mul(s).Mul(r).Scale(2))
    n := x.Sq().Add(y.Sq())
    S := p.Mul(r.Sq()).Add(n)
    root := S.Sqrt()
    e := p.Mul(r).Mul(root).Scale(0.25)
    g := e.Mul(p).Scale(0.25)
    h, i := z.Mul(S.Inv()), g.Add(n).Inv()
    k := i.Mul(root.Sqrt()).Mul(t.Const(1).Add(p.Mul(h).Scale(0.5)))
    return [3]T{
        k.Mul(x.Mul(a).Sub(y.Mul(b))),
        k.Mul(x.Mul(b).Add(y.Mul(a))),
        i.Mul(h.Mul(g.Sub(n)).Add(e)),
    }
}
```

## Một phép thử nếp gãy

Một chương trình có thể xác nhận @prop:hpri-explicit mà không cần phép tính của ta hay không? Nó có thể xét giá trị kỳ dị nhỏ nhất của $d(F_{t,p})_x$, tức là độ dài nhỏ nhất của ảnh của một vectơ tiếp xúc đơn vị. @fig:hpri-test cho thấy giá trị nhỏ nhất trên mặt cầu ở mỗi giai đoạn. Nhưng một lưới có các khe hở, và một nếp gãy có thể ẩn trong đó. Ta cần một cận cho biết vectơ pháp tuyến thay đổi nhanh đến mức nào.

::: figure fig:hpri-test {fig=g9-hpri-test width=1.0}
Giá trị kỳ dị nhỏ nhất của vi phân trên toàn bộ mặt cầu, dọc theo nửa đầu của phép lộn. Nửa sau có cùng các giá trị, do tính đối xứng. Đường cong nét đứt ứng với ánh xạ đẩy hai nửa của mặt cầu xuyên qua nhau. Đường này đạt $0$ tại nếp gãy.
:::

Mặt cầu là ảnh của sáu mặt của một hình lập phương: một mặt với các tọa độ $(v_1, v_2) \in [-1, 1]^2$ được đưa đến $(\pm 1, v_1, v_2)/\sqrt{1 + v_1^2 + v_2^2}$ hoặc đến một hoán vị của điểm này. Trên một mặt của hình lập phương, đặt $n = \partial_1 f \times \partial_2 f$, một hàm của $(v_1, v_2, t)$, trong đó $t$ là tham số của họ. Ánh xạ là một phép dìm ở nơi $n \neq \mathbf{0}$.

::: lemma lem:hpri-clear (Một hộp không có nếp gãy) {lean="none: Mathlib có bất đẳng thức giá trị trung bình mà chứng minh dùng"}
Cho $B \subset \mathbb{R}^3$ là một hộp với tâm $c$ và các nửa cạnh $\delta_1, \delta_2, \delta_3$. Cho $n \colon B \to \mathbb{R}^3$ thuộc lớp $C^1$ và cho $d \in \mathbb{R}^3$ là một vectơ. Giả sử
$$ d \cdot n(c) > \sum_{j=1}^3 \delta_j L_j, \qquad L_j \geq \max_B \, \lvert d \cdot \partial_j n \rvert . $$ {#eq:hpri-clear}
Khi đó $n$ không có không điểm nào trong $B$.
:::

::: proof
Với $b \in B$, đặt $g(\tau) = d \cdot n(c + \tau(b - c))$ khi $0 \leq \tau \leq 1$. Khi đó $|g'(\tau)| \leq \sum_j |b_j - c_j| L_j \leq \sum_j \delta_j L_j$. Vậy $d \cdot n(b) = g(1) \geq g(0) - \sum_j \delta_j L_j > 0$.
:::

Các số $L_j$ là các hằng số Lipschitz cho một hộp. Để có các số này, ta cần các đạo hàm cấp hai của $f$ trên toàn bộ hộp, và ta không tính các đạo hàm đó bằng tay. Như trong @alg:trnv-certificate, mỗi số được thay bằng một khoảng chứa nó, và mỗi phép toán làm tròn đầu dưới xuống và đầu trên lên. Chương trình mang theo giá trị của một hàm cùng với các đạo hàm của nó, và dùng quy tắc tích và quy tắc dây chuyền. Vậy các sai số của số dấu phẩy động nằm trong các khoảng. Nếu phép thử trả lời “đạt” thì bất đẳng thức @eq:hpri-clear đúng với các số chính xác. Ở đây ta giả sử rằng chương trình và máy tuân theo các quy tắc của chúng.

::: algorithm alg:hpri-crease-test (Phép thử nếp gãy)
**Đầu vào:** một họ $f$ các ánh xạ $S^2 \to \mathbb{R}^3$, một khoảng thời gian, một độ sâu.

**Đầu ra:** “không có nếp gãy”, hoặc một hộp nhỏ còn để ngỏ.

1. Cắt tích của các mặt của hình lập phương với khoảng thời gian thành các hộp.
2. Với một hộp có tâm $c$, gọi $d$ là một giá trị gần đúng của $n(c)$. Tính một khoảng chứa $d \cdot n(c)$ và các khoảng chứa mọi giá trị của $d \cdot \partial_j n$ trên hộp, rồi kiểm tra @eq:hpri-clear bằng các đầu của các khoảng này.
3. Nếu bất đẳng thức đúng thì hộp đạt. Nếu không, cắt đôi hộp theo cạnh có tích $\delta_j L_j$ lớn nhất, và quay lại bước 2 với mỗi nửa. Nếu một cận $L_j$ là vô hạn, hãy cắt cạnh dài nhất.
4. Nếu một hộp đã bị cắt đủ số lần mà độ sâu cho phép và vẫn không đạt, hãy trả về hộp đó. Nếu mọi hộp đều đạt, trả về “không có nếp gãy”.
:::

```go file=examples/G9/immersions/crease.go region=clear
func (b Box) Clear(f Family) (bool, [3]float64) {
    mid, box := b.normal(f, false), b.normal(f, true)
    var d [3]float64
    for i := range d {
        d[i] = mid[0][i].Lo
    }
    low := dot(d, mid[0]).Lo
    var part [3]float64
    for j := range part {
        s := dot(d, box[j+1])
        part[j] = up(max(-s.Lo, s.Hi) * b.Rad[j])
        low = down(low - part[j])
    }
    return low > 0, part
}
```

Nhờ phép quay $(\zeta, s) \mapsto (-\zeta, s)$, biến $w$ thành $-w$, chỉ cần xét bốn trong sáu mặt của hình lập phương. Chương trình chứng minh rằng nửa đầu của phép lộn không có nếp gãy. Không còn hộp nào để ngỏ:

| Phần | Họ | Tham số | Số hộp |
| --- | --- | --- | ---: |
| tháo xoắn | $F^\lambda$ | $0 \leq \lambda \leq 1$ | $144142$ |
| từ $F^0$ đến $F_{3/2,1}$ | $F_{3/2,p}$ | $0 \leq p \leq 1$ | $1462997$ |
| phần giữa | $F_{t,1}$ | $0 \leq t \leq 3/2$ | $5325423$ |

Nửa sau cũng như vậy, do tính đối xứng trong @prop:hpri-explicit. Lần chạy này mất chưa đến hai giờ trên một máy chủ đang bận. Khi không có cờ `-full`, phép thử chỉ xét một phần năm mươi của mỗi khoảng tham số.

Câu trả lời “còn một hộp để ngỏ” không chứng minh điều gì: độ sâu có thể quá nhỏ. Với họ $(x, y, (1 - 2t)z)$ của @ex:hpri-flat, phép thử phải kết thúc như vậy ở mọi độ sâu. Với độ sâu $24$, nó trả về các hộp chứa một điểm của xích đạo tại một thời điểm có $|t - \frac{1}{2}| < 0.0002$. Đây chính là chỗ có nếp gãy.

::: pitfall pit:hpri-grid (Một số nhỏ không phải là số không, và một số dương không phải là chứng minh)
Giá trị kỳ dị nhỏ nhất trên một lưới là dương ở mỗi giai đoạn. Điều này không loại trừ một nếp gãy nằm giữa các điểm lưới. Mặt khác, giá trị nhỏ nhất $0.11$ trong @fig:hpri-test là nhỏ, nhưng nó không phải là dấu hiệu của một nếp gãy. Chỉ có một cận cho sự thay đổi, như trong @lem:hpri-clear, mới biến hữu hạn giá trị thành một chứng minh.
:::

::: check chk:hpri-computing
1. Trong @alg:hpri-corrugate, điều gì sẽ hỏng nếu bước 3 dùng $\partial_jf(q)$ và giá trị số của $I_2$ khác nó một lượng $10^{-3}$?
2. Hãy tính $F_{0,1}$ tại các điểm $(\zeta, 0)$ của xích đạo với $\zeta = 1$ và với $\zeta = i$.
3. Phép thử dùng vectơ $d$ ở gần $n(c)$. @lem:hpri-clear có sai với một $d$ khác không? Tại sao cách chọn này là tốt?
:::
