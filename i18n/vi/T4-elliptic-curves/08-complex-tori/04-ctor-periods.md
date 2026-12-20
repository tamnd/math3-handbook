---
title: "Các chu kỳ"
source: content/T4-elliptic-curves/08-complex-tori/04-ctor-periods.md
source_hash: "664f342c"
translator: agent
reviewed_by: ""
---

@thm:ctor-j-agree cho mọi đường cong một dàn nhưng không cho cách nào để tìm nó. Mục này tìm dàn ấy bằng các tích phân trên đường cong và AGM.

## Vi phân bất biến

Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với một phương trình Weierstrass. *Vi phân bất biến* của nó là
$$ \omega = \frac{dx}{2y + a_1x + a_3} . $$ {#eq:ctor-omega}
Trong các tọa độ của @eq:ctor-to-lattice, $\omega = dX/Y$, tức là $dx/y$ trên dạng dàn. Với $X = \wp(z)$ và $Y = \wp'(z)$ ta có $dX = Y\,dz$, nên
$$ \omega = dz . $$ {#eq:ctor-omega-dz}
Các phép tịnh tiến giữ nguyên $dz$, nên $\omega$ không đổi dưới $P \mapsto P + Q$. Cho $E^\circ$ là $E(\mathbb{C})$ bỏ đi $O$ và ba điểm cấp 2.

::: definition def:ctor-periods (Các chu kỳ của một đường cong eliptic)
Cho $E$ là một đường cong eliptic trên $\mathbb{C}$. **Các chu kỳ của một đường cong eliptic** $E$ là các tích phân $\int_\gamma \omega$ dọc theo các đường đóng $\gamma$ trong $E^\circ$. Ta viết $\Lambda_E$ cho tập các chu kỳ.
:::

Các chu kỳ tạo thành dàn: $\Lambda_E = \Lambda$. Trên $U = \mathbb{C} \setminus \tfrac12\Lambda$, $\wp' \neq 0$, nên $\psi \colon U \to E^\circ$ có các nghịch đảo chỉnh hình địa phương, hai nghịch đảo bất kỳ sai khác nhau một phần tử của $\Lambda$. Vậy một đường $\gamma$ trong $E^\circ$ nâng lên thành một đường $z(t)$ trong $U$, và @eq:ctor-omega-dz cho $\int_\gamma \omega = z(1) - z(0)$. Với $\gamma$ đóng, giá trị này nằm trong $\Lambda$. Ngược lại, với $\lambda \in \Lambda$, đoạn thẳng từ $z_0$ đến $z_0 + \lambda$ tránh $\tfrac12\Lambda$ với hầu hết các $z_0$, và ảnh của nó là một đường đóng có tích phân $\lambda$. @fig:ctor-loops cho thấy hai vòng ứng với $\omega_1$ và $\omega_2$.

::: figure fig:ctor-loops {fig=t4-ctor-loops width=0.95}
Trái: hình chữ nhật chu kỳ của $y^2 + y = x^3 - x$ với vòng $\alpha$ dọc theo trục thực và vòng $\beta$ dọc theo đường thẳng đứng qua $\omega_1/2$. Giữa: các vòng trên xuyến, cắt nhau một lần. Phải: theo tọa độ $X$, $\alpha$ chạy trên $[e_1, \infty)$ hai lần và $\beta$ chạy trên $[e_2, e_1]$ hai lần. Khi được đẩy lệch khỏi các nửa chu kỳ một chút, chúng là các vòng trong $E^\circ$. Các tích phân của $dX/Y$ dọc theo chúng là $\omega_1 \approx 2.9935$ và $\omega_2 \approx 2.4514i$.
:::

Phép nâng cũng nghịch đảo $\psi$: tích phân của $\omega$ từ $O$ đến $P = \psi(z)$ là $z$, sai khác một chu kỳ. Ánh xạ $\psi^{-1} \colon E(\mathbb{C}) \to \mathbb{C}/\Lambda_E$ là **ánh xạ Abel-Jacobi** của $E$. Trên các điểm thực, nó là *lôgarit eliptic* của @sec:ctor-real.

## Chu kỳ thực

Bây giờ cho các $a_i$ là thực, sao cho $f(X) = 4X^3 - g_2X - g_3$ là thực. Nếu $\Delta > 0$, $f$ có các nghiệm $e_1 > e_2 > e_3$, và các điểm thực có $X \geq e_1$, nhánh chứa $O$, hoặc $e_3 \leq X \leq e_2$, ô van. Nếu $\Delta < 0$, $f$ có một nghiệm thực $e_1$ và hai nghiệm liên hợp $e_2$, $e_3$, và các điểm thực có $X \geq e_1$. Đây là @prop:glaw-real-components trong các tọa độ $X$, $Y$.

::: definition def:ctor-real-period (Chu kỳ thực)
Cho $E$ là một đường cong eliptic trên $\mathbb{R}$. **Chu kỳ thực** của nó là
$$ \Omega_E = \int_{E(\mathbb{R})} |\omega| = 2\int_{e_1}^{\infty}\frac{dX}{\sqrt{f(X)}} + \begin{cases} 2\displaystyle\int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} , & \Delta > 0 , \\ 0 , & \Delta < 0 . \end{cases} $$
:::

Hệ số 2 đếm hai dấu của $Y$. Các tích phân eliptic này (@def:ell-elliptic-integral) hội tụ, vì $f$ có các nghiệm đơn.

::: proposition prop:ctor-agm-period (Chu kỳ thực bằng AGM)
Cho $E$ là một đường cong eliptic trên $\mathbb{R}$, với các nghiệm của $f$ được đặt tên như trên.

1. Nếu $\Delta > 0$ thì $\Omega_E = 2\pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$, và nhánh và ô van mỗi phần cho một nửa.
2. Nếu $\Delta < 0$, đặt $\beta = \sqrt{3e_1^2 - g_2/4}$. Khi đó $\Omega_E = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + 3e_1})$.
:::

::: proof
1. Trên nhánh, đặt $X = e_1 + s^2$. Khi đó $dX/\sqrt{f(X)} = ds/\sqrt{(s^2 + e_1 - e_2)(s^2 + e_1 - e_3)}$, và dạng thứ hai của @eq:ell-agm-period cho $\pi/(2M)$. Trên ô van, đặt $X = e_3 + (e_2 - e_3)\sin^2\theta$. Khi đó $e_1 - X = (e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta$, và
$$ \int_{e_3}^{e_2}\frac{dX}{\sqrt{f(X)}} = \int_0^{\pi/2}\frac{d\theta}{\sqrt{(e_1 - e_3)\cos^2\theta + (e_1 - e_2)\sin^2\theta}} , $$
và theo dạng thứ nhất của @eq:ell-agm-period, đây là cùng một số.

2. Với $X = e_1 + s$ ta có $f = 4s(s^2 + 3e_1s + \beta^2)$, trong đó $\beta^2 = (e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$. Vậy $\Omega_E = I(3e_1)$, trong đó
$$ I(c) = \int_0^\infty \frac{ds}{\sqrt{s(s^2 + cs + \beta^2)}} \quad (|c| < 2\beta) . $$
Đặt $s = \beta u^2$ và $k = c/\beta$. Khi đó $I(c) = (2/\sqrt\beta)\int_0^\infty du/\sqrt{u^4 + ku^2 + 1}$. Hàm dưới dấu tích phân không đổi dưới $u \mapsto 1/u$, nên ta có thể lấy gấp đôi tích phân trên $[1, \infty)$. Ở đó $v = u - 1/u$ cho $dv = (1 + u^{-2})\,du$ và $u^4 + ku^2 + 1 = u^2(v^2 + 2 + k)$, nên
$$ \int_0^\infty \frac{du}{\sqrt{u^4 + ku^2 + 1}} = 2\int_0^\infty \frac{dv}{\sqrt{(v^2 + 4)(v^2 + 2 + k)}} = \frac{\pi}{M(2, \sqrt{2 + k})} . $$
Vì $M(ta, tb) = tM(a, b)$, $I(c) = 2\pi/M(2\sqrt\beta, \sqrt{2\beta + c})$. Cuối cùng $|3e_1| < 2\beta$: với $w = e_1 - e_2$ ta có $\operatorname{Re}w = 3e_1/2$, vì $e_2 + e_3 = -e_1$, và $|w| = \beta$ với $w \notin \mathbb{R}$.
:::

Với $y^2 + y = x^3 - x$, $\Delta = 37 > 0$, và với các nghiệm của @sec:ctor-torsion, AGM bắt đầu từ $a_0 = \sqrt{e_1 - e_3}$ và $b_0 = \sqrt{e_1 - e_2}$:

| $n$ | $a_n$ | $b_n$ |
| --- | --- | --- |
| 0 | 1.394534082398882 | 0.753638506764270 |
| 1 | 1.074086294581576 | 1.025170514349186 |
| 2 | 1.049628404465381 | 1.049343413316920 |
| 3 | 1.049485908891151 | 1.049485899217372 |
| 4 | 1.049485904054261 | 1.049485904054261 |

Hiệu $a_n - b_n$ xấp xỉ $0.64$, $0.049$, $2.8 \cdot 10^{-4}$, $9.7 \cdot 10^{-9}$ và $1.1 \cdot 10^{-17}$, nên số chữ số đúng tăng gấp đôi sau mỗi bước (@fig:ctor-agm). Do đó $M = 1.0494859040542612783\ldots$ và $\Omega_E = 2\pi/M = 5.9869172924639192597\ldots$. LMFDB ghi $5.98691729\ldots$ cho đường cong 37.a1, và các bảng của Cremona dùng cùng AGM này [@cremona1997].

::: figure fig:ctor-agm {fig=t4-ctor-agm width=0.9}
AGM cho chu kỳ thực của $y^2 + y = x^3 - x$. Trái: $a_n$ (giảm) và $b_n$ (tăng) với $n = 0, \dots, 4$, gặp nhau tại $M \approx 1.0495$. Phải: hiệu $a_n - b_n$ trên thang lôgarit, từ $0.64$ đến $1.1 \cdot 10^{-17}$.
:::

## Các chu kỳ bằng AGM

Cũng các trung bình ấy cho một cơ sở của $\Lambda_E$. @sec:ctor-real chứng minh rằng dàn là dàn chữ nhật khi $\Delta > 0$ và là dàn hình thoi khi $\Delta < 0$, và chứng minh các bước 3 và 6.

::: algorithm alg:ctor-periods (Các chu kỳ bằng AGM)
Đầu vào: một phương trình Weierstrass trên $\mathbb{R}$ với $\Delta \neq 0$.
1. $g_2, g_3, \Delta \gets$ @alg:ctor-invariants; $e_1, e_2, e_3 \gets$ các nghiệm của $4X^3 - g_2X - g_3$
2. nếu $\Delta > 0$, với $e_1 > e_2 > e_3$:
3. | $\omega_1 \gets \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$; $\omega_2 \gets i\pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$
4. | trả về $\omega_1$, $\omega_2$ và $\Omega_E = 2\omega_1$
5. nếu $\Delta < 0$, với $e_1$ thực: $\beta \gets \sqrt{3e_1^2 - g_2/4}$
6. | $\omega_1 \gets 2\pi/M(2\sqrt\beta, \sqrt{2\beta + 3e_1})$; $\omega_2 \gets \omega_1/2 + i\pi/M(2\sqrt\beta, \sqrt{2\beta - 3e_1})$
7. | trả về $\omega_1$, $\omega_2$ và $\Omega_E = \omega_1$
:::

Gói tìm các nghiệm bằng công thức Cardano, làm chính xác chúng bằng phương pháp Newton, và gọi AGM của N5. `RealPeriod` nhân $\omega_1$ với số thành phần thực.

```go file=examples/T4/torus/periods.go region=periods
// Periods returns a basis (w1, w2) of the lattice of c, with w1 > 0 the
// least positive real period. If disc > 0 the lattice is rectangular and
// w2 is purely imaginary. If disc < 0 it is rhombic, with Re w2 = w1/2.
func (c Curve) Periods() (w1, w2 complex128, err error) {
    g2, g3, disc := c.Invariants()
    if disc == 0 {
        return 0, 0, ErrSingular
    }
    e := roots(g2, g3, disc)
    if disc > 0 {
        e1, e2, e3 := e[0], e[1], e[2]
        m1, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
        m2, _ := elliptic.AGM(math.Sqrt(e1-e3), math.Sqrt(e2-e3))
        return complex(math.Pi/m1, 0), complex(0, math.Pi/m2), nil
    }
    e1 := e[0]
    beta := math.Sqrt(3*e1*e1 - g2/4) // sqrt((e1 - e2)(e1 - e3))
    m1, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta+3*e1))
    m2, _ := elliptic.AGM(2*math.Sqrt(beta), math.Sqrt(2*beta-3*e1))
    p := 2 * math.Pi / m1
    return complex(p, 0), complex(p/2, math.Pi/m2), nil
}

```

Phép thử `TestRealPeriod37a` kiểm tra $\Omega_E$ đến 13 chữ số. `PeriodsBig` lặp lại thuật toán với `big.Float`, và `TestPeriodsBig` kiểm tra $\Omega_E = 2\omega_1 = 5.9869172924639192597\ldots$ và $\omega_2 = 2.4513893819867900609\ldots\,i$ đến 20 chữ số. Với $y^2 = x^3 - 2$, có $\Delta = -1728$, nó cho $\omega_1 = \Omega_E \approx 2.163682$ và $\omega_2 \approx 1.081841 + 1.873803\,i$.

::: check chk:ctor-periods
1. Vi phân bất biến của $y^2 + y = x^3 - x$ là gì, và trong các tọa độ $X$, $Y$ của @eq:ctor-37a nó là gì?
2. Một đường cong trên $\mathbb{R}$ có $\Delta > 0$. Nhánh của nó đóng góp $3.1$ vào $\Omega_E$. Ô van đóng góp bao nhiêu?
3. Hãy kiểm tra rằng AGM của $\sqrt2$ và $1$ cho chu kỳ thực $2\varpi \approx 5.244115$ của $y^2 = x^3 - x$, với các nghiệm $1, 0, -1$.
:::
