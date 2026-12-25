---
title: "Vectơ Runge-Lenz"
source: content/C8-classical-mechanics/01-newton-two-body/07-nwtn-runge-lenz.md
source_hash: "710d6def"
translator: agent
reviewed_by: ""
---

Trong bài toán Kepler, điểm gần nhất của quỹ đạo giữ nguyên chỗ. Một vectơ chỉ đến nó là một hằng số mới của chuyển động, và nó cho quỹ đạo mà không cần phép tích phân nào [@goldsteinpoolesafko2002, Ch. 3].

## Vectơ và tính không đổi của nó

::: definition def:nwtn-runge-lenz (Vectơ Runge-Lenz)
Với một chuyển động của bài toán Kepler có mômen động lượng $\mathbf{M} = m\,\mathbf{x} \times \mathbf{x}'$, ta định nghĩa **vectơ Runge-Lenz** là
$$ \mathbf{A} = \mathbf{x}' \times \mathbf{M} - k \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} . $$
Nó cũng được gọi là vectơ Laplace-Runge-Lenz, và, khi chia cho $k$, là vectơ tâm sai.
:::

::: lean def:nwtn-runge-lenz
:::

::: theorem thm:nwtn-runge-lenz (Vectơ Runge-Lenz không đổi)
Dọc theo mọi chuyển động của bài toán Kepler:

1. vectơ $\mathbf{A}$ không đổi;
2. $\mathbf{A} \cdot \mathbf{M} = 0$, nên với $\mathbf{M} \ne \mathbf{0}$, vectơ $\mathbf{A}$ nằm trong mặt phẳng của quỹ đạo.
:::

::: proof
Phần 1 là @exr:nwtn-runge-lenz. Với phần 2, $(\mathbf{x}' \times \mathbf{M}) \cdot \mathbf{M} = 0$ theo @prop:cross-orthogonal, và $\mathbf{x} \cdot \mathbf{M} = m\,\mathbf{x} \cdot (\mathbf{x} \times \mathbf{x}') = 0$ vì cùng lý do.
:::

::: lean thm:nwtn-runge-lenz
:::

::: corollary cor:nwtn-orbit-from-a (Quỹ đạo từ vectơ Runge-Lenz)
Cho $M > 0$, và cho $p$ và $e$ như trong @eq:nwtn-p-e. Khi đó:

1. $\mathbf{A} \cdot \mathbf{x} = M^2/m - k\lvert\mathbf{x}\rvert$ dọc theo chuyển động;
2. $\lvert \mathbf{A} \rvert = k e$;
3. nếu $e > 0$, thì $\mathbf{A}$ chỉ từ tâm đến điểm gần nhất của quỹ đạo, và với góc $\theta$ đo từ $\mathbf{A}$, quỹ đạo là $r = p/(1 + e\cos\theta)$.
:::

::: proof
1. Theo @prop:triple-product, $(\mathbf{x}' \times \mathbf{M}) \cdot \mathbf{x} = \mathbf{M} \cdot (\mathbf{x} \times \mathbf{x}') = \mathbf{M} \cdot \mathbf{M}/m$. Ngoài ra $\mathbf{x} \cdot \mathbf{x}/\lvert\mathbf{x}\rvert = \lvert\mathbf{x}\rvert$.

2 và 3. Nếu $\mathbf{A} = \mathbf{0}$, phần 1 cho đường tròn $r = p$, và $e = 0$ theo @thm:nwtn-kepler-orbit. Nếu $\mathbf{A} \ne \mathbf{0}$, gọi $\theta$ là góc từ $\mathbf{A}$ đến $\mathbf{x}$ trong mặt phẳng của quỹ đạo. Phần 1 trở thành $\lvert\mathbf{A}\rvert r\cos\theta = M^2/m - kr$, nên
$$ r = \frac{p}{1 + (\lvert\mathbf{A}\rvert/k)\cos\theta} . $$
Theo @thm:nwtn-kepler-orbit, ta cũng có $r = p/(1 + e\cos(\theta - \theta_0))$. Vậy $e\cos(\theta - \theta_0) = (\lvert\mathbf{A}\rvert/k)\cos\theta$ trên một khoảng các góc. Hai đa thức lượng giác bậc 1 trùng nhau trên một khoảng thì trùng nhau ở mọi nơi, nên $e = \lvert\mathbf{A}\rvert/k$, và $\theta_0 = 0$ vì $e > 0$. Khi đó $r$ nhỏ nhất tại $\theta = 0$, theo hướng của $\mathbf{A}$.
:::

::: lean cor:nwtn-orbit-from-a
:::

Vậy $\lvert\mathbf{A}\rvert^2 = k^2 + 2EM^2/m$ theo @eq:nwtn-p-e, và bảy hằng số $E$, $\mathbf{M}$, $\mathbf{A}$ không độc lập.

::: example ex:nwtn-orbit-from-a (Quỹ đạo xuyên suốt trong hai dòng)
Với quỹ đạo xuyên suốt, $\mathbf{x}_0' \times \mathbf{M} = (0, 1.2, 0) \times (0, 0, 1.2) = (1.44, 0, 0)$, nên $\mathbf{A} = (0.44, 0, 0)$. Khi đó phần 1 của @cor:nwtn-orbit-from-a là $0.44\,r\cos\theta = 1.44 - r$, tức là $r = 1.44/(1 + 0.44\cos\theta)$, với điểm gần nhất trên nửa dương của trục $x$.
:::

@fig:nwtn-runge-lenz vẽ $\mathbf{A}$ tại tám thời điểm trên quỹ đạo xuyên suốt.

::: figure fig:nwtn-runge-lenz {fig=c8-nwtn-runge-lenz width=0.8}
Vectơ Runge-Lenz trên quỹ đạo xuyên suốt, vẽ từ điểm chuyển động tại tám thời điểm cách đều (màu nhấn). Nó luôn là $(0.44, 0)$ và chỉ về phía điểm gần nhất. Tại một điểm, hai số hạng $\mathbf{x}' \times \mathbf{M}$ và $-\mathbf{x}/\lvert\mathbf{x}\rvert$ được vẽ bằng màu xám. Chương trình kiểm tra rằng $\mathbf{A}$ không đổi với sai số $10^{-8}$ dọc theo một lần chạy Runge-Kutta.
:::

## Các yếu tố quỹ đạo từ một trạng thái

Gói Go `kepler` viết trường là $-\mathrm{gm}\,\mathbf{x}/\lvert\mathbf{x}\rvert^3$ trên một đơn vị khối lượng, nên $k = \mathrm{gm} \cdot m$.

::: algorithm alg:nwtn-orbit-elements (Các yếu tố quỹ đạo từ một trạng thái)
1. đầu vào: các hằng số $\mathrm{gm} > 0$ và $m > 0$, một vị trí $\mathbf{x}$ và một vận tốc $\mathbf{v}$ với $\mathbf{x} \times \mathbf{v} \ne \mathbf{0}$
2. đặt $r = \lvert\mathbf{x}\rvert$, $k = \mathrm{gm} \cdot m$ và $E = \frac12 m\lvert\mathbf{v}\rvert^2 - k/r$
3. đặt $\mathbf{M} = m\,\mathbf{x} \times \mathbf{v}$ và $\mathbf{A} = \mathbf{v} \times \mathbf{M} - k\,\mathbf{x}/r$
4. đặt $p = \lvert\mathbf{M}\rvert^2/(mk)$, $e = \lvert\mathbf{A}\rvert/k$ và $r_{\min} = p/(1 + e)$
5. nếu $E < 0$:
6. $\quad$ đặt $a = -k/(2E)$, $T = 2\pi\sqrt{a^3/\mathrm{gm}}$ và $r_{\max} = p/(1 - e)$
7. trả về $E$, $\mathbf{M}$, $\mathbf{A}$, $p$, $e$, $r_{\min}$, và với $E < 0$ thêm $a$, $T$ và $r_{\max}$
:::

Các bước đi theo @thm:nwtn-kepler-orbit, @cor:nwtn-orbit-from-a và @prop:nwtn-third-law. Bước 4 dùng $\lvert\mathbf{A}\rvert/k$, vì gần $e = 0$ căn bậc hai trong @eq:nwtn-p-e mất chữ số. Các dòng này của `OrbitElements` thực hiện các bước 2 đến 6.

```go file=examples/C8/kepler/kepler.go region=elements
r := x.Norm()
var el Elements
el.E = m*v.Dot(v)/2 - gm*m/r
el.M = x.Cross(v).Scale(m)
el.A = v.Cross(el.M).Add(x.Scale(-gm * m / r))
el.P = el.M.Dot(el.M) / (gm * m * m)
el.Ecc = el.A.Norm() / (gm * m)
el.RMin = el.P / (1 + el.Ecc)
if el.E < 0 {
    el.Axis = -gm * m / (2 * el.E)
    el.Period = 2 * math.Pi * math.Sqrt(el.Axis*el.Axis*el.Axis/gm)
    el.RMax = el.P / (1 - el.Ecc)
}
```

Trên quỹ đạo xuyên suốt, chương trình trả về $E = -0.28$, $e = 0.44$, $a = 1.785714$, $T = 14.993321$, $r_{\min} = 1$ và $r_{\max} = 2.571429$. Gói này cũng có bước Runge-Kutta của @alg:foe-rk4, mà @exr:nwtn-compute dùng.

## Định lý Bertrand

Trong một trường xuyên tâm tổng quát, cho một quỹ đạo bị chặn có hai điểm quay lại $r_{\min} < r_{\max}$ như trong @sec:nwtn-central. Khi đó $r$ dao động giữa chúng, và góc tăng một lượng $\Phi$ nào đó trong một lần dao động. Quỹ đạo chỉ đóng khi $\Phi$ là một bội hữu tỉ của $2\pi$. Trong trường của @fig:nwtn-rosette, $\Phi = 2\pi\sqrt{72/67}$ theo @exr:nwtn-rosette, một bội vô tỉ của $2\pi$, nên quỹ đạo không bao giờ đóng.

::: figure fig:nwtn-rosette {fig=c8-nwtn-rosette width=1.0}
(a) Quỹ đạo của một khối lượng đơn vị trong $U = -1/r - 0.05/r^2$ từ $(1, 0)$ với vận tốc $(0, 1.2)$, đến thời điểm $70$. Nó cuộn giữa các đường tròn $r = 1$ và $r = 67/33$, và điểm gần nhất của nó quay đi $0.230229$ trong mỗi vòng, như @exr:nwtn-rosette cho thấy. (b) Quỹ đạo Kepler xuyên suốt từ cùng điểm xuất phát, nó đóng sau một chu kỳ.
:::

Có hai trường làm đóng mọi quỹ đạo bị chặn với $\mathbf{M} \ne \mathbf{0}$: trường Kepler và trường của một lò xo, $U = ar^2$, có các quỹ đạo là các đường elip với tâm tại gốc tọa độ. Bertrand đã chứng minh rằng không có trường nào khác [@bertrand1873].

::: theorem thm:nwtn-bertrand (Định lý Bertrand) {lean="none: sách phát biểu định lý mà không chứng minh, và Mathlib không có nó"}
Cho $U$ là một hàm trơn trên $r > 0$, và giả sử trường xuyên tâm có thế năng $U$ có các quỹ đạo bị chặn với $\mathbf{M} \ne \mathbf{0}$. Nếu tất cả các quỹ đạo này đều đóng, thì, sai khác một hằng số cộng, $U = ar^2$ với $a > 0$ hoặc $U = -k/r$ với $k > 0$.
:::

Đây là **định lý Bertrand**, được phát biểu mà không có chứng minh. @exr:nwtn-bertrand đi theo các gợi ý của [@arnold1989, §8].

::: pitfall pit:nwtn-a-other-fields (Vectơ này chỉ dành cho 1/r)
Vectơ $\mathbf{A}$ chỉ không đổi với thế năng $-k/r$. Trong trường của @fig:nwtn-rosette, nó quay cùng với điểm gần nhất, một góc $0.230229$ trong mỗi vòng.
:::

::: check chk:nwtn-runge-lenz
1. Hãy tính $\mathbf{A}$ cho một khối lượng đơn vị với $k = 1$ tại $(1, 0, 0)$ với vận tốc $(0, 1, 0)$. Quỹ đạo là gì?
2. Hãy tính $\mathbf{A}$ với điểm xuất phát $(1, 0, 0)$ và vận tốc $(0, 1.6, 0)$ với $m = k = 1$, và đọc ra $e$.
3. Với trường $U = r^2$ và $m = 1$, $\mathbf{x}' \times \mathbf{M} - k\mathbf{x}/\lvert\mathbf{x}\rvert$ có không đổi với một $k$ nào đó không?
:::
