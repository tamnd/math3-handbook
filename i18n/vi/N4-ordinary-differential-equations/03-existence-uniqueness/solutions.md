---
title: Lời giải
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/solutions.md
source_hash: "3bca9a12"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exu-ivp
1. Với $x_1 = y$ và $x_2 = y'$: $x_1' = x_2$ và $x_2' = tx_1 - x_2^3$. Vậy $\mathbf{f}(t, \mathbf{x}) = (x_2, \, tx_1 - x_2^3)$ và $D_{\mathbf{x}}\mathbf{f} = \begin{bmatrix} 0 & 1 \\ t & -3x_2^2 \end{bmatrix}$.
2. Không trên $\mathbb{R}^2$: với $t \ne 0$, $|f(t, x) - f(t, 0)|/|x| = |t|/\sqrt{|x|} \to \infty$ khi $x \to 0$, và mỗi lân cận của một điểm $(t, 0)$ chứa những $t$ như vậy. Trên tập mở $x > 0$ hàm thuộc lớp $C^1$, nên nó Lipschitz địa phương ở đó theo @prop:exu-c1-lipschitz.
3. $\partial f/\partial x = t\cos(tx)$ thỏa $|t\cos(tx)| \le 2$ trên dải, nên $L = 2$ theo định lý giá trị trung bình.
:::

::: answer chk:exu-local
1. Trên hộp $|t| \le 2$, $|y| \le r$, cận là $M = 1 + r^2$, nên $h = \min(2, r/(1 + r^2))$. Với $r = 1$ ta có $h = 1/2$. Hàm $r/(1 + r^2)$ đạt giá trị lớn nhất $1/2$ tại $r = 1$, nên $r = 1$ cho $h$ lớn nhất. Nghiệm thật $\tan t$ sống trên $(-\pi/2, \pi/2)$.
2. @lem:exu-uniqueness chỉ cần cả hai hàm giải @eq:exu-system trong $U$ và trùng nhau tại một thời điểm. Quả cầu chỉ được dùng để xây dựng nghiệm, không phải để so sánh nó với các nghiệm khác.
3. Hàm $3y^{2/3}$ không Lipschitz địa phương theo $y$ gần $y = 0$: $|f(y) - f(0)|/|y| = 3|y|^{-1/3} \to \infty$ khi $y \to 0$.
:::

::: answer chk:exu-maximal
1. $y = 1/(1 + t)$ trên $(-1, \infty)$. Khi $t \to -1$ từ bên phải, $y \to \infty$.
2. Gọi $\mathbf{z}$ là nghiệm cực đại đi qua $(t_1, \mathbf{x}(t_1))$. Vì $\mathbf{x}$ là một nghiệm đi qua điểm này, @thm:exu-maximal cho $\mathbf{x}$ là một thu hẹp của $\mathbf{z}$. Nói riêng, $t_0$ nằm trong khoảng của $\mathbf{z}$ và $\mathbf{z}(t_0) = \mathbf{x}_0$, nên $\mathbf{z}$ là một nghiệm của bài toán tại $t_0$ và là một thu hẹp của $\mathbf{x}$. Vậy hai nghiệm bằng nhau.
3. Nếu $\omega_+$ nằm trong khoảng thì $(\omega_+, \mathbf{x}(\omega_+)) \in U$, và @thm:exu-picard-lindelof cho một nghiệm đi qua điểm này trên một khoảng quanh $\omega_+$. Theo @lem:exu-gluing nó kéo dài $\mathbf{x}$ qua khỏi $\omega_+$, mâu thuẫn với tính cực đại.
:::

::: answer chk:exu-blowup
1. Có. Vế phải thuộc lớp $C^1$ và $|x\cos x + \sin t| \le 1 + |x|$, nên @prop:exu-linear-growth áp dụng được với $a = b = 1$.
2. Tách biến cho $-1/(2y^2) = t - 1/2$, nên $y = 1/\sqrt{1 - 2t}$ trên $(-\infty, 1/2)$, và $y \to \infty$ khi $t \to 1/2$.
3. $\omega_+ = \infty$. Nếu $\omega_+$ hữu hạn thì @cor:exu-blowup-strip sẽ cho $\lVert \mathbf{x}(t) \rVert \to \infty$ khi $t \to \omega_+$.
:::

::: answer chk:exu-peano
1. $y = 0$ và $y = t|t|/4$. Với nghiệm thứ hai, $y' = |t|/2 = \sqrt{|y|}$. Hàm bằng $0$ khi $t \le 0$ và bằng $t^2/4$ khi $t > 0$ là một nghiệm thứ ba.
2. Có, $\int_0^1 dr/r^2 = \infty$. Nhưng $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le \lVert \mathbf{x} - \mathbf{y} \rVert^2$ làm cho đạo hàm của $\mathbf{f}(t, \cdot)$ bằng không tại mỗi điểm, nên trên một dải $\mathbf{f}$ chỉ phụ thuộc vào $t$. Môđun $r^2$ không cho thêm gì mới.
3. Nghiệm đi qua $(0, 1)$ là $(t + 1)^3$, dương khi $t > -1$. Trên nửa mặt phẳng $y > 0$ vế phải Lipschitz địa phương, nên khi đi tới theo thời gian nghiệm là duy nhất và các phương pháp bám theo nó. Các nghiệm chỉ tách ra ở nơi chúng chạm $y = 0$, và nghiệm này chạm tại $t = -1$, trong quá khứ.
:::

::: answer chk:exu-flow
1. $\varphi_t(\xi) = \tan(t + \arctan \xi)$ trên $J(\xi) = (-\pi/2 - \arctan \xi, \, \pi/2 - \arctan \xi)$. Với $s \in J(\xi)$, số $s + \arctan \xi$ nằm trong $(-\pi/2, \pi/2)$, nên $\arctan \varphi_s(\xi) = s + \arctan \xi$ và $\varphi_t(\varphi_s(\xi)) = \tan(t + s + \arctan \xi) = \varphi_{t + s}(\xi)$.
2. Nếu $\mathbf{x}(0) = \mathbf{y}(5)$ thì $t \mapsto \mathbf{y}(t + 5)$ là một nghiệm của hệ ôtônôm có cùng giá trị tại $0$ với $\mathbf{x}$. Theo tính duy nhất, $\mathbf{y}(t) = \mathbf{x}(t - 5)$: nghiệm thứ hai là nghiệm thứ nhất bị trễ $5$ đơn vị thời gian, và hai nghiệm có cùng quỹ đạo.
3. Các điểm cân bằng là $0$ và $1$. Các quỹ đạo là $\{0\}$, $\{1\}$, $(-\infty, 0)$, $(0, 1)$ và $(1, \infty)$. Một khoảng là bất biến đúng khi nó là một hợp các quỹ đạo, tức là khi mỗi đầu mút hữu hạn của nó là $0$ hoặc $1$: chẳng hạn $(0, 1)$, $[0, 1]$, $(0, \infty)$ và $\mathbb{R}$.
:::

::: answer chk:exu-time-change
1. $\nabla H \cdot \mathbf{f} = 2x \cdot (-y(1 + x^2)) + 2y \cdot x(1 + x^2) = 0$. Trường là phép quay $(-y, x)$ nhân với $g = 1 + x^2 > 0$, nên theo @prop:exu-time-change các quỹ đạo là các quỹ đạo của phép quay: gốc tọa độ và các đường tròn quanh nó, đi ngược chiều kim đồng hồ.
2. $x' = 1$ có các nghiệm $\xi + t$ trên $\mathbb{R}$. Các nghiệm của $x' = e^x$ là $x = -\log(e^{-\xi} - t)$, chúng bùng nổ tại $t = e^{-\xi}$. Cả hai hệ có một quỹ đạo duy nhất là $\mathbb{R}$.
3. $u - \log u \ge 1$ với $u > 0$, dấu bằng chỉ xảy ra tại $u = 1$. Vậy $H(x, y) \ge 2$, dấu bằng chỉ xảy ra khi $x = y = 1$.
:::

## Bài tập

::: solution exr:exu-quadratic-t
Với $c = 0$ nghiệm là $y = 0$ trên $\mathbb{R}$. Với $c \ne 0$, tách biến cho $-1/y = t^2 - 1/c$, nên $y = c/(1 - ct^2)$. Với $c < 0$ mẫu số $1 + |c|t^2$ dương, và nghiệm sống trên $\mathbb{R}$. Với $c > 0$ khoảng cực đại là $(-1/\sqrt{c}, 1/\sqrt{c})$, và $y \to \infty$ ở cả hai đầu. Vậy nghiệm tồn tại trên $\mathbb{R}$ đúng khi $c \le 0$.
:::

::: solution exr:exu-abs-lipschitz
Theo bất đẳng thức tam giác, $||y| - |z|| \le |y - z|$, một điều kiện Lipschitz với $L = 1$. Với $c > 0$ hàm $ce^t$ dương và giải $y' = y = |y|$. Với $c < 0$ hàm $ce^{-t}$ âm và giải $y' = -y = |y|$. Với $c = 0$ nghiệm là $0$. Theo @thm:exu-maximal đây là các nghiệm duy nhất, và chúng sống trên $\mathbb{R}$.
:::

::: solution exr:exu-flow-scalar
Với $x' = x$: $\varphi_t(\xi) = e^t\xi$, và $\varphi_t(\varphi_s(\xi)) = e^te^s\xi = \varphi_{t + s}(\xi)$. Điểm cân bằng là $0$, và các quỹ đạo là $\{0\}$, $(0, \infty)$ và $(-\infty, 0)$.

Với $x' = -x + 1$: $\varphi_t(\xi) = 1 + (\xi - 1)e^{-t}$, và $\varphi_t(\varphi_s(\xi)) = 1 + (\xi - 1)e^{-s}e^{-t} = \varphi_{t + s}(\xi)$. Điểm cân bằng là $1$, và các quỹ đạo là $\{1\}$, $(1, \infty)$ và $(-\infty, 1)$.
:::

::: solution exr:exu-tan-interval
$y = \tan(t - t_0 + \arctan y_0)$ trên $(t_0 - \pi/2 - \arctan y_0, \, t_0 + \pi/2 - \arctan y_0)$, một khoảng có độ dài $\pi$. Với hộp quanh $(t_0, 0)$ có $|y| \le r$, ta có $M = 1 + r^2$ và $h \le r/(1 + r^2) \le 1/2$, dấu bằng xảy ra khi $r = 1$ và $a \ge 1/2$. Vậy định lý cho một khoảng có độ dài $1$, so với độ dài thật là $\pi$.
:::

::: solution exr:exu-t2-y2
Cho $y$ là một nghiệm cực đại trên $(\omega_-, \omega_+)$, và giả sử $\omega_+ > 1$. Với $t \ge 1$, $y' = t^2 + y^2 \ge 1 + y^2$, nên $(\arctan y)' = y'/(1 + y^2) \ge 1$ trên $[1, \omega_+)$. Khi đó $\arctan y(t) \ge \arctan y(1) + t - 1 > -\pi/2 + t - 1$, và vì $\arctan y(t) < \pi/2$ nên $t < 1 + \pi$ với mỗi $t \in [1, \omega_+)$. Vậy $\omega_+ \le 1 + \pi$. Với $t \le -1$, cùng cận đó cho $\arctan y(t) \le \arctan y(-1) + t + 1 < \pi/2 + t + 1$, và $\arctan y(t) > -\pi/2$ cho $t > -1 - \pi$. Vậy $\omega_- \ge -1 - \pi$, và khoảng cực đại nằm trong $(-1 - \pi, 1 + \pi)$. Nói riêng, không có nghiệm nào sống trên $\mathbb{R}$.
:::

::: solution exr:exu-sin-global
Vế phải thuộc lớp $C^1$, nên Lipschitz địa phương, và $|\sin x + t| \le 1 + |t|$. Theo @prop:exu-linear-growth với $a(t) = 1 + |t|$ và $b = 0$, mỗi nghiệm cực đại sống trên $\mathbb{R}$. Nếu hai nghiệm gặp nhau tại một thời điểm $\tau$ thì @lem:exu-uniqueness sẽ làm chúng bằng nhau trên $\mathbb{R}$, nên chúng có cùng giá trị tại $0$. Điều tương tự đúng với $\sin(x^2) + t^3$, với $a(t) = 1 + |t|^3$.
:::

::: solution exr:exu-flow-matrix
Theo @thm:lsys-exp-solution, $t \mapsto e^{tA}\boldsymbol{\xi}$ là nghiệm có giá trị $\boldsymbol{\xi}$ tại $0$, và nó xác định trên $\mathbb{R}$. Vậy $J(\boldsymbol{\xi}) = \mathbb{R}$ và $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$. Khi đó @eq:exu-group nói rằng $e^{tA}e^{sA}\boldsymbol{\xi} = e^{(t + s)A}\boldsymbol{\xi}$ với mọi $\boldsymbol{\xi}$, và do đó $e^{tA}e^{sA} = e^{(t + s)A}$.

Chứng minh của @thm:exu-flow chỉ dùng việc $t \mapsto e^{tA}\boldsymbol{\xi}$ giải $\mathbf{x}' = A\mathbf{x}$ với giá trị $\boldsymbol{\xi}$ tại $0$, và tính duy nhất của @lem:exu-uniqueness. Vậy nó cần đạo hàm $\frac{d}{dt}e^{tA} = Ae^{tA}$, và không cần gì khác về hàm mũ. Chứng minh của @prop:lsys-exp-derivative trong Chương 2 đã dùng @eq:lsys-group, nên với chứng minh đó lập luận đi vòng tròn. Với đạo hàm của chuỗi lấy từng số hạng, như trong A1 (@thm:linear-ode), đây là một chứng minh thứ hai.
:::

::: solution exr:exu-log-lipschitz
1. Đặt $d = |y - z|$. Hàm $f$ lẻ, nên chỉ cần xét $0 \le z < y \le e^{-2}$. Nếu $z = 0$ thì $|f(y) - f(z)| = d\log(1/d)$. Nếu $z > 0$ thì $f'(s) = \log(1/s) - 1$ nằm trong $(0, \log(1/s)]$ với $0 < s \le e^{-2}$, nên
$$ |f(y) - f(z)| \le \int_z^y \log(1/s) \, ds \le \int_0^d \log(1/s) \, ds = d\log(1/d) + d , $$
vì $\log(1/s)$ giảm và khoảng $[z, y]$ có độ dài $d$. Vì $d \le e^{-2}$ nên $\log(1/d) \ge 2$, và cận này không vượt quá $2d\log(1/d)$. Nếu $y > 0 > z$ thì $|y|, |z| \le d \le 2e^{-2} < e^{-1}$. Hàm $u\log(1/u)$ tăng trên $(0, e^{-1})$, nên $|f(y) - f(z)| \le |f(y)| + |f(z)| \le 2d\log(1/d)$. Trong mọi trường hợp cận $3d\log(1/d)$ đều đúng.
2. Đặt $\omega(r) = 3r\log(1/r)$ với $0 < r \le e^{-1}$, $\omega(0) = 0$, và $\omega(r) = 3e^{-1}$ với $r > e^{-1}$. Hàm này liên tục và tăng, và $\int_0^1 dr/\omega(r) = \infty$ theo phép tính sau @def:exu-osgood-condition. Theo phần 1, $f$ thỏa điều kiện Osgood với $\omega$ trên $U = \mathbb{R} \times (-e^{-2}, e^{-2})$. Cho $y$ là một nghiệm với $y(t_1) = 0$. Tập các thời điểm mà $y = 0$ là đóng. Gần mỗi điểm của nó, $y$ nằm trong $(-e^{-2}, e^{-2})$, và @thm:exu-osgood cho $y = 0$ ở đó, nên tập này cũng mở. Vậy nó là toàn bộ khoảng.
3. Với $y > 0$, $u = \log y$ thỏa $u' = y'/y = -\log y = -u$, nên $u = e^{-t}\log y_0$ và $y = y_0^{e^{-t}}$. Hàm này dương và xác định với mọi $t$, và nó dần tới $y_0^0 = 1$ khi $t \to \infty$. Theo tính duy nhất trên nửa mặt phẳng $y > 0$, nó là nghiệm cực đại.
:::

::: solution exr:exu-sqrt-nonunique
Trên $y > 0$ các nghiệm là $(t - b)^2/4$ với $t > b$, và trên $y < 0$ chúng là $-(a - t)^2/4$ với $t < a$. Với $y(0) = 0$, các nghiệm là, với mỗi $a \le 0 \le b$,
$$ y(t) = -\tfrac14 (a - t)^2 \ (t < a) , \qquad 0 \ (a \le t \le b) , \qquad \tfrac14 (t - b)^2 \ (t > b) , $$
cùng với các trường hợp $a = -\infty$ hoặc $b = \infty$, khi thiếu một mảnh. Các mảnh gặp nhau với giá trị $0$ và đạo hàm $0$.

Với $y(0) = -1$, công thức $-(a - t)^2/4 = -1$ tại $t = 0$ cho $a = 2$. Trên nửa mặt phẳng $y < 0$ vế phải Lipschitz địa phương. Một nghiệm $z$ với $z(0) = -1$ là tăng, nên nó nằm dưới $-1$ khi $t < 0$. Về phía trước, gọi $T$ là cận trên đúng của các thời điểm $t \le 2$ sao cho $z < 0$ trên $[0, t]$. Trên $[0, T)$, $z = -(2 - t)^2/4$ theo tính duy nhất, và nếu $T < 2$ thì $z(T) = -(2 - T)^2/4 < 0$, mâu thuẫn với cách chọn $T$. Vậy nghiệm trên $(-\infty, 2)$ là duy nhất. Tại $t = 2$ nó chạm $0$, và nó có thể ở lại $0$ cho tới một thời điểm bất kỳ $b \ge 2$ rồi đi theo $(t - b)^2/4$. Điều này cho vô hạn nghiệm trên $\mathbb{R}$.
:::

::: solution exr:exu-hard-spring
Hệ là $x' = y$, $y' = -x - x^3$. Khi đó $\nabla H \cdot \mathbf{f} = (x + x^3)y + y(-x - x^3) = 0$. Vì $H \ge \frac12 (x^2 + y^2)$ nên mỗi tập mức bị chặn, và nó đóng vì là nghịch ảnh của một điểm. Vậy mỗi nghiệm nằm trong một tập compact, và theo @cor:exu-blowup-strip nó tồn tại với mọi $t$. Điều kiện tăng trưởng không thỏa: $\lVert \mathbf{f}(x, 0) \rVert = |x + x^3|$ không bị chặn bởi $a + b|x|$. Tích phân đầu làm được điều mà @prop:exu-linear-growth không làm được.
:::

::: solution exr:exu-blowup-compute
Với $w = 1/y$, $w' = -y'/y^2 = -(y^2 - t)/y^2 = -1 + tw^2$. Một chương trình giải theo $y$ với bước cố định cho tới khi $|y|$ vượt quá $1$, rồi giải theo $w$ bắt đầu từ $1/y$. Thời điểm bùng nổ là không điểm của $w$, mà chương trình tìm bằng nội suy tuyến tính giữa hai bước tại đó $w$ đổi dấu. Với bước $10^{-4}$, kết quả là:

| $y(0)$ | thời điểm bùng nổ |
|---|---|
| $1$ | $1.1073$ |
| $0.8$ | $1.6461$ |
| $0.75$ | $2.0917$ |
| $0.73$ | $3.0527$ |

Khi $y(0)$ giảm tới $0.7290$, thời điểm bùng nổ tăng không bị chặn. Nghiệm xuất phát từ $0.7290$ là đường màu nhấn của @fig:foe-opening, đường này bám theo $y = \sqrt{t}$ mãi mãi, và các nghiệm nằm dưới nó không bùng nổ. Bước $10^{-4}$ và bước $5 \cdot 10^{-5}$ cho cùng bốn chữ số.
:::

::: solution exr:exu-lean
```lean
open Set

theorem exu_unique (f g : ℝ → ℝ) (b : ℝ)
    (hf : ∀ t, HasDerivAt f (f t) t) (hg : ∀ t, HasDerivAt g (g t) t)
    (h0 : f 0 = g 0) : EqOn f g (Icc 0 b) :=
  ODE_solution_unique (v := fun _ y => y) (K := 1)
    (fun _ => LipschitzWith.id)
    (fun t _ => (hf t).continuousAt.continuousWithinAt)
    (fun t _ => (hf t).hasDerivWithinAt)
    (fun t _ => (hg t).continuousAt.continuousWithinAt)
    (fun t _ => (hg t).hasDerivWithinAt)
    h0

example (f : ℝ → ℝ) (b : ℝ) (hf : ∀ t, HasDerivAt f (f t) t) (h1 : f 0 = 1) :
    EqOn f Real.exp (Icc 0 b) :=
  exu_unique f Real.exp b hf (fun t => Real.hasDerivAt_exp t) (by simp [h1])
```
Trường là $v(t, y) = y$, Lipschitz với hằng số $1$ với mỗi $t$. Định lý đòi hỏi tính liên tục trên $[0, b]$ và một đạo hàm phải tại mỗi điểm của $[0, b)$, và cả hai suy ra từ đạo hàm trên $\mathbb{R}$. Với $\exp$, đạo hàm là `Real.hasDerivAt_exp`, và `simp` chứng minh $f(0) = \exp 0$ từ $f(0) = 1$.
:::

::: solution exr:exu-comparison
1. Khi $y \ge 1$ thì $y' \ge y^2 > 0$, nên $y$ tăng, và nó luôn không nhỏ hơn $b \ge 1$ trên $[t_0, \omega_+)$. Ở đó $(-1/y)' = y'/y^2 \ge 1$, nên $0 < 1/y(t) \le 1/b - (t - t_0)$. Do đó $t - t_0 < 1/b$ với mọi $t \in [t_0, \omega_+)$, và $\omega_+ \le t_0 + 1/b$.
2. Ở đây $|(\arctan y)'| = |y'|/(1 + y^2) \le 1$, nên $|\arctan y(t)| \le \arctan|b| + (t - t_0)$ với $t \ge t_0$. Nếu $\omega_+ < t_0 + \pi/2 - \arctan|b|$ thì $|\arctan y| \le \pi/2 - \varepsilon$ trên $[t_0, \omega_+)$ với một $\varepsilon > 0$ nào đó, và $y$ bị chặn ở đó. Điều này mâu thuẫn với @cor:exu-blowup-strip.
3. Ở đây $y^2 \le f \le 1 + y^2$ và $b = 1$, nên $\pi/4 \le \omega_+ \le 1$. Một nghiệm số cho $\omega_+ \approx 0.7937$.
:::

::: solution exr:exu-bounded-global
1. Nếu $\omega_+ < \infty$ thì @cor:exu-blowup-strip cho $\lVert \mathbf{x}(t) \rVert \to \infty$ khi $t \to \omega_+$, nên $\mathbf{x}$ không bị chặn trên $[0, \omega_+)$.
2. $\mathbf{x}'(t) = \mathbf{f}(\mathbf{x}(t)) \to \mathbf{f}(\mathbf{p})$. Nếu một thành phần $c = f_i(\mathbf{p})$ khác $0$ thì $|x_i'(t)| \ge |c|/2$ với dấu của $c$ khi $t \ge T$. Vậy $|x_i(t) - x_i(T)| \ge |c|(t - T)/2 \to \infty$, và $\mathbf{x}$ không hội tụ.
3. $x' = -y$, $y' = x$ với nghiệm $(\cos t, \sin t)$.
:::

::: solution exr:exu-periodic
Hàm $\mathbf{y}(t) = \mathbf{x}(t + T)$ là một nghiệm cực đại trên $(\omega_- - T, \omega_+ - T)$, và $\mathbf{y}(t_1) = \mathbf{x}(t_2) = \mathbf{x}(t_1)$. Theo @thm:exu-maximal hai nghiệm cực đại bằng nhau, với cùng một khoảng. Vậy $\omega_+ - T = \omega_+$, điều này buộc $\omega_+ = \infty$, và tương tự $\omega_- = -\infty$. Vậy $\mathbf{x}$ sống trên $\mathbb{R}$ và $\mathbf{x}(t + T) = \mathbf{x}(t)$. Mỗi $t$ có dạng $s + kT$ với $s \in [t_1, t_2)$ và $k \in \mathbb{Z}$, nên quỹ đạo là $\mathbf{x}([t_1, t_2])$, một đường cong đóng vì $\mathbf{x}(t_1) = \mathbf{x}(t_2)$.

Các chu kỳ $p$, với $\mathbf{x}(t + p) = \mathbf{x}(t)$ với mọi $t$, tạo thành một nhóm con $P$ của $\mathbb{R}$. Nó đóng, vì $\mathbf{x}$ liên tục, và nó chứa $T$. Gọi $p_0$ là cận dưới đúng của các phần tử dương của nó. Nếu $p_0 = 0$ thì $P$ chứa những phần tử dương nhỏ tùy ý, nên nó trù mật, và vì đóng nên nó là $\mathbb{R}$. Khi đó $\mathbf{x}(t) = \mathbf{x}(0)$ với mọi $t$. Nếu $\mathbf{x}$ không hằng thì $p_0 > 0$, và $p_0 \in P$ vì $P$ đóng. Đây là chu kỳ nhỏ nhất.
:::

::: solution exr:exu-sublevel
1. Giả sử $H(\boldsymbol{\xi}) \le c$ và cho $\mathbf{x}$ là nghiệm với $\mathbf{x}(0) = \boldsymbol{\xi}$. Khi đó $\frac{d}{dt}H(\mathbf{x}(t)) = \nabla H \cdot \mathbf{f} \le 0$, nên $H(\mathbf{x}(t)) \le c$ với $t \in [0, \omega_+)$. Vậy $\{ H \le c \}$ bất biến dương. Nó compact, nên $\mathbf{x}$ bị chặn trên $[0, \omega_+)$, và @cor:exu-blowup-strip cho $\omega_+ = \infty$.
2. Giả sử $\lVert \boldsymbol{\xi} \rVert \le R$ và $\lVert \mathbf{x}(t_1) \rVert > R$ với một $t_1 > 0$ nào đó. Gọi $s$ là thời điểm cuối cùng trong $[0, t_1]$ với $\lVert \mathbf{x}(s) \rVert \le R$. Khi đó $\lVert \mathbf{x}(s) \rVert = R$ và $\lVert \mathbf{x}(t) \rVert > R$ trên $(s, t_1]$. Nhưng $r(t) = \lVert \mathbf{x}(t) \rVert^2$ có $r'(s) = 2\mathbf{x}(s) \cdot \mathbf{f}(\mathbf{x}(s)) < 0$, nên $r(t) < R^2$ với $t$ lớn hơn $s$ một chút, mâu thuẫn.
3. $\mathbf{x} \cdot \mathbf{f} = x(-x + y^2) + y(-y - xy) = -x^2 - y^2 < 0$ với $(x, y) \ne \mathbf{0}$. Phần 2 cho tính bất biến dương của mỗi quả cầu. Phần 1 với $H = x^2 + y^2$ cho sự tồn tại toàn cục với $t \ge 0$.
:::

::: solution exr:exu-osgood-paper
1. Với $a, b > 0$, tính lõm và $\omega(0) = 0$ cho $\omega(a) \ge \frac{a}{a + b}\omega(a + b)$ và $\omega(b) \ge \frac{b}{a + b}\omega(a + b)$, nên $\omega(a + b) \le \omega(a) + \omega(b)$. Với $a \ge b$, điều này cho $0 \le \omega(a) - \omega(b) \le \omega(a - b)$. Khi đó $|f(y) - f(z)| \le \omega(||y| - |z||) \le \omega(|y - z|)$, vì $\omega$ tăng.
2. Đặt $F(y) = \int_0^y dr/\omega(r)$ với $y \ge 0$. Hàm này hữu hạn, liên tục và tăng ngặt, với $F(0) = 0$ và $F' = 1/\omega$ trên $(0, \infty)$. Gọi $y$ là nghịch đảo của nó trên $[0, F(\infty))$, và đặt $y = 0$ khi $t < 0$. Khi đó $F(y(t)) = t$ cho $y' = \omega(y)$ với $t > 0$. Tại $t = 0$, định lý giá trị trung bình cho $y(t)/t = \omega(y(c))$ với một $c \in (0, t)$ nào đó, và đại lượng này dần tới $0 = \omega(0)$. Vậy $y$ giải $y' = \omega(|y|)$, $y(0) = 0$, và nó dương khi $t > 0$.
3. $\int_0^1 r^{-\alpha} \, dr = \infty$ đúng khi $\alpha \ge 1$. Với $\alpha > 1$, điều kiện buộc $\mathbf{f}$ là hằng theo $\mathbf{x}$, như trong phần Tự kiểm tra. Vậy trong các lũy thừa chỉ có $\alpha = 1$, tức điều kiện Lipschitz, là hữu ích, và với $\alpha < 1$ phần 2 cho hai nghiệm.
:::

::: solution exr:exu-lindelof-paper
Đặt $\varphi_0 = y_0$ và $\varphi_{k+1}(t) = y_0 + \int_{t_0}^t f(s, \varphi_k(s)) \, ds$ trên $|t - t_0| \le h$. Nếu $\varphi_k$ nằm trong hình chữ nhật thì $|\varphi_{k+1}(t) - y_0| \le M|t - t_0| \le Mh \le b$, nên $\varphi_{k+1}$ cũng nằm trong đó. Với $k = 0$, $|\varphi_1(t) - \varphi_0(t)| \le M|t - t_0|$. Nếu cận đúng với $k$ thì
$$ |\varphi_{k+2}(t) - \varphi_{k+1}(t)| \le L \left| \int_{t_0}^t \frac{M L^k |s - t_0|^{k+1}}{(k + 1)!} \, ds \right| = \frac{M L^{k+1} |t - t_0|^{k+2}}{(k + 2)!} . $$
Chuỗi $\sum_k M L^k h^{k+1}/(k + 1)! = (M/L)(e^{Lh} - 1)$ hội tụ. Theo tiêu chuẩn M, các phép lặp hội tụ đều trên $[t_0 - h, t_0 + h]$ tới một hàm liên tục $\varphi$. Vì $|f(s, \varphi_k(s)) - f(s, \varphi(s))| \le L|\varphi_k(s) - \varphi(s)|$ nên các tích phân cũng hội tụ, và $\varphi$ giải phương trình tích phân trên toàn bộ khoảng.

Trong N3, chuẩn có trọng $\lVert \cdot \rVert_K$ với $K > L$ làm cho ánh xạ Picard là một ánh xạ co với hằng số $L/K$ trên toàn bộ khoảng. Giai thừa làm cùng công việc đó theo một cách khác: phép lặp thứ $k$ của ánh xạ có hằng số Lipschitz $(Lh)^k/k!$, nhỏ hơn $1$ khi $k$ lớn.
:::
