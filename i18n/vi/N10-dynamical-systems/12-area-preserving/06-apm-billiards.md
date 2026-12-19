---
title: Bi-a
source: content/N10-dynamical-systems/12-area-preserving/06-apm-billiards.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một quả bi lăn không ma sát bên trong một bàn và nảy khỏi mép bàn, với góc phản xạ bằng góc tới. Lấy một bàn tròn bán kính $1$, và cho quả bi rời điểm có độ dài cung $s$ theo góc $\alpha \in (0, \pi)$ với tiếp tuyến. Dây cung mà nó đi theo chắn một cung có độ dài $2\alpha$, và nó gặp lại đường tròn theo cùng góc đó. Vậy các lần nảy tuân theo ánh xạ $(s, \alpha) \mapsto (s + 2\alpha, \alpha)$, một ánh xạ xoắn của hình vành khăn với một đường tròn có góc cố định qua mọi điểm.

::: definition def:apm-billiard (Ánh xạ bi-a)
Cho $\Gamma$ là một đường cong đóng lớp $C^2$ có độ dài $\ell$, bao một tập lồi, với độ cong dương khắp nơi, và cho $\gamma(s)$ là điểm của nó tại độ dài cung $s$, theo chiều ngược kim đồng hồ. **Ánh xạ bi-a** $B$ biến $(s, \alpha)$, với $\alpha \in (0, \pi)$, thành $(s', \alpha')$. Ở đây $\gamma(s')$ là điểm tiếp theo của $\Gamma$ trên tia xuất phát từ $\gamma(s)$ theo góc $\alpha$ với $\gamma'(s)$, và $\alpha'$ là góc từ $\gamma'(s')$ tới hướng phản xạ. Ta dùng $p = -\cos\alpha \in (-1, 1)$ thay cho $\alpha$.
:::

::: proposition prop:apm-billiard-area (Ánh xạ bi-a bảo toàn diện tích)
Trong tọa độ $(s, p)$, ánh xạ bi-a là một ánh xạ xoắn của mặt trụ có chu vi $\ell$. Hàm $h(s, s') = -|\gamma(s') - \gamma(s)|$ sinh ra nó theo nghĩa của @thm:apm-generating-function.
:::

::: proof
Cho $L(s, s') = |\gamma(s') - \gamma(s)|$ với $s < s' < s + \ell$, và $u = (\gamma(s') - \gamma(s))/L$. Khi đó $\partial L/\partial s = -\langle u, \gamma'(s) \rangle = -\cos\alpha = p$. Ngoài ra $\partial L/\partial s' = \langle u, \gamma'(s') \rangle = \cos\alpha' = -p'$, vì phép phản xạ giữ thành phần tiếp tuyến của $u$. Do đó $p = -\partial_1 h$ và $p' = \partial_2 h$, đây là @eq:apm-generating. Lấy đạo hàm thêm một lần cho $\partial_1 \partial_2 L = \sin\alpha \sin\alpha' / L > 0$, nên $\partial_1 \partial_2 h < 0$. Phần 1 của @thm:apm-generating-function cho phần còn lại, vì ánh xạ bi-a là đơn ánh: quả bi đi ngược lại đúng dây cung cũ.
:::

Vậy độ đo $ds \, dp = \sin\alpha \, ds \, d\alpha$ được bảo toàn. Trong bàn tròn, $p$ cũng được bảo toàn, và mỗi đường tròn $p = c$ là một đường tròn bất biến. Theo @eq:apm-euler-lagrange, các quỹ đạo của ánh xạ bi-a là các điểm tới hạn của chu vi các đa giác khép kín nội tiếp trong $\Gamma$. Bằng cách này, với mọi $p$ và $q$ nguyên tố cùng nhau với $0 < p < q$, Birkhoff tìm được ít nhất hai quỹ đạo chu kỳ $q$ quấn $p$ vòng quanh bàn [@birkhoff1927]. Đa giác có chu vi dài nhất là một trong hai quỹ đạo đó. Ta chứng minh trường hợp $q = 2$.

::: theorem thm:apm-billiard-two-periodic (Hai quỹ đạo chu kỳ hai)
Mọi bàn của @def:apm-billiard có ít nhất hai quỹ đạo chu kỳ $2$ không cùng một dây cung. Nếu nó có đúng hai quỹ đạo như vậy, chúng là đường kính và dây cung hẹp nhất của nó.
:::

::: proof
Một quỹ đạo chu kỳ $2$ nảy đi nảy lại dọc một dây cung vuông góc với $\Gamma$ tại cả hai đầu. Một dây cung dài nhất $\gamma(s_1)\gamma(s_2)$, tồn tại nhờ tính compact, là một điểm tới hạn của $L$. Vậy $\partial_1 L = \partial_2 L = 0$, cả hai góc bằng $\pi/2$, và dây cung là một quỹ đạo.

Với quỹ đạo thứ hai, cho $u(\varphi) = (\cos\varphi, \sin\varphi)$ và cho $x_\pm(\varphi)$ là các điểm của $\Gamma$ tại đó $\pm\langle x, u(\varphi) \rangle$ lớn nhất. Độ rộng $w(\varphi) = \langle x_+ - x_-, u \rangle$ khả vi, và vì $u$ pháp tuyến với $\Gamma$ tại $x_\pm$, $w'(\varphi) = \langle x_+ - x_-, u'(\varphi) \rangle$. Tại một điểm cực tiểu của $w$, dây cung $x_+ - x_-$ vuông góc với $u'$, nên song song với $u$, và nó vuông góc với $\Gamma$ tại cả hai đầu. Dây cung dài nhất có độ dài $\max w$. Nếu hai dây cung trùng nhau thì $\min w = \max w$, bàn có độ rộng không đổi, và mọi hướng cho một dây cung chu kỳ $2$.
:::

## Hình elip

Với elip $x_1^2/a^2 + x_2^2/b^2 = 1$, $a > b > 0$, đặt $A = \operatorname{diag}(1/a^2, 1/b^2)$. Với một điểm $x$ của elip và vận tốc đơn vị $v$ rời khỏi nó, tích phân Joachimsthal là $J = \langle Ax, v \rangle$. @exr:apm-joachimsthal chứng minh rằng ánh xạ bi-a bảo toàn $J$. Một **tụ quang** của một bàn bi-a là một đường cong mà mọi dây cung của một quỹ đạo đều tiếp xúc. @fig:apm-ellipse cho thấy hai quỹ đạo và các tụ quang của chúng.

::: figure fig:apm-ellipse {fig=n10-apm-ellipse panels=2 width=1.0}
Các quỹ đạo bi-a trong elip $x^2/4 + y^2 = 1$, mỗi quỹ đạo $40$ dây cung. (a) Từ tham số $t = 0.3$ theo góc $0.9$: các dây cung quấn quanh một elip cùng tiêu điểm, với $\lambda = 0.774$. (b) Từ $t = 1.2$ theo góc $0.8$: các dây cung đi qua giữa hai tiêu điểm $(\pm\sqrt3, 0)$ và tiếp xúc với một hyperbol cùng tiêu điểm, với $\lambda = 1.856$.
:::

::: proposition prop:apm-ellipse-caustic (Tụ quang của elip)
Cho $\lambda = a^2 b^2 J^2$ với một quỹ đạo trong elip, $\lambda \ne b^2$. Mọi dây cung của quỹ đạo tiếp xúc với đường conic $x_1^2/(a^2 - \lambda) + x_2^2/(b^2 - \lambda) = 1$, có cùng tiêu điểm với bàn. Nó là một elip nếu $\lambda < b^2$ và là một hyperbol nếu $b^2 < \lambda < a^2$.
:::

::: proof
Đường thẳng có pháp tuyến đơn vị $n$ và khoảng cách $d$ tới $0$ tiếp xúc với $x_1^2/c_1 + x_2^2/c_2 = 1$ khi và chỉ khi $d^2 = c_1 n_1^2 + c_2 n_2^2$. Với đường thẳng qua $x$ có hướng $v$, $n = (-v_2, v_1)$ và $d = x_1 v_2 - x_2 v_1$. Vậy nó tiếp xúc với đường conic tham số $\lambda$ khi $\lambda = b^2 v_1^2 + a^2 v_2^2 - d^2$. Đặt $y = (x_1/a, x_2/b)$, một vectơ đơn vị, và $z = (b v_1, a v_2)$. Khi đó $\langle y, z \rangle = abJ$ và $y_1 z_2 - y_2 z_1 = d$, và đẳng thức $\langle y, z \rangle^2 + (y_1 z_2 - y_2 z_1)^2 = |y|^2 |z|^2$ cho $a^2 b^2 J^2 = b^2 v_1^2 + a^2 v_2^2 - d^2$. Vì $J$ như nhau với mọi dây cung, $\lambda$ cũng vậy. Các tiêu điểm nằm tại $\pm\sqrt{(a^2 - \lambda) - (b^2 - \lambda)}$, như đối với bàn.
:::

Trong @fig:apm-billiard-phase, các quỹ đạo với $\lambda < 1$ đi vòng quanh bàn, và các quỹ đạo với $\lambda > 1$ dao động quanh trục ngắn. Elip không có quỹ đạo hỗn loạn nào.

::: figure fig:apm-billiard-phase {fig=n10-apm-billiard-phase panels=1 width=1.0}
Mặt trụ pha của bàn bi-a trong $x^2/4 + y^2 = 1$, có độ dài $9.688$, với $s$ đo từ $(2, 0)$. $16$ quỹ đạo rời $(0, 1)$ theo các góc $k\pi/17$; mỗi quỹ đạo nằm trên một tập mức của $J$. Các chấm là quỹ đạo chu kỳ $2$ trên trục ngắn, là eliptic; các chấm rỗng là quỹ đạo trên trục dài, là hyperbolic.
:::

::: algorithm alg:apm-billiard (Ánh xạ bi-a)
1. đầu vào: một đường cong lồi $c(t)$ chu kỳ $P$, một tham số $t$ và một vận tốc đơn vị $v$ hướng vào trong bàn
2. tìm $j$ đầu tiên sao cho $c(t + jP/64)$ nằm trên hoặc bên trái tia từ $c(t)$ theo $v$, quét $j = 1, \dots, 63$
3. chia đôi giữa hai tham số quét cuối cùng tới tận bit cuối, được $t'$
4. phản xạ: $v' \leftarrow 2\langle v, \tau \rangle \tau - v$ với $\tau$ là tiếp tuyến đơn vị tại $t'$
5. trả về $t'$ modulo $P$ và $v'$
:::

Hàm `Bounce` làm theo thuật toán với mọi `Curve`, chẳng hạn `Ellipse` và `Stadium`.

```go file=examples/N10/symplectic/symplectic.go region=billiard
x0, y0 := c.Point(t)
P := c.Period()
// side(s) > 0 while c(t+s) lies to the right of the ray, <= 0 after it
side := func(s float64) float64 {
    x, y := c.Point(t + s)
    return ((x-x0)*vy - (y-y0)*vx) / s
}
const scan = 64
lo, hi := 0.0, P
for j := 1; j < scan; j++ {
    if side(P*float64(j)/scan) <= 0 {
        hi = P * float64(j) / scan
        break
    }
    lo = P * float64(j) / scan
}
for i := 0; i < 200; i++ { // bisection down to the last bit
    mid := (lo + hi) / 2
    if mid <= lo || mid >= hi {
        break
    }
    if side(mid) > 0 {
        lo = mid
    } else {
        hi = mid
    }
}
t2 := math.Mod(t+(lo+hi)/2, P)
tx, ty := c.Tangent(t2)
n := math.Hypot(tx, ty)
tx, ty = tx/n, ty/n
d := vx*tx + vy*ty // reflect: keep the tangential part, reverse the normal part
return t2, 2*d*tx - vx, 2*d*ty - vy
```

Với quỹ đạo của @fig:apm-ellipse (a), $J = -0.439989324241$, và qua $1000$ lần nảy nó lệch đi $3.5 \times 10^{-14}$. Khi đó $\lambda = 0.774362$, và mọi dây cung thỏa phép thử tiếp xúc của chứng minh tới sai số $1.7 \times 10^{-13}$. Với (b), $J = -0.681119179680$ lệch đi $1.3 \times 10^{-14}$, và $\lambda = 1.855693$.

## Bàn sân vận động

Biên của bàn sân vận động thuộc lớp $C^1$ nhưng không thuộc lớp $C^2$, và độ cong của nó bằng $0$ trên các đoạn thẳng, nên @def:apm-billiard không bao gồm nó. Dù vậy hàm Bounce vẫn chạy. Bunimovich đã chứng minh rằng ánh xạ bi-a của bàn sân vận động là ergodic đối với độ đo $ds \, dp$ [@bunimovich1979]: hầu hết mọi quỹ đạo trải khắp toàn bộ mặt trụ pha, như trong @fig:apm-stadium. Hai quỹ đạo xuất phát cách nhau $10^{-10}$ tách xa nhau $1.81 \times 10^{-6}$, $0.125$, $1.71$ và $2.82$ sau $10$, $20$, $30$ và $40$ lần nảy. Cuốn sách của Tabachnikov là một tài liệu hướng dẫn về bi-a [@tabachnikov2005].

::: figure fig:apm-stadium {fig=n10-apm-stadium panels=2 width=1.0}
Bàn sân vận động: hai nửa đường tròn bán kính $1$ nối với nhau bởi các đoạn thẳng độ dài $2$. (a) $30$ dây cung đầu tiên của một quỹ đạo từ $s = 0.5$ theo góc $1.0$. (b) Các ô của một lưới $120$ nhân $40$ trên mặt trụ pha mà cùng quỹ đạo đó đi qua trong $20000$ lần nảy: hơn $97$ phần trăm số ô.
:::

::: check chk:apm-billiards
1. Trong bàn tròn, những quỹ đạo nào là tuần hoàn? Những quỹ đạo nào trù mật trên bàn?
2. Tìm $\lambda$ cho một quỹ đạo của elip mà dây cung đầu tiên đi qua một tiêu điểm.
3. Vì sao ánh xạ bi-a không có điểm bất động hút?
:::
