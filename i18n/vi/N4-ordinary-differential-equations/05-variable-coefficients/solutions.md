---
title: Lời giải
source: content/N4-ordinary-differential-equations/05-variable-coefficients/solutions.md
source_hash: "a7800224"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lvar-global
1. Ở dạng $y'' + \frac1t y' + y = 0$, hệ số $\frac1t$ liên tục trên $(-\infty, 0)$ và trên $(0, \infty)$. Định lý áp dụng được trên mỗi khoảng này, và trên mọi khoảng nằm trong một trong hai khoảng đó.
2. Hàm $x^2$ không có dạng $a(t) x + b(t)$. Chứng minh cần chặn $\lVert A(t)\mathbf{x} + \mathbf{b}(t) \rVert \le \lVert A(t) \rVert \lVert \mathbf{x} \rVert + \lVert \mathbf{b}(t) \rVert$, vốn tăng nhiều nhất là tuyến tính theo $\mathbf{x}$, còn $x^2$ tăng nhanh hơn. Thực vậy, $x = 1/(1 - t)$ bùng nổ tại $t = 1$.
3. Ở đây $\lVert A(t) \rVert = |\sin t| \le 1$ và $\mathbf{b} = 0$, nên $|x(t)| \le \exp \big| \int_0^t |\sin s| \, ds \big| \le e^{|t|}$. Nghiệm chính xác là $x = e^{1 - \cos t} \le e^2$, bị chặn.
:::

::: answer chk:lvar-solution-space
1. $A\mathbf{x}_1 = (e^t, 0) = \mathbf{x}_1'$ và $A\mathbf{x}_2 = (t e^t + e^t, e^t) = \mathbf{x}_2'$. Định thức của $X(t) = \begin{bmatrix} e^t & t e^t \\ 0 & e^t \end{bmatrix}$ là $e^{2t} \ne 0$. Vì $X(0) = I$ nên $\Phi(t, 0) = X(t)$.
2. Có với cặp thứ nhất: $X(t) = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}$ khả nghịch, và nó là nghiệm của $X' = AX$ với $A = X' X^{-1} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Không với cặp thứ hai: các giá trị phụ thuộc tuyến tính tại mọi $t$, nhưng các hàm thì độc lập, và theo @thm:lvar-dimension điều này không thể xảy ra với các nghiệm của cùng một hệ.
3. $\Phi(t, s) = \Phi(t, 0) \Phi(s, 0)^{-1}$, theo phần 1 của @prop:lvar-principal với $X = \Phi(\cdot, 0)$.
:::

::: answer chk:lvar-wronskian
1. Ma trận $\begin{bmatrix} 1 & t & t^2 \\ 0 & 1 & 2t \\ 0 & 0 & 2 \end{bmatrix}$ là ma trận tam giác, nên $W = 2$.
2. Theo @eq:lvar-abel-two với $p = \frac1t$, $W(t) = 2 \exp\big( -\int_1^t \frac{dr}{r} \big) = \frac2t$.
3. Không. $W(\sin t, t \sin t) = \sin t (\sin t + t \cos t) - \cos t \cdot t \sin t = \sin^2 t$. Nó bằng $0$ tại $t = 0$ nhưng không phải ở mọi nơi, điều mà @prop:lvar-wronskian-zero loại trừ với hai nghiệm.
:::

::: answer chk:lvar-variation
1. Với $y_1 = 1$, $y_2 = t$ và $W = 1$, ta được $G(t, s) = t - s$ và $y = \int_0^t (t - s) g(s) \, ds$. Lấy tích phân hai lần cho $\int_0^t \int_0^r g(s) \, ds \, dr$, và đổi thứ tự lấy tích phân biến nó thành cùng công thức đó.
2. $W(y_1 + y_2, y_2) = W(y_1, y_2) + W(y_2, y_2) = W(y_1, y_2)$, và tử số là $(y_1 + y_2)(s) y_2(t) - (y_1 + y_2)(t) y_2(s) = y_1(s) y_2(t) - y_1(t) y_2(s)$.
3. Với $y_1 = \cosh t$, $y_2 = \sinh t$ và $W = 1$, $G(t, s) = \cosh s \sinh t - \cosh t \sinh s = \sinh(t - s)$, nên $y(t) = \int_0^t \sinh(t - s) \, g(s) \, ds$.
:::

::: answer chk:lvar-second-order
1. @eq:lvar-indicial là $r^2 + 2r + 1 = 0$, với nghiệm kép $-1$. Một hệ nghiệm cơ bản là $\frac1t$, $\frac{\ln t}{t}$.
2. Ở đây $p = -2$, $w = e^{2t}$ và $y_1^2 = e^{2t}$, nên $y_2 = e^t \int_0^t 1 \, ds = t e^t$.
3. Đa thức chỉ số phải là $(r - 2)(r - 3) = r^2 - 5r + 6 = r(r - 1) + ar + b$. Vậy $a = -4$ và $b = 6$: chỉ có $t^2 y'' - 4t y' + 6y = 0$.
:::

::: answer chk:lvar-floquet
1. Với $n = 1$, $M = \Phi(2\pi) = \exp \int_0^{2\pi} (1 + \cos t) \, dt = e^{2\pi} \approx 535.5$. Đây là nhân tử duy nhất, và số mũ là $1$, sai khác các bội của $i$.
2. Không: nhân tử $3$ cho một nghiệm với $\lVert \mathbf{x}(kT) \rVert = 3^k \lVert \mathbf{x}(0) \rVert$. Có: nghiệm Floquet của @prop:lvar-floquet-solution ứng với nhân tử $\frac12$ là $e^{\mu t}\mathbf{p}(t)$ với $\operatorname{Re} \mu = -\frac{\ln 2}{T} < 0$, nên nó dần tới $\mathbf{0}$.
3. Với thời điểm bắt đầu $s$, ma trận đơn đạo là $\Phi(s, 0) M \Phi(s, 0)^{-1}$, và các ma trận đồng dạng có cùng vết.
:::

::: answer chk:lvar-hill
1. Với $\omega = 2$ và $T = \pi$, $\Delta = 2\cos 2\pi = 2$. Ở đây $M = I$, và mọi nghiệm $c_1 \cos 2t + c_2 \sin 2t$ có chu kỳ $\pi$.
2. $\rho^2 - 3\rho + 1 = 0$ cho $\rho = \frac{3 \pm \sqrt5}{2}$, tức là $2.618$ và $0.382$. Phần thực của các số mũ là $\pm \frac1T \ln 2.618 = \pm \frac{0.962}{T}$.
3. Tích của chúng là $\det M = 1$, theo @eq:lvar-det-m với $\operatorname{tr} A = 0$.
:::

## Bài tập

::: solution exr:lvar-check-fundamental
$X' = \begin{bmatrix} 1 & 2t \\ 0 & 2 \end{bmatrix}$, và $AX = \begin{bmatrix} 1 & 2t \\ -\frac2t + \frac2t & -2 + 4 \end{bmatrix}$, cũng vậy. Vì $\det X = 2t^2 - t^2 = t^2 \ne 0$ nên $X$ là một ma trận cơ bản. Với $X(1)^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}$,
$$ \Phi(t, 1) = X(t) X(1)^{-1} = \begin{bmatrix} 2t - t^2 & t^2 - t \\ 2 - 2t & 2t - 1 \end{bmatrix} . $$
Công thức Abel cho $\det X(t) = \det X(1) \exp \int_1^t \frac2r \, dr = t^2$, khớp với kết quả trên.
:::

::: solution exr:lvar-wronskian-exp
$W = e^t \cdot 2e^{2t} - e^t \cdot e^{2t} = e^{3t}$. Các nghiệm đặc trưng phải là $1$ và $2$, nên phương trình là $y'' - 3y' + 2y = 0$, với $p = -3$. Khi đó @eq:lvar-abel-two cho $W(t) = W(0) e^{3t} = e^{3t}$.
:::

::: solution exr:lvar-euler-cauchy-solve
@eq:lvar-indicial là $r^2 - 4r + 13 = 0$, với các nghiệm $2 \pm 3i$. Theo @prop:lvar-euler-cauchy, một hệ nghiệm cơ bản là $t^2 \cos(3 \ln t)$, $t^2 \sin(3 \ln t)$. Điều kiện $y(1) = 0$ loại bỏ hàm thứ nhất, và đạo hàm của $t^2 \sin(3 \ln t)$ tại $t = 1$ bằng $3$. Vậy $y = t^2 \sin(3 \ln t)$. Các không điểm của nó là các điểm $t = e^{-k\pi/3}$, $k = 0, 1, 2, \dots$, vô hạn điểm trong $(0, 1]$, với giới hạn $0$.
:::

::: solution exr:lvar-intervals
1. Dạng chuẩn có $p = -\frac{2t}{1 - t^2}$ và $q = \frac{6}{1 - t^2}$, liên tục trên $(-\infty, -1)$, $(-1, 1)$ và $(1, \infty)$. Với $y = 3t^2 - 1$, ta được $(1 - t^2) \cdot 6 - 2t \cdot 6t + 6(3t^2 - 1) = 0$. Vậy nghiệm này kéo dài qua $\pm 1$, mặc dù định lý không nói như vậy.
2. $\tan t$ liên tục trên các khoảng $(-\frac\pi2 + k\pi, \frac\pi2 + k\pi)$. Vì $\int \tan t \, dt = -\ln |\cos t|$ nên các nghiệm là $x = c / \cos t$. Với $c \ne 0$, $|x(t)| \to \infty$ khi $t \to \frac\pi2$.
:::

::: solution exr:lvar-reduction
Ở dạng $y'' - \frac{2}{t^2} y = 0$, ta có $p = 0$ và $w = 1$, nên với $t_0 = 1$,
$$ y_2 = t^2 \int_1^t s^{-4} \, ds = \frac13 \Big( t^2 - \frac1t \Big) . $$
Vậy $\frac1t$ là một nghiệm thứ hai. @eq:lvar-indicial là $r^2 - r - 2 = 0$, với các nghiệm $2$ và $-1$, khớp với kết quả trên. Với phương trình cưỡng bức, $g = t$ ở dạng chuẩn, $W(t^2, \frac1t) = -3$ và $G(t, s) = \frac13 \big( \frac{t^2}{s} - \frac{s^2}{t} \big)$. Khi đó
$$ y = \frac13 \int_1^t \Big( t^2 - \frac{s^3}{t} \Big) ds = \frac{t^3}{4} - \frac{t^2}{3} + \frac{1}{12 t} . $$
Nó có $y(1) = 0$ và $y'(1) = \frac34 - \frac23 - \frac1{12} = 0$.
:::

::: solution exr:lvar-sec
Với $y_1 = \cos t$, $y_2 = \sin t$ và $W = 1$, @eq:lvar-c-prime cho $c_1' = -\tan t$ và $c_2' = 1$, nên $c_1 = \ln \cos t$ và $c_2 = t$ với $c_1(0) = c_2(0) = 0$. Khi đó
$$ y = \cos t \ln \cos t + t \sin t . $$
Khi $t \to \frac\pi2$, $\cos t \ln \cos t \to 0$, nên $y \to \frac\pi2$. Nhưng $y' = -\sin t \ln \cos t + t \cos t \to +\infty$. Nghiệm không kéo dài được qua $\frac\pi2$, nơi $g$ không liên tục.
:::

::: solution exr:lvar-constant-multipliers
1. $\Phi(t) = e^{tA}$, nên $M = e^{TA}$. Theo @prop:jor-power áp dụng cho dạng Jordan, các trị riêng của nó là $e^{T\lambda}$ với các trị riêng $\lambda$ của $A$, với cùng các bội.
2. $\Phi(t) = \exp \int_0^t a$, nên nhân tử là $M = e^{T\bar a}$. Ta có thể lấy $B = \bar a$ và $P(t) = \exp\big( \int_0^t a - t \bar a \big)$. Nó có chu kỳ $T$, vì $\int_0^{t + T} a = \int_0^t a + T\bar a$.
:::

::: solution exr:lvar-step-hill
Trên một khúc mà $Q = \omega^2$, nghiệm có giá trị $(y, y')$ tại đầu khúc có giá trị $R(y, y')$ tại cuối khúc, trong đó
$$ R = \begin{bmatrix} \cos\theta & \frac1\omega \sin\theta \\ -\omega \sin\theta & \cos\theta \end{bmatrix} $$
và $\theta$ là $\omega$ nhân với độ dài của khúc. Vậy $M = R_2 R_1$, và
$$ \operatorname{tr} M = \cos\theta_2 \cos\theta_1 - \frac{\omega_1}{\omega_2} \sin\theta_2 \sin\theta_1 - \frac{\omega_2}{\omega_1} \sin\theta_2 \sin\theta_1 + \cos\theta_2 \cos\theta_1 , $$
chính là công thức cần chứng minh. Mỗi $R_j$ có định thức $1$, nên $\det M = 1$, và chứng minh của @thm:lvar-hill áp dụng được. Với $\omega_1 = 1$, $\omega_2 = 3$ và $T = \pi$, ta có $\theta_1 = \frac\pi2$ và $\theta_2 = \frac{3\pi}2$, nên $\Delta = -\frac{10}{3} \cdot 1 \cdot (-1) = \frac{10}3 > 2$. Các nhân tử là $3$ và $\frac13$, nên có một nghiệm với $|y(k\pi)| + |y'(k\pi)|$ tăng như $3^k$.
:::

::: solution exr:lvar-scalar-multiple
1. $B(t) A(t) = \int_s^t A(r) A(t) \, dr = \int_s^t A(t) A(r) \, dr = A(t) B(t)$. Theo quy tắc đạo hàm của tích, $\frac{d}{dt} B^k = \sum_{j=0}^{k-1} B^j A B^{k-1-j} = k A B^{k-1}$. Chuỗi $\sum_k B^k/k!$ và chuỗi các đạo hàm $\sum_k A B^{k-1}/(k-1)!$ hội tụ đều trên các khoảng compact, nên $\frac{d}{dt} e^{B} = A e^{B}$. Vì $e^{B(s)} = I$ nên $e^{B(t)}$ là ma trận nghiệm chính.
2. Các giá trị $a(t) C$ giao hoán với nhau, nên $\Phi(t, s) = \exp\big( (\int_s^t a) \, C \big)$.
:::

::: solution exr:lvar-adjoint
Từ $X X^{-1} = I$, ta được $X' X^{-1} + X (X^{-1})' = 0$, nên $(X^{-1})' = -X^{-1} X' X^{-1} = -X^{-1} A$. Khi đó $\partial_s \Phi(t, s) = X(t) (X^{-1})'(s) = -\Phi(t, s) A(s)$. Với $Z = X^{-1}$, $Z' = -ZA$, và lấy chuyển vị cho $(Z^{\mathsf T})' = -A^{\mathsf T} Z^{\mathsf T}$. Ma trận $Z^{\mathsf T}$ khả nghịch, nên nó là một ma trận cơ bản. Cuối cùng $(\mathbf{y}^{\mathsf T}\mathbf{x})' = -\mathbf{y}^{\mathsf T} A \mathbf{x} + \mathbf{y}^{\mathsf T} A \mathbf{x} = 0$.
:::

::: solution exr:lvar-mathieu-compute
Với $2000$ bước của phương pháp Runge-Kutta trên một chu kỳ, nhân tử lớn hơn là $|\rho| = \frac12 \big( |\Delta| + \sqrt{\Delta^2 - 4} \big)$:

| $q$ | $\Delta$ | $\frac1\pi \ln \lvert\rho\rvert$ | $q/2$ |
|---|---|---|---|
| $0.05$ | $-2.00617$ | $0.02499$ | $0.025$ |
| $0.1$ | $-2.02467$ | $0.04994$ | $0.05$ |
| $0.2$ | $-2.09858$ | $0.09954$ | $0.1$ |
| $0.3$ | $-2.22149$ | $0.14846$ | $0.15$ |
| $0.5$ | $-2.61242$ | $0.24315$ | $0.25$ |

Tốc độ tăng gần với $q/2$ khi $q$ nhỏ. Các nhân tử âm, nên nghiệm tăng đổi dấu trong mỗi chu kỳ. Với $q = 0.1$, phương pháp chia đôi áp dụng cho $\Delta(a) + 2$ cho $a = 0.89877$ và $a = 1.09873$. Lưỡi tại $a = 1$ có độ rộng $0.19997$, gần với $2q$.
:::

::: solution exr:lvar-lean
Bổ đề `Matrix.det_fin_two_of` khai triển định thức thành $e^t \cdot 2e^{2t} - e^{2t} e^t$, và `Real.exp_add` viết $e^{3t}$ thành $e^t e^{2t}$. Tệp đã được kiểm tra với Mathlib.

```lean
open Real

theorem lvar_wronskian_exp (t : ℝ) :
    !![exp t, exp (2 * t); exp t, 2 * exp (2 * t)].det = exp (3 * t) := by
  rw [Matrix.det_fin_two_of]
  have h : exp (3 * t) = exp t * exp (2 * t) := by
    rw [← Real.exp_add]
    ring_nf
  rw [h]
  ring
```
:::

::: solution exr:lvar-normal-form
Đặt $w = \exp\big( -\frac12 \int p \big)$, nên $w' = -\frac12 p w$ và $w'' = \big( \frac{p^2}{4} - \frac{p'}{2} \big) w$. Với $y = uw$,
$$ y'' + p y' + q y = w \Big( u'' - p u' + \Big( \frac{p^2}{4} - \frac{p'}{2} \Big) u + p u' - \frac{p^2}{2} u + q u \Big) = w \Big( u'' + \Big( q - \frac{p'}{2} - \frac{p^2}{4} \Big) u \Big) . $$
Vì $w \ne 0$ nên $y$ là nghiệm của phương trình thứ nhất đúng khi $u$ là nghiệm của phương trình thứ hai. Với phương trình Bessel, $p = \frac1t$ và $q = 1 - \frac{\nu^2}{t^2}$, và $w = t^{-1/2}$. Phương trình mới là
$$ u'' + \Big( 1 + \frac{\frac14 - \nu^2}{t^2} \Big) u = 0 . $$
Với $\nu = \frac12$, nó là $u'' + u = 0$, nên các nghiệm là $y = t^{-1/2} (c_1 \cos t + c_2 \sin t)$.
:::

::: solution exr:lvar-abel-direct
1. $W' = y_1 y_2'' - y_1'' y_2 = y_1(-p y_2' - q y_2) - (-p y_1' - q y_1) y_2 = -p W$. Vậy $\big( W e^{\int_{t_0}^t p} \big)' = 0$, và $W = C \exp\big( -\int_{t_0}^t p \big)$.
2. Cho các hàng của ma trận Wronski là $\mathbf{r}_i = (y_1^{(i)}, \dots, y_n^{(i)})$ với $i = 0, \dots, n-1$. Định thức tuyến tính theo từng hàng, nên $W'$ là tổng của $n$ định thức trong đó một hàng $\mathbf{r}_i$ được thay bằng $\mathbf{r}_i' = \mathbf{r}_{i+1}$. Với $i < n - 1$, định thức này có hai hàng bằng nhau và bằng $0$. Với $i = n - 1$, phương trình cho $\mathbf{r}_n = -\sum_{k=0}^{n-1} p_k \mathbf{r}_k$. Theo tính tuyến tính theo hàng cuối, mỗi số hạng với $k < n - 1$ lại có hai hàng bằng nhau, và số hạng với $k = n - 1$ là $-p_{n-1} W$.
:::

::: solution exr:lvar-lyapunov-change
1. Một nghiệm có dạng $\mathbf{x} = \Phi(t)\mathbf{c} = P(t) e^{tB} \mathbf{c}$, nên $\mathbf{y} = P^{-1}\mathbf{x} = e^{tB}\mathbf{c}$, và $\mathbf{y}' = B\mathbf{y}$. Từ $P = \Phi e^{-tB}$, ta được $P' = A\Phi e^{-tB} - \Phi e^{-tB} B = AP - PB$.
2. Các nghiệm là $\mathbf{x} = Q(t) e^{tC} \mathbf{c}$, nên $Q(t) e^{tC}$ là một ma trận cơ bản, và $\Phi(t) = Q(t) e^{tC} Q(0)^{-1}$ theo @prop:lvar-principal. Với $Q(T) = Q(0)$, điều này cho $M = \Phi(T) = Q(0) e^{TC} Q(0)^{-1}$.
:::

::: solution exr:lvar-multiplier-product
1. Hệ cho $(y, y')$ có ma trận $\begin{bmatrix} 0 & 1 \\ -q & -p \end{bmatrix}$ với vết $-p$, nên @eq:lvar-det-m cho $\det M = \exp\big( -\int_0^T p \big)$. Nếu $\int_0^T p < 0$, tích của hai nhân tử lớn hơn $1$, nên một nhân tử có $|\rho| > 1$, và phần 3 của @prop:lvar-multiplier-stability cho một nghiệm không bị chặn.
2. Với $y = e^{-\gamma t} u$, ta có $y' = e^{-\gamma t}(u' - \gamma u)$ và $y'' = e^{-\gamma t}(u'' - 2\gamma u' + \gamma^2 u)$, nên $y'' + 2\gamma y' = e^{-\gamma t}(u'' - \gamma^2 u)$. Do đó $y$ là nghiệm của phương trình có cản đúng khi $u$ là nghiệm của phương trình Mathieu với $a - \gamma^2$. Một nghiệm Floquet $u$ với $u(t + \pi) = \rho u(t)$ cho $y(t + \pi) = e^{-\gamma\pi} \rho \, y(t)$, nên các nhân tử là $e^{-\gamma\pi}\rho$. Mọi nghiệm dần tới $0$ khi cả hai nhân tử thỏa mãn $|\rho| < e^{\gamma\pi}$. Với $\gamma > 0$, vì $\rho_1 \rho_2 = 1$ và $|\Delta| = |\rho| + 1/|\rho|$ với $\rho$ thực, điều này đúng khi và chỉ khi $|\Delta(a - \gamma^2, q)| < 2\cosh \gamma\pi$. Lực cản làm các lưỡi không ổn định hẹp lại và nâng chúng lên khỏi trục $q = 0$.
:::

::: solution exr:lvar-floquet-paper
1. Cho $y_1, \dots, y_n$ là một hệ nghiệm cơ bản và $Y(t)$ là ma trận của hệ đồng hành với các cột này. Khi đó $Y(t + T) = Y(t) M$ với một ma trận khả nghịch $M$, như trong @eq:lvar-shift. Nếu $M\mathbf{v} = \rho\mathbf{v}$, nghiệm $y = \sum_k v_k y_k$ có $y(t + T) = \rho\, y(t)$. Nếu các nghiệm của phương trình đặc trưng phân biệt, các vectơ riêng lập thành một cơ sở của $\mathbb{C}^n$, và $n$ nghiệm mà chúng cho lập thành một hệ nghiệm cơ bản.
2. Lấy một xích Jordan $M\mathbf{v}_1 = \rho \mathbf{v}_1$, $M\mathbf{v}_2 = \rho\mathbf{v}_2 + \mathbf{v}_1$, và cho $y_1$, $y_2$ là các nghiệm mà chúng cho. Khi đó $y_1(t + T) = \rho y_1(t)$ và $y_2(t + T) = \rho y_2(t) + y_1(t)$. Theo @prop:lvar-floquet-solution, $y_1 = e^{\mu t} p_1$ với $p_1$ có chu kỳ $T$. Đặt $p_2 = e^{-\mu t} y_2 - \frac{t}{\rho T} p_1$. Khi đó
$$ p_2(t + T) = \frac{1}{\rho} e^{-\mu t} \big( \rho y_2(t) + y_1(t) \big) - \frac{t + T}{\rho T} p_1(t) = e^{-\mu t} y_2(t) - \frac{t}{\rho T} p_1(t) = p_2(t) . $$
Vậy $y_2 = e^{\mu t}\big( p_2 + \frac{t}{\rho T} p_1 \big)$, một hàm tuần hoàn cộng với $t$ nhân một hàm tuần hoàn, tất cả nhân với $e^{\mu t}$.
:::

::: solution exr:lvar-hill-paper
1. Lấy đạo hàm từng số hạng, $y'' = -\sum_j (c + 2j)^2 b_j e^{i(c + 2j)t}$, và trong $Qy = \sum_{m, k} \theta_m b_k e^{i(c + 2m + 2k)t}$, các số hạng với $m + k = j$ cho hệ số $\sum_k \theta_{j-k} b_k$ của $e^{i(c + 2j)t}$. So sánh các hệ số trong $y'' + Qy = 0$ cho hệ phương trình.
2. Vì $-2q\cos 2t = -q e^{2it} - q e^{-2it}$, các hệ số đúng như đã nêu. Với $c = 1$, các phương trình ứng với $j = 0$ và $j = -1$, chỉ giữ $b_{-1}$ và $b_0$, là
$$ b_0 = a b_0 - q b_{-1} , \qquad b_{-1} = -q b_0 + a b_{-1} . $$
Chúng có một nghiệm khác không đúng khi $(a - 1)^2 - q^2 = 0$, tức là $a = 1 \pm q$. Với $q = 0.1$, điều này cho $0.9$ và $1.1$, so với các giá trị tính được $0.89877$ và $1.09873$; sai số gần với $q^2/8$. Với $c = 1$, mỗi số hạng $e^{i(1 + 2j)t}$ đổi dấu dưới phép $t \mapsto t + \pi$, nên $y(t + \pi) = -y(t)$. Khi đó $-1$ là một nhân tử và $\Delta = -2$, mà theo @thm:lvar-hill đó là nơi tính ổn định thay đổi.
:::
