---
title: Rẽ nhánh lật
source: content/N10-dynamical-systems/05-bifurcations/05-bif-flip.md
source_hash: "88455ece"
translator: agent
reviewed_by: ""
---

Tại một nhân tử $-1$, điểm bất động không biến mất: $f(x) - x$ có đạo hàm $-2$ tại đó, nên theo định lý hàm ẩn, điểm bất động tiếp tục tồn tại khi $\mu$ thay đổi. Cái thay đổi là bước lặp thứ hai. Điểm bất động là một điểm bất động của $f^2$ với nhân tử $\lambda^2$, nhân tử này đi qua $1$, và một cặp điểm bất động của $f^2$ có thể tách nhánh từ nó. Chúng không bất động dưới $f$, nên chúng tạo thành một chu trình chu kỳ $2$. Mục này chứng minh rằng điều này xảy ra dưới một điều kiện về ba đạo hàm, và áp dụng nó cho ánh xạ logistic.

::: definition def:bif-flip (Rẽ nhánh lật)
Cho $f(x, \mu)$ là một họ ánh xạ có một điểm bất động $p(\mu)$ phụ thuộc liên tục vào $\mu$. Họ có một **rẽ nhánh lật** tại $\mu_0$ nếu $f_{\mu_0}$ có nhân tử $-1$ tại $p(\mu_0)$ và điều sau đây đúng. Ở một phía của $\mu_0$, một chu trình chu kỳ $2$ tồn tại và co về $p(\mu_0)$ khi $\mu \to \mu_0$, và ở phía kia không có chu trình nào như vậy gần $p(\mu_0)$. Nó cũng được gọi là một **rẽ nhánh nhân đôi chu kỳ**.
:::

## Định lý

Dời điểm bất động về $0$, để $f(0, \mu) = 0$ với mọi $\mu$, và đặt $\lambda(\mu) = f_x(0, \mu)$. Hệ số quyết định rẽ nhánh là
$$ c = \frac14 f_{xx}(0, 0)^2 + \frac16 f_{xxx}(0, 0) . $$ {#eq:bif-flip-coefficient}
Nếu $f(x, 0) = -x + ax^2 + bx^3 + O(x^4)$ thì $c = a^2 + b$, hệ số của dạng chuẩn @eq:bif-flip-normal. Hợp thành lại,
$$ f(f(x, 0), 0) = x - 2(a^2 + b) x^3 + O(x^4) = x - 2c x^3 + O(x^4) , $$ {#eq:bif-flip-second}
vì $f(y) = -y + ay^2 + by^3 + \cdots$ với $y = -x + ax^2 + bx^3 + \cdots$ cho $x - ax^2 - bx^3$ từ $-y$, rồi $ax^2 - 2a^2 x^3$ từ $ay^2$ và $-bx^3$ từ $by^3$.

::: theorem thm:bif-flip (Rẽ nhánh lật)
Cho $f(x, \mu)$ là một họ $C^4$ các ánh xạ của $\mathbb{R}$ với $f(0, \mu) = 0$ với mọi $\mu$. Giả sử $\lambda(\mu) = f_x(0, \mu)$ có $\lambda(0) = -1$ và $\lambda'(0) \ne 0$, và $c \ne 0$ trong @eq:bif-flip-coefficient. Khi đó có $\varepsilon > 0$ và $\mu_0 > 0$ sao cho với $0 < |\mu| < \mu_0$, điểm $0$ là điểm bất động duy nhất của $f_\mu$ trong $(-\varepsilon, \varepsilon)$, và:

1. nếu $\lambda'(0)\mu/c < 0$ thì $f_\mu$ có đúng một chu trình chu kỳ $2$ trong $(-\varepsilon, \varepsilon)$. Các điểm $x_1 < 0 < x_2$ của nó thỏa $x_i^2 = -\lambda'(0)\mu/c \, (1 + o(1))$, và nhân tử của nó là
$$ (f_\mu^2)'(x_i) = 1 - 4c x_i^2 (1 + o(1)) = 1 + 4\lambda'(0)\mu \, (1 + o(1)) , $$ {#eq:bif-flip-multiplier}
nên chu trình hút nếu $c > 0$ và đẩy nếu $c < 0$;
2. nếu $\lambda'(0)\mu/c > 0$ thì $f_\mu$ không có chu trình chu kỳ $2$ nào trong $(-\varepsilon, \varepsilon)$.
:::

::: proof
Vì $f_x(0, 0) = -1$, với $(x, \mu)$ gần $(0, 0)$ ta có $f(x, \mu) - x = x \int_0^1 (f_x(sx, \mu) - 1) \, ds$, và tích phân gần $-2$. Vậy $0$ là điểm bất động duy nhất gần $0$. Đặt $f^2(x, \mu) = f(f(x, \mu), \mu)$, một hàm $C^4$ với $f^2(0, \mu) = 0$, và đặt
$$ G(x, \mu) = \frac{f^2(x, \mu) - x}{x} = \int_0^1 \big( f^2_x(sx, \mu) - 1 \big) \, ds , $$
hàm này là $C^3$. Với $x \ne 0$ gần $0$, $G(x, \mu) = 0$ khi và chỉ khi $x$ là một điểm bất động của $f_\mu^2$ mà $f_\mu$ không giữ cố định, tức là một điểm của một chu trình chu kỳ $2$. Theo quy tắc dây chuyền $f^2_x(0, \mu) = \lambda(\mu)^2$, nên
$$ G(0, \mu) = \lambda(\mu)^2 - 1 , \qquad G_\mu(0, 0) = 2\lambda(0)\lambda'(0) = -2\lambda'(0) \ne 0 . $$
Theo @eq:bif-flip-second, $G(x, 0) = -2cx^2 + O(x^3)$, nên $G_x(0, 0) = 0$ và $G_{xx}(0, 0) = -4c$.

Theo @thm:bder-implicit-function, các không điểm của $G$ gần $(0, 0)$ tạo thành một đường cong $C^3$ $\mu = m(x)$ với $m(0) = 0$. Như trong chứng minh của @thm:bif-hopf, $m'(0) = 0$ và $m''(0) = -G_{xx}/G_\mu = -2c/\lambda'(0)$, nên
$$ m(x) = kx^2 + O(x^3) , \qquad k = -\frac{c}{\lambda'(0)} . $$
Trên mỗi khoảng $(-\delta, 0)$ và $(0, \delta)$, hàm $m$ đơn điệu ngặt, với các giá trị cùng dấu với $k$. Với $\mu$ có dấu ngược lại, $G(\cdot, \mu)$ không có không điểm $x \ne 0$ nào gần $0$, đó là 2. Với $\mu$ nhỏ cùng dấu với $k$, có đúng một không điểm $x_1 \in (-\delta, 0)$ và đúng một $x_2 \in (0, \delta)$, với $x_i^2 = (\mu/k)(1 + o(1))$. Một chu trình chu kỳ $2$ gần $0$ có hai điểm phân biệt, cả hai đều là không điểm của $G$, và $f_\mu$ ánh xạ mỗi điểm sang phía bên kia của $0$, vì $f(x, \mu) = -x(1 + o(1))$. Vậy $\{ x_1, x_2 \}$ là chu trình duy nhất. Điều này chứng minh 1, trừ phần về nhân tử.

Tại một không điểm của $G$, $f^2_x = 1 + G + xG_x = 1 + xG_x$. Lấy đạo hàm $G(x, m(x)) = 0$ cho $G_x = -G_\mu \, m'(x) = -(-2\lambda'(0) + o(1))(2kx + O(x^2)) = -4cx(1 + o(1))$. Vậy $f^2_x(x_i, \mu) = 1 - 4cx_i^2(1 + o(1))$, và nhân tử như nhau tại cả hai điểm của chu trình (@prop:orb-cycle-derivative). Thay $x_i^2 = -\lambda'(0)\mu/c \, (1 + o(1))$ cho dạng thứ hai của @eq:bif-flip-multiplier.
:::

Điểm bất động $0$ có nhân tử $\lambda(\mu) = -1 + \lambda'(0)\mu + o(\mu)$, nên nó đẩy khi $\lambda'(0)\mu < 0$ và hút khi $\lambda'(0)\mu > 0$. Nếu $c > 0$, chu trình tồn tại ở phía mà $0$ đẩy, và nó hút: rẽ nhánh lật là trên tới hạn, và một điểm bất động hút trao tính ổn định của nó cho một chu trình hút có chu kỳ gấp đôi. Nếu $c < 0$, một chu trình đẩy bao quanh điểm bất động hút và co lại về nó: rẽ nhánh lật là dưới tới hạn.

## Ánh xạ logistic

::: proposition prop:bif-logistic-flip (Rẽ nhánh lật đầu tiên của ánh xạ logistic)
Họ logistic $f_\mu(x) = \mu x(1 - x)$ có một rẽ nhánh lật trên tới hạn tại $\mu = 3$, tại điểm bất động $p_3 = \frac23$. Với $\mu$ hơi lớn hơn $3$, chu trình chu kỳ $2$ mới hút, các điểm của nó nằm ở khoảng cách $\frac13\sqrt{\mu - 3} \, (1 + o(1))$ tới điểm bất động $p_\mu = 1 - 1/\mu$, và nhân tử của nó là $1 - 4(\mu - 3)(1 + o(1))$.
:::

::: proof
Đặt $x = p_\mu + y$ và $\nu = \mu - 3$. Vì $\mu p_\mu(1 - p_\mu) = p_\mu$ và $\mu(1 - 2p_\mu) = 2 - \mu$,
$$ g(y, \nu) = f_\mu(p_\mu + y) - p_\mu = (2 - \mu) y - \mu y^2 = -(1 + \nu) y - (3 + \nu) y^2 . $$
Vậy $g(0, \nu) = 0$, $\lambda(\nu) = -1 - \nu$ với $\lambda'(0) = -1$, $g_{yy}(0, 0) = -6$ và $g_{yyy} = 0$. Do đó $c = \frac14 \cdot 36 = 9 > 0$, và @thm:bif-flip áp dụng được. Vì $\lambda'(0)\nu/c = -\nu/9$, chu trình tồn tại với $\nu > 0$, với $y_i^2 = \frac{\nu}{9}(1 + o(1))$, và nhân tử của nó là $1 + 4\lambda'(0)\nu(1 + o(1)) = 1 - 4\nu(1 + o(1))$.
:::

Với ánh xạ logistic, mọi thứ đều tường minh. Trong @ex:orb-logistic-two-cycle, chu trình là
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
các điểm của nó nằm ở khoảng cách $\sqrt{(\mu + 1)(\mu - 3)}/(2\mu)$ tới trung điểm $(\mu + 1)/(2\mu)$ của chúng. Trung điểm nằm ở khoảng cách $\nu/(2\mu)$ tới $p_\mu$, nên khoảng cách từ các điểm tới $p_\mu$ là $\frac13 \sqrt\nu \, (1 + O(\sqrt\nu))$. Chu trình có nhân tử $4 + 2\mu - \mu^2 = 1 - 4\nu - \nu^2$. Định lý cho đúng các số hạng đầu. Nhân tử chính xác đạt $-1$ tại $\mu = 1 + \sqrt6$, nơi chính chu trình có một rẽ nhánh lật. Chương 7 đi theo dãy thác các rẽ nhánh lật tiếp tục từ đó. @fig:bif-flip vẽ bước lặp thứ hai khi rẽ nhánh lật đầu tiên xảy ra.

::: figure fig:bif-flip {fig=n10-bif-flip panels=3 width=1.0}
Bước lặp thứ hai $f_\mu^2$ của ánh xạ logistic (màu nhấn) và đường chéo, gần điểm bất động $p_\mu$. (a) $\mu = 2.9$: đồ thị cắt đường chéo một lần, tại $p_\mu = 0.6552$, với độ dốc $(2 - \mu)^2 = 0.81$. (b) $\mu = 3$: nó chạm đường chéo tại $p_3 = \frac23$ với độ dốc $1$, và cắt đường chéo tại đó vì số hạng bậc ba. (c) $\mu = 3.2$: độ dốc tại $p_\mu = 0.6875$ là $1.44$, và hai giao điểm mới tại $0.5130$ và $0.7995$ tạo thành chu trình $2$ điểm hút.
:::

Cùng định lý đó áp dụng cho các quỹ đạo tuần hoàn của các dòng thông qua một ánh xạ Poincaré. Khi một nhân tử của một quỹ đạo tuần hoàn trong $\mathbb{R}^3$ đi qua $-1$, một quỹ đạo tuần hoàn mới xuất hiện, khép lại sau khi đi hai vòng, với chu kỳ khoảng gấp đôi. Trong mặt phẳng, điều này không thể xảy ra, vì ánh xạ Poincaré của một quỹ đạo tuần hoàn phẳng là tăng, nên nhân tử của nó dương.

## Đi theo một nhánh

Để tìm các rẽ nhánh của một họ cho trước, ta đi theo một nhánh các điểm bất động bằng số và theo dõi các nhân tử. Viết $F(x, \mu) = f(x, \mu) - x$ với một ánh xạ của $\mathbb{R}^n$, hoặc $F = V$ với một trường vectơ; nhánh là một đường cong trong $\mathbb{R}^{n+1}$ trên đó $F = 0$. Bước theo $\mu$ rồi giải theo $x$ bằng phương pháp Newton sẽ thất bại tại một điểm gấp, nơi nhánh quay ngược lại theo $\mu$ và $D_x F$ suy biến. Thay vào đó, phép tiếp nối giả độ dài cung bước dọc theo đường cong. Tại một điểm $u = (x, \mu)$ của nhánh mà $DF(u)$ có hạng $n$, vectơ tiếp xúc đơn vị $t$ sinh ra hạt nhân của $DF(u)$. Khi đó ma trận $(n + 1) \times (n + 1)$ có các hàng của $DF(u)$ và hàng $t$ là khả nghịch, kể cả tại một điểm gấp. Điểm tiếp theo được tìm bằng phương pháp Newton cho $F(v) = 0$, $t \cdot (v - u - st) = 0$, với một bước $s$ dọc theo đường cong. Tại một điểm gấp, thành phần $\mu$ của $t$ đổi dấu. Với một ánh xạ, $\det(D_x f + I) = \prod_i (\lambda_i + 1)$ đổi dấu ở nơi một nhân tử thực $\lambda_i$ đi qua $-1$; một cặp phức đóng góp $|\lambda + 1|^2 > 0$.

::: algorithm alg:bif-continuation (Phép tiếp nối giả độ dài cung)
1. đầu vào: $F \colon \mathbb{R}^{n+1} \to \mathbb{R}^n$, một điểm $(x_0, \mu_0)$ gần nhánh, một bước $s > 0$, số bước, và $F = f - x$ với một ánh xạ $f$ hay không
2. hiệu chỉnh $(x_0, \mu_0)$ bằng phương pháp Newton với $\mu$ cố định, và tìm vectơ tiếp xúc đơn vị $t$ từ $DF(u) \, t = 0$, $e_{n+1} \cdot t = 1$
3. lặp lại: dự đoán $p = u + st$; hiệu chỉnh $p$ thành $v$ bằng phương pháp Newton cho $F(v) = 0$, $t \cdot (v - p) = 0$; tìm vectơ tiếp xúc mới $w$ từ $DF(v) \, w = 0$, $t \cdot w = 1$, và chuẩn hóa nó
4. nếu các thành phần $\mu$ của $t$ và $w$ trái dấu, có một điểm gấp nằm giữa $u$ và $v$. Với một ánh xạ, nếu $\det(D_x F + 2I)$ trái dấu tại $u$ và $v$, có một điểm lật nằm giữa chúng; định vị mỗi điểm bằng phép chia đôi theo bước $s$
5. chuyển sang $(v, w)$, và cuối cùng trả về các điểm cùng các điểm gấp và các điểm lật đã tìm được
:::

```go file=examples/N10/continuation/continuation.go region=continuation
step := func(u, t []float64, s float64) ([]float64, []float64, error) {
    p := make([]float64, n+1)
    for k := range p {
        p[k] = u[k] + s*t[k]
    }
    v, err := correct(F, p, t)
    if err != nil {
        return nil, nil, err
    }
    w, err := tangent(F, v, t)
    return v, w, err
}
for i := 0; i < steps; i++ {
    v, w, err := step(u, t, ds)
    if err != nil {
        return pts, evs, err
    }
    // a fold: the mu-component of the tangent changes sign
    if t[n]*w[n] < 0 {
        e, err := locate(step, u, t, ds, func(_, w []float64) float64 { return w[n] })
        if err == nil {
            evs = append(evs, Event{"fold", e})
        }
    }
    // a flip: det(D_x f + I) changes sign
    if isMap && flipTest(F, u)*flipTest(F, v) < 0 {
        e, err := locate(step, u, t, ds, func(v, _ []float64) float64 { return flipTest(F, v) })
        if err == nil {
            evs = append(evs, Event{"flip", e})
        }
    }
    u, t = v, w
    pts = append(pts, Point{X: append([]float64{}, u[:n]...), Mu: u[n]})
}
```

Điều kiện $t \cdot w = 1$ giữ hướng di chuyển. Các kiểm thử của chương trình chạy nó trên bốn họ. Với $x' = \mu - x^2$, nó tìm ra điểm gấp tại $\mu = 0$. Với $x' = \mu + x - x^3$, nó tìm ra các điểm gấp tại $\mu = \pm 2/(3\sqrt3) = \pm 0.3849$, nơi nhánh quay ngược lại hai lần: hiện tượng trễ của @eq:foe-hysteresis. Với ánh xạ logistic, nó tìm ra điểm lật tại $\mu = 3$, $x = \frac23$. Với ánh xạ Hénon $(x, y) \mapsto (1 - ax^2 + y, \, bx)$ với $b = 0.3$, nó tìm ra điểm lật tại $a = \frac34 (1 - b)^2 = 0.3675$ (@exr:bif-henon-flip).

::: check chk:bif-flip
1. Tính $c$ trong @eq:bif-flip-coefficient với $f(x, \mu) = -(1 + \mu)x + x^2$, và quyết định ở phía nào của $\mu = 0$ thì chu trình chu kỳ $2$ tồn tại, và nó có hút hay không.
2. Vì sao một điểm bất động của một ánh xạ tăng của $\mathbb{R}$ không thể có rẽ nhánh lật?
3. Tại $\mu = 3.2$, ánh xạ logistic có chu trình $\{ 0.5130, 0.7995 \}$. Tính nhân tử của nó từ @ex:orb-logistic-two-cycle, và so sánh với $1 - 4(\mu - 3)$.
:::
