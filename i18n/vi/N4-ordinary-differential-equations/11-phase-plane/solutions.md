---
title: "Lời giải"
source: content/N4-ordinary-differential-equations/11-phase-plane/solutions.md
source_hash: "98085492"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:phpl-portraits
1. Các điểm cân bằng có $y = 0$ và $x(x - 1) = 0$, nên chúng là $(0, 0)$ và $(1, 0)$. Ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ -1 + 2x & 0 \end{pmatrix}$. Tại $(1, 0)$ các trị riêng là $\pm 1$, một điểm yên ngựa. Tại $(0, 0)$ chúng là $\pm i$. Hệ là hệ bảo toàn với $V = \frac12 x^2 - \frac13 x^3$ và $V''(0) = 1 > 0$, nên $(0, 0)$ là một tâm theo @cor:phpl-minimum.
2. Không. Nếu nghiệm đi qua điểm $\mathbf{p}$ tại hai thời điểm, thì nó tuần hoàn, và sau lần đi qua thứ hai nó lặp lại cung mà nó đã chạy sau lần thứ nhất. Vậy gần $\mathbf{p}$ quỹ đạo là một cung với tiếp tuyến $\mathbf{f}(\mathbf{p})$, chứ không phải hai cung cắt nhau. Hình số tám chỉ có thể có khi đi qua một điểm cân bằng, và khi đó nó gồm ba quỹ đạo, như trong @fig:phpl-potential.
3. $\mathbf{f}(\frac12, 1) = (1, \frac12 - \frac18 - \frac14) = (1, \frac18)$, hướng sang phải và hơi lên trên.
:::

::: answer chk:phpl-nullclines
1. Đường đẳng khuynh không của $x'$ là parabol $y = x^2$ và của $y'$ là đường thẳng $x = 2$. Chúng gặp nhau tại $(2, 4)$, điểm cân bằng duy nhất.
2. Phía trên cả hai đường thẳng thì $x + 2y > 3$ và $x + y > 2$, nên $x' < 0$ và $y' < 0$: trường hướng xuống dưới và sang trái.
3. $\mathbf{f}(2, 5) = \mathbf{0}$. Nếu $\mathbf{x}(t) \to \mathbf{p}$, thì $\mathbf{x}' = \mathbf{f}(\mathbf{x}) \to \mathbf{f}(\mathbf{p})$, và một đạo hàm có giới hạn khác không sẽ làm $\mathbf{x}$ không bị chặn.
:::

::: answer chk:phpl-conservative
1. $V'(x) = x - x^3$, nên $V(x) = \frac12 x^2 - \frac14 x^4$. Các điểm cân bằng là $(0, 0)$ và $(\pm 1, 0)$. Vì $V''(x) = 1 - 3x^2$, điểm $(0, 0)$ là một tâm theo @cor:phpl-minimum, và $(\pm 1, 0)$ là các điểm yên ngựa với các trị riêng $\pm\sqrt2$ theo @thm:phpl-energy.
2. Mọi quỹ đạo gần một điểm tiêu ổn định đều hội tụ về nó, và $E$ không đổi dọc theo chúng, nên $E$ sẽ bằng $E(\mathbf{p})$ trên cả một lân cận của $\mathbf{p}$. Khi đó $\partial E / \partial y = y$ sẽ triệt tiêu trên một tập mở, điều này sai. Tính đối xứng của @thm:phpl-energy cho một lý do thứ hai: nó sẽ biến điểm tiêu ổn định thành một điểm tiêu không ổn định.
3. $V(x) = 2x^2 + \frac14 x^4$ có $V''(0) = 4$, nên các dao động nhỏ có chu kỳ $2\pi / \sqrt4 = \pi$.
:::

::: answer chk:phpl-lotka-volterra
1. Ở đây $a = 3$, $b = 1$, $c = 2$ và $d = \frac12$, nên $\mathbf{p} = (c/d, a/b) = (4, 3)$. Giá trị trung bình của $y$ dọc theo mỗi chu trình là $3$.
2. Tại một điểm cực đại thì $x' = 0$, nên $y = a/b$. Trên chu trình, $x$ tăng khi $y < a/b$ và giảm khi $y > a/b$, nên điểm cực đại là điểm của chu trình trên đường thẳng $y = a/b$ ở bên phải $\mathbf{p}$.
3. $H(x, y) = \varphi(x) + \psi(y)$ với $\varphi(x) = d x - c \log x \ge \varphi(c/d)$ và $\psi(y) = b y - a \log y \to \infty$ khi $y \to 0$. Nếu $y(t) \to 0$, thì $H(x(t), y(t)) \to \infty$, nhưng $H$ không đổi dọc theo nghiệm.
:::

::: answer chk:phpl-index
1. $\mathbf{f}(\gamma(s)) = (\cos 2\pi s, -\sin 2\pi s)$ có góc liên tục $-2\pi s$, nên chỉ số là $-1$.
2. $0$. Nếu chỉ số khác $0$, thì @cor:phpl-index-disc sẽ cho một không điểm của $\mathbf{f}$ trong $D$.
3. Không có điểm nào của $\gamma$ mà tại đó $\mathbf{f}$ và $\mathbf{g}$ ngược hướng nhau, vì khi đó $\mathbf{f} \cdot \mathbf{g} < 0$. Vậy phần 2 của @thm:phpl-index-homotopy áp dụng được.
:::

::: answer chk:phpl-equilibrium-index
1. $\det \begin{pmatrix} 2 & 1 \\ 1 & -3 \end{pmatrix} = -7 < 0$, nên chỉ số là $-1$ theo @prop:phpl-index-types.
2. Không. Theo @thm:phpl-orbit-encloses, một quỹ đạo đóng bao quanh các điểm cân bằng có tổng chỉ số bằng $1$, nhưng tổng chỉ số của các điểm yên ngựa là $0$, $-1$ hoặc $-2$.
3. Mỗi điểm có chỉ số $\pm 1$. Với $n_+$ điểm có chỉ số $+1$ và $n_-$ điểm có chỉ số $-1$, ta có $n_+ + n_- = 3$ và $n_+ - n_- = 1$, nên có đúng một điểm yên ngựa.
:::

::: answer chk:phpl-dulac
1. Không. Độ phân kỳ là $3x^2 + 3y^2$, nó $\ge 0$ và chỉ triệt tiêu tại $\mathbf{0}$, nên $B = 1$ là một hàm Dulac trên mặt phẳng và @thm:phpl-dulac áp dụng được.
2. $x' = y$, $y' = x$ là $-\nabla V$ với $V(x, y) = -x y$. Hệ $x' = y$, $y' = -x$ không phải là hệ gradient: từ $-V_x = y$ và $-V_y = -x$ ta sẽ được $V_{xy} = -1$ và $V_{yx} = 1$. Hệ này cũng có các quỹ đạo đóng, điều mà một hệ gradient không thể có.
3. Với $e = 0$, @ex:phpl-dulac-lv cho $\operatorname{div}(B\mathbf{f}) = 0$ ở mọi nơi. Vậy $B$ không phải là hàm Dulac, vì độ phân kỳ triệt tiêu trên các tập mở.
:::

## Bài tập

::: solution exr:phpl-nullclines-three
1. Đường đẳng khuynh không của $x'$ là đường thẳng $y = x$, và của $y'$ là cặp đường thẳng $x = \pm 1$. Các điểm cân bằng là $(1, 1)$ và $(-1, -1)$. Phía dưới đường thẳng $y = x$ trường có $x' > 0$, phía trên thì $x' < 0$. Trong dải $|x| < 1$ trường có $y' > 0$, bên ngoài thì $y' < 0$. Ba dải đứng và đường thẳng $y = x$ tạo thành sáu miền, với đủ cả bốn tổ hợp dấu.
2. Các đường đẳng khuynh không là $y = 0$ và $y = -x$, chúng chỉ gặp nhau tại điểm cân bằng $\mathbf{0}$. Trong bốn miền, dấu của $(x', y')$ là: $(+, -)$ với $y > 0$, $y > -x$; $(+, +)$ với $y > 0$, $y < -x$; $(-, +)$ với $y < 0$, $y < -x$; và $(-, -)$ với $y < 0$, $y > -x$.
3. $x' = 0$ trên trục $x = 0$ và trên đường thẳng $x + y = 1$, và $y' = 0$ trên trục $y = 0$ và trên đường thẳng $x = \frac12$. Các điểm cân bằng là $(0, 0)$, $(1, 0)$ và $(\frac12, \frac12)$. Trong góc phần tư mở, $x' > 0$ phía dưới đường thẳng $x + y = 1$ và $x' < 0$ phía trên nó, còn $y' > 0$ khi $x > \frac12$ và $y' < 0$ khi $x < \frac12$.
:::

::: solution exr:phpl-pendulum-energy
1. $\frac{d}{dt}\big( \frac12 y^2 - \cos x \big) = y y' + x' \sin x = -y \sin x + y \sin x = 0$.
2. $E = \frac12 - 1 = -\frac12$. Tại điểm quay lại thì $y = 0$, nên $\cos a = \frac12$ và $a = \frac{\pi}{3}$.
3. Con lắc quay qua đỉnh khi nó tới $x = \pi$ với $y \ne 0$, tức là khi $E > E(\pi, 0) = 1$, nghĩa là khi $\frac12 y(0)^2 - 1 > 1$, hay $|y(0)| > 2$. Các đường phân lưu nằm trên mức $E = 1$, như trong @fig:phpl-opening.
:::

::: solution exr:phpl-saddle-index
1. $\mathbf{f}(\gamma(s)) = (\cos 2\pi s, -\sin 2\pi s) = (\cos(-2\pi s), \sin(-2\pi s))$. Góc $-2\pi s$ liên tục và thay đổi một lượng $-2\pi$, nên chỉ số là $-1$.
2. $\mathbf{f}(\gamma(s)) = (\sin 2\pi s, \cos 2\pi s) = (\cos(\frac{\pi}{2} - 2\pi s), \sin(\frac{\pi}{2} - 2\pi s))$. Góc thay đổi một lượng $-2\pi$, nên chỉ số là $-1$.
3. Các ma trận Jacobi $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ và $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ đều có định thức $-1$, và @prop:phpl-index-types cho $-1$.
:::

::: solution exr:phpl-duffing-hand
1. $V'(x) = x^3 - x$, nên $V(x) = \frac14 x^4 - \frac12 x^2$, một giếng kép với $V(\pm 1) = -\frac14$ và một đỉnh gồ $V(0) = 0$. Các điểm cân bằng là $(0, 0)$, một điểm yên ngựa vì $V''(0) = -1$, và $(\pm 1, 0)$, các tâm vì $V''(\pm 1) = 2$.
2. Năng lượng là $E = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$. Mức $E = 0$ là hình số tám $y^2 = x^2 - \frac12 x^4$. Nó gồm điểm yên ngựa và hai quỹ đạo rời điểm yên ngựa rồi quay về nó, một quỹ đạo trong $x > 0$ và một trong $x < 0$, và nó gặp trục $x$ tại $0$ và $\pm\sqrt2$.
3. Với $-\frac14 < E < 0$ tập mức có hai đường cong đóng, mỗi đường bao quanh một tâm: hòn bi dao động trong một giếng. Với $E > 0$ nó là một đường cong đóng bao quanh cả ba điểm cân bằng: hòn bi lăn qua đỉnh gồ từ giếng này sang giếng kia rồi quay lại. Mức $E = -\frac14$ gồm hai tâm.
4. Chương trình cho cùng một hình. Khi có lực cản, các quỹ đạo đóng mở ra thành các đường xoắn ốc kết thúc tại các điểm tiêu $(\pm 1, 0)$, và hình số tám vỡ thành bốn đường phân lưu của @fig:phpl-duffing.
:::

::: solution exr:phpl-lv-averages
1. Ở đây $a = 4$, $b = 2$, $c = 3$, $d = 1$, nên $\mathbf{p} = (3, 2)$ và $H(x, y) = x - 3 \log x + 2 y - 4 \log y$.
2. Theo @thm:phpl-lotka-volterra các giá trị trung bình là $c/d = 3$ và $a/b = 2$ với mọi chu trình, vì chứng minh chỉ dùng việc $\log x$ và $\log y$ trở về giá trị cũ sau một chu kỳ.
3. Ma trận Jacobi tại $\mathbf{p}$ là $\begin{pmatrix} 4 - 2y & -2x \\ y & x - 3 \end{pmatrix} = \begin{pmatrix} 0 & -6 \\ 2 & 0 \end{pmatrix}$, với các trị riêng $\pm i\sqrt{12}$. Các chu trình nhỏ có chu kỳ gần $2\pi / \sqrt{12} = 1.8138$. Chu trình đi qua $(4, 2)$ có chu kỳ $1.8259$, tính bằng Runge-Kutta.
4. $\frac1T \int_0^T \frac{x'}{x} \, dt = \frac{\log x(T) - \log x(0)}{T} = 0$, và $\frac{x'}{x} = 4 - 2y$. Vậy $4 - 2 \cdot \frac1T \int_0^T y \, dt = 0$, và giá trị trung bình của $y$ là $2$.
:::

::: solution exr:phpl-dulac-find
1. $\operatorname{div} \mathbf{f} = \frac{\partial y}{\partial x} + \frac{\partial}{\partial y}(-x - y + x^2 + y^2) = -1 + 2y$. Nó đổi dấu trên đường thẳng $y = \frac12$, nên $B = 1$ không phải là hàm Dulac trên mặt phẳng.
2. $\operatorname{div}(e^{kx} \mathbf{f}) = k e^{kx} y + e^{kx}(-1 + 2y) = e^{kx}\big( (k + 2) y - 1 \big)$. Với $k = -2$ biểu thức này bằng $-e^{-2x} < 0$ ở mọi nơi.
3. Vậy $B = e^{-2x}$ là một hàm Dulac trên mặt phẳng, và không có quỹ đạo đóng nào theo @thm:phpl-dulac. Các điểm cân bằng là $(0, 0)$ và $(1, 0)$. Ma trận Jacobi $\begin{pmatrix} 0 & 1 \\ -1 + 2x & -1 + 2y \end{pmatrix}$ có vết $-1$ và định thức $1$ tại $(0, 0)$, với các trị riêng $\frac{-1 \pm i\sqrt3}{2}$, một điểm tiêu ổn định. Tại $(1, 0)$ định thức là $-1$, một điểm yên ngựa.
:::

::: solution exr:phpl-small-period
1. Với $e = \frac12 \omega^2 a^2$, @eq:phpl-period cho $T = 2 \int_{-a}^a \frac{dx}{\omega \sqrt{a^2 - x^2}} = \frac{2}{\omega} \big[ \arcsin \frac{x}{a} \big]_{-a}^{a} = \frac{2\pi}{\omega}$.
2. Với $e = \frac14 a^4$, ta có $2(e - V) = \frac12 (a^4 - x^4)$, và $x = a u$ cho $T = 2 \int_{-a}^a \frac{\sqrt2 \, dx}{\sqrt{a^4 - x^4}} = \frac{2\sqrt2}{a} \int_{-1}^1 \frac{du}{\sqrt{1 - u^4}} = \frac{4\sqrt2}{a} \int_0^1 \frac{du}{\sqrt{1 - u^4}}$. Tích phân bằng $1.3110$, nên $T = 7.4163 / a$. Chu kỳ của các dao động nhỏ dần tới $\infty$.
3. Lấy $V(0) = 0$. Khi đó $2V(x) = x^2 q(x)$ với $q(x) = 2 \int_0^1 (1 - s) V''(s x) \, ds$, hàm này thuộc lớp $C^1$ với $q(0) = \omega^2$. Vậy $w(x) = x \sqrt{q(x)}$ thuộc lớp $C^1$ gần $0$, với $w'(0) = \omega$ và $w^2 = 2V$. Giả sử quỹ đạo với năng lượng $e$ quay lại tại $a_- < 0 < a_+$. Phép thế $w(x) = \sqrt{2e} \sin\varphi$ cho $dx = \sqrt{2e} \cos\varphi \, d\varphi / w'(x)$ và $\sqrt{2e - w^2} = \sqrt{2e} \cos\varphi$, nên
$$ T = 2 \int_{-\pi/2}^{\pi/2} \frac{d\varphi}{w'(x(\varphi))} . $$
Khi $a \to 0$ thì $e \to 0$ và $x(\varphi) \to 0$ đều, nên $T \to 2\pi / w'(0) = 2\pi / \omega$. Trong phần 2 thì $V''(0) = 0$, nên giả thiết không thỏa mãn, và giới hạn $\infty$ chính là điều mà $2\pi/\omega$ gợi ý khi $\omega = 0$.
:::

::: solution exr:phpl-index-higher
1. Trên đường tròn đơn vị $\bar z^2 = e^{-2 i \varphi}$, có góc $-2\varphi$ thay đổi một lượng $-4\pi$. Chỉ số là $-2$.
2. $z^n = e^{i n \varphi}$ có chỉ số $n$, và $\bar z^n$ có chỉ số $-n$. Vậy mọi số nguyên đều là chỉ số của một điểm cân bằng nào đó.
3. $\mathbf{f}(\cos\varphi, \sin\varphi) = (\cos^2\varphi, -\sin\varphi)$ có thành phần thứ nhất $\ge 0$, và nó bằng $(0, \mp 1)$ chỉ tại $\varphi = \pm\frac{\pi}{2}$. Vậy góc của nó ở trong $[-\frac{\pi}{2}, \frac{\pi}{2}]$, và độ thay đổi của góc là $0$. Chỉ số là $0$. Gần $\mathbf{0}$, trường hướng sang phải ở mọi nơi ngoài trục $y$, và hướng về phía trục $x$. Bên trái các quỹ đạo đi vào như tại một điểm nút, và bên phải chúng rời đi như tại một điểm yên ngựa: điểm này là một điểm yên-nút.
4. Với $n \ge 2$ và trong phần 3, $\det D\mathbf{f}(\mathbf{0}) = 0$, nên @prop:phpl-index-types không áp dụng được. Với $n = 1$ các định thức là $1$ và $-1$, và các chỉ số khớp với mệnh đề đó.
:::

::: solution exr:phpl-lienard
1. $\operatorname{div} \mathbf{f} = -g(x) < 0$, nên $B = 1$ là một hàm Dulac trên mặt phẳng, và @thm:phpl-dulac loại trừ các quỹ đạo đóng.
2. Điểm cân bằng duy nhất là $\mathbf{0}$, nên theo @thm:phpl-orbit-encloses một quỹ đạo đóng bao quanh nó. Độ phân kỳ là $1 - 3y^2$, dương trên dải $|y| < 1/\sqrt3$. Dải này lồi, nên phần bên trong của mọi đường cong đóng đơn trong dải đều nằm trong dải, và @thm:phpl-dulac với $B = 1$ cho thấy không có quỹ đạo đóng nào nằm trong dải.
3. Lấy đạo hàm phương trình Rayleigh. Vì $\big( (1 - x'^2) x' \big)' = (1 - 3x'^2) x''$, hàm $v = x'$ thỏa mãn $v'' - (1 - 3v^2) v' + v = 0$. Với $u = \sqrt3 \, v$ đây là $u'' - (1 - u^2) u' + u = 0$, phương trình van der Pol với $\mu = 1$.
:::

::: solution exr:phpl-compute
1. Với con lắc tắt dần, các điểm cân bằng là $(k\pi, 0)$. Ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ -\cos x & -\frac12 \end{pmatrix}$. Tại $(2k\pi, 0)$ các trị riêng là $-\frac14 \pm 0.9682 i$, các điểm tiêu ổn định. Tại $((2k + 1)\pi, 0)$ chúng là $0.7808$ và $-1.2808$, các điểm yên ngựa, với các vectơ riêng $(1, 0.7808)$ và $(1, -1.2808)$.
2. Các đường đẳng khuynh không là $y = 0$ với $x'$ và $y = -2 \sin x$ với $y'$. Các đường phân lưu không ổn định của điểm yên ngựa $(\pi, 0)$ kết thúc tại các điểm tiêu $(0, 0)$ và $(2\pi, 0)$: năng lượng $\frac12 y^2 - \cos x$ bắt đầu bằng $1$ trên chúng và giảm dần, nên chúng không thể tới điểm yên ngựa kế tiếp. Các đường phân lưu ổn định đi vào từ phía trên bên trái và từ phía dưới bên phải. Mỗi quỹ đạo kết thúc tại điểm tiêu của dải nằm giữa hai đường phân lưu ổn định liền kề của các điểm yên ngựa.
3. `Index` cho $1$ với một đường tròn bán kính $0.5$ quanh mỗi điểm tiêu và $-1$ quanh mỗi điểm yên ngựa.
4. Đường phân lưu ổn định của $(\pi, 0)$ đi vào từ phía trên bên trái cắt trục $y$ tại $y = 3.0885$. Bên dưới nó, các quỹ đạo đi qua $(0, y_0)$ xoắn ốc vào $(0, 0)$, bên trên nó chúng vượt qua $x = \pi$ và xoắn ốc vào $(2\pi, 0)$. Vậy con lắc quay qua đỉnh khi $y_0 > 3.0885$, so với $y_0 > 2$ khi không có ma sát.
:::

::: solution exr:phpl-lean
Viết $H(t) = \frac12 y(t)^2 - \cos x(t)$. Quy tắc lũy thừa cho đạo hàm $2 y(t) \cdot (-\sin x(t)) / 2$ của số hạng thứ nhất, và quy tắc dây chuyền cho đạo hàm $-\sin x(t) \cdot y(t)$ của $\cos x(t)$. Hiệu của chúng là $0$, điều mà `simp` và `ring` kiểm tra. Một hàm trên $\mathbb{R}$ có đạo hàm $0$ ở mọi nơi là hàm hằng, `is_const_of_deriv_eq_zero`. Tệp đã được kiểm tra với Mathlib.

```lean
open Real

theorem pendulum_energy_deriv (x y : ℝ → ℝ) (t : ℝ)
    (hx : HasDerivAt x (y t) t) (hy : HasDerivAt y (-Real.sin (x t)) t) :
    HasDerivAt (fun s => y s ^ 2 / 2 - Real.cos (x s)) 0 t := by
  have h := ((hy.pow 2).div_const 2).sub hx.cos
  convert h using 1
  simp
  ring

theorem pendulum_energy_const (x y : ℝ → ℝ)
    (hx : ∀ t, HasDerivAt x (y t) t) (hy : ∀ t, HasDerivAt y (-Real.sin (x t)) t) (t : ℝ) :
    y t ^ 2 / 2 - Real.cos (x t) = y 0 ^ 2 / 2 - Real.cos (x 0) := by
  have h : ∀ s, HasDerivAt (fun s => y s ^ 2 / 2 - Real.cos (x s)) 0 s :=
    fun s => pendulum_energy_deriv x y s (hx s) (hy s)
  exact is_const_of_deriv_eq_zero (fun s => (h s).differentiableAt) (fun s => (h s).deriv) t 0
```
:::

::: solution exr:phpl-lv-logistic
1. Trong $Q$, $y' = 0$ đòi hỏi $x = c/d$, và khi đó $x' = 0$ đòi hỏi $a - e c/d - b y = 0$. Vậy $\mathbf{p} = (x^*, y^*)$ với $x^* = c/d$ và $y^* = \frac{a d - c e}{b d} > 0$.
2. Vì $a = e x^* + b y^*$ và $c = d x^*$, hệ là $x' = x\big( -e(x - x^*) - b(y - y^*) \big)$, $y' = d \, y (x - x^*)$. Vậy
$$ \frac{d}{dt} H = d \Big( 1 - \frac{x^*}{x} \Big) x' + b \Big( 1 - \frac{y^*}{y} \Big) y' = -d e (x - x^*)^2 - d b (x - x^*)(y - y^*) + b d (y - y^*)(x - x^*) , $$
và biểu thức này bằng $-d e (x - x^*)^2$.
3. $H$ là tổng của một hàm theo $x$ và một hàm theo $y$, mỗi hàm dần tới $\infty$ tại $0$ và tại $\infty$. Vậy tập $K = \{ H \le H(x(0), y(0)) \}$ là một tập con compact của $Q$. Theo phần 2, $H$ không tăng, nên nghiệm ở lại trong $K$ với $t \ge 0$, và @thm:exu-blowup cho thấy nó tồn tại với mọi $t \ge 0$.
4. Dọc theo một quỹ đạo đóng với chu kỳ $T$, $0 = H(T) - H(0) = -d e \int_0^T (x - x^*)^2 \, dt$, nên $x \equiv x^*$. Khi đó $x' = 0$ cho $y \equiv y^*$, và quỹ đạo là điểm cân bằng, chứ không phải một quỹ đạo đóng.
:::

::: solution exr:phpl-fta
1. Trên $|z| = R$ với $R > 1$, $|p(z) - z^n| \le \sum_{k < n} |a_k| R^k \le R^{n-1} \sum_{k < n} |a_k| < R^n = |z^n|$.
2. Theo phần 1, các trường $p$ và $z^n$ không bao giờ ngược hướng nhau trên đường tròn, nên chúng có cùng chỉ số theo phần 2 của @thm:phpl-index-homotopy. Chỉ số của $z^n$ là $n$, vì $(R e^{i\varphi})^n$ có góc $n\varphi$.
3. Chỉ số $n$ khác $0$, nên $p$ có một không điểm trong đĩa bán kính $R$ theo @cor:phpl-index-disc.
4. Các không điểm là $\pm i$. Xem như một ánh xạ của mặt phẳng, $z \mapsto p(z)$ có tại $z_0$ ma trận Jacobi của phép nhân với $p'(z_0)$, với định thức $|p'(z_0)|^2 = |2 z_0|^2 = 4 > 0$. Vậy cả hai không điểm đều có chỉ số $+1$, và tổng $2$ của chúng là chỉ số $n = 2$ của đường tròn lớn.
:::

::: solution exr:phpl-orbit-count
1. Cho $\Gamma$ có chu kỳ $T$, và đặt $\gamma(s) = \mathbf{x}(-sT)$. Khi đó $\gamma$ chạy ngược chiều kim đồng hồ, và $\mathbf{f}(\gamma(s)) = \mathbf{x}'(-sT) = -\gamma'(s)/T$. Nhân một đường cong với $-1$ không làm thay đổi số vòng quấn của nó, nên $I_{\mathbf{f}}(\gamma)$ là số vòng quấn của $\gamma'$, bằng $1$ theo @lem:phpl-hopf.
2. Theo @thm:phpl-orbit-encloses các chỉ số bên trong có tổng bằng $1$, và mỗi chỉ số là $\pm 1$ theo @prop:phpl-index-types. Vậy $n_+ - n_- = 1$, và $n_+ + n_- = 2 n_- + 1$ là số lẻ.
3. Các tâm $(\pm 1, 0)$ có chỉ số $+1$ và điểm yên ngựa $(0, 0)$ có chỉ số $-1$. Một quỹ đạo đóng bao quanh đúng một tâm và không gì khác, hoặc bao quanh cả ba điểm cân bằng. Đó là các quỹ đạo với $E < 0$ và với $E > 0$ trong @exr:phpl-duffing-hand.
4. Các điểm cân bằng là $(\pm 1, 0)$. Tại $(1, 0)$ ma trận Jacobi là $\operatorname{diag}(2, -2)$, một điểm yên ngựa có chỉ số $-1$. Tại $(-1, 0)$ nó là $\operatorname{diag}(-2, -2)$, một điểm nút có chỉ số $+1$. Vậy một quỹ đạo đóng sẽ phải bao quanh $(-1, 0)$ chứ không bao quanh $(1, 0)$. Nhưng trên đường thẳng $x = -1$ trường là $(0, -2y)$, nên đường thẳng này gồm các quỹ đạo, và một quỹ đạo đóng quanh $(-1, 0)$ sẽ phải cắt nó. Vậy không có quỹ đạo đóng nào. Trực tiếp hơn: $x$ tự nó là nghiệm của $x' = x^2 - 1$, nên nó đơn điệu và không thể tuần hoàn trừ khi nó là hằng.
:::

::: solution exr:phpl-dulac-annulus
1. Cho $\Gamma \subset D$ là một quỹ đạo đóng. Đĩa đóng $\lVert \mathbf{x} - \mathbf{c} \rVert \le r_1$ liên thông và không gặp $\Gamma$, nên nó nằm bên trong hoặc bên ngoài $\Gamma$. Tập $\lVert \mathbf{x} - \mathbf{c} \rVert \ge r_2$ liên thông, không bị chặn và không gặp $\Gamma$, nên nó nằm bên ngoài. Nếu đĩa cũng nằm bên ngoài, thì phần bên trong của $\Gamma$ sẽ nằm trong $D$, và chứng minh của @thm:phpl-dulac trên phần bên trong của $\Gamma$ sẽ cho một mâu thuẫn. Vậy đĩa nằm bên trong $\Gamma$.
2. Cho $\Gamma_1 \ne \Gamma_2$ là các quỹ đạo đóng trong $D$. Chúng rời nhau, và theo phần 1 cả hai đều bao quanh lỗ, nên chúng giới hạn một hình vành khăn $A \subset D$. Định lý Green trên $A$ cho
$$ \iint_A \operatorname{div}(B\mathbf{f}) \, dx \, dy = \pm \oint_{\Gamma_1} B (f \, dy - g \, dx) \pm \oint_{\Gamma_2} B (f \, dy - g \, dx) . $$
Dọc theo một quỹ đạo thì $dx = f \, dt$ và $dy = g \, dt$, nên $f \, dy - g \, dx = 0$ và vế phải bằng $0$. Hàm dưới dấu tích phân ở vế trái liên tục, có một dấu và không đồng nhất bằng $0$ trên tập mở $A$, nên vế trái khác $0$, mâu thuẫn.
3. Một quỹ đạo đóng trong $r > 1/\sqrt2$ là compact, nên nó nằm trong một hình vành khăn $1/\sqrt2 < r < r_2$. Ở đó $\operatorname{div} \mathbf{f} = 2 - 4r^2 < 0$, nên $B = 1$ là một hàm Dulac, và theo phần 2 hình vành khăn có nhiều nhất một quỹ đạo đóng. Đường tròn đơn vị là một quỹ đạo như vậy.
:::

::: solution exr:phpl-hopf
1. Ngoài đường chéo và ngoài $(0, 1)$, $F$ liên tục, vì $\gamma$ đơn ánh trên $[0, 1)$ nên $\gamma(t) \ne \gamma(s)$. Gần một điểm $(s_0, s_0)$, $\gamma(t) - \gamma(s) = \int_s^t \gamma'(u) \, du = (t - s)\big( \gamma'(s_0) + o(1) \big)$, nên $F(s, t) \to \gamma'(s_0)/\lVert \gamma'(s_0) \rVert$. Gần $(0, 1)$ dùng tính tuần hoàn: $\gamma(t) - \gamma(s) = \gamma(t - 1) - \gamma(s) = (t - 1 - s)\big( \gamma'(0) + o(1) \big)$ với $t - 1 - s < 0$, nên $F \to -\gamma'(0)/\lVert \gamma'(0) \rVert$.
2. Trên đường chéo $F(s, s) = \gamma'(s)/\lVert \gamma'(s) \rVert$, có cùng số vòng quấn với $\gamma'$. Gọi $\alpha$ là đường đi theo đường chéo và $\beta$ là đường đi dọc theo hai cạnh. Chạy $\alpha$ rồi chạy $\beta$ theo chiều ngược lại; đây là một đường cong đóng $\sigma$ trong $T$. Phép đồng luân $\lambda \sigma$, $0 \le \lambda \le 1$, ở trong tập lồi $T$ và kết thúc tại đường cong hằng $(0, 0)$. Theo @thm:phpl-index-homotopy, số vòng quấn của $F \circ \sigma$ quanh $\mathbf{0}$ bằng số vòng quấn của một đường cong hằng, tức là $0$. Vậy độ thay đổi của góc dọc theo $\alpha$ và dọc theo $\beta$ bằng nhau.
3. $F(0, t)$ là hướng từ điểm thấp nhất $\gamma(0)$ tới $\gamma(t)$, nên tọa độ thứ hai của nó $\ge 0$. Nó bắt đầu tại $\gamma'(0)/\lVert \gamma'(0) \rVert = (1, 0)$ và kết thúc tại $F(0, 1) = (-1, 0)$. Một góc liên tục trong nửa mặt phẳng trên đóng thay đổi đúng một lượng $\pi$. Trên cạnh thứ hai, $F(s, 1) = (\gamma(0) - \gamma(s))/\lVert \gamma(0) - \gamma(s) \rVert$ có tọa độ thứ hai $\le 0$ và chạy từ $(-1, 0)$ tới $F(1, 1) = (1, 0)$: lại một lượng thay đổi $\pi$. Tổng là $2\pi$, nên số vòng quấn là $1$.
4. Nếu $\gamma$ chạy theo chiều kim đồng hồ, thì $\tilde\gamma(s) = \gamma(1 - s)$ chạy ngược chiều kim đồng hồ và có số vòng quấn $1$. Vì $\tilde\gamma'(s) = -\gamma'(1 - s)$ chạy qua các hướng của $\gamma'$ theo chiều ngược lại, quay đi một góc $\pi$, nên số vòng quấn của $\gamma'$ là $-1$.
:::

::: solution exr:phpl-volterra-paper
1. Các phương trình của Volterra là $x' = x(a - b y)$ cho con mồi và $y' = y(-c + d x)$ cho vật săn mồi. Ở đây $a$ là tốc độ tăng trưởng của con mồi khi không có vật săn mồi, $c$ là tốc độ tử vong của vật săn mồi khi không có con mồi, và $b$, $d$ là các tốc độ gặp nhau.
2. Định luật chu trình tuần hoàn nói rằng các quần thể biến thiên tuần hoàn, với chu kỳ chỉ phụ thuộc vào các hằng số và các giá trị ban đầu. Định luật bảo toàn các giá trị trung bình nói rằng các giá trị trung bình trên một chu kỳ không phụ thuộc vào các giá trị ban đầu. Chúng là khẳng định thứ nhất của @thm:phpl-lotka-volterra và @eq:phpl-lv-averages.
3. Hệ mới là $x' = x(a - \varepsilon - b y)$, $y' = y(-c - \varepsilon + d x)$, lại có dạng của @def:phpl-lotka-volterra, với $a - \varepsilon > 0$ và $c + \varepsilon$ thay cho $a$ và $c$. Theo @eq:phpl-lv-averages các giá trị trung bình là $(c + \varepsilon)/d$ và $(a - \varepsilon)/b$.
4. Trong chiến tranh $\varepsilon$ nhỏ hơn. Theo phần 3, giá trị trung bình của vật săn mồi tăng lên và của con mồi giảm xuống, nên tỉ lệ vật săn mồi trong sản lượng đánh bắt tăng lên, như D'Ancona đã nhận thấy.
:::

::: solution exr:phpl-lotka-paper
1. Vật chủ của Lotka đóng vai con mồi $x$ và ký sinh trùng đóng vai vật săn mồi $y$. Hằng số $a$ là tốc độ tăng của vật chủ khi không có ký sinh trùng, $c$ là tốc độ giảm của ký sinh trùng khi không có vật chủ. Hằng số $b$ là tốc độ ký sinh trùng tiêu diệt vật chủ, và $d$ là tốc độ vật chủ nuôi ký sinh trùng.
2. Tách biến cho $\frac{a - b y}{y} \, dy = \frac{-c + d x}{x} \, dx$. Lấy tích phân được $a \log y - b y = -c \log x + d x + \text{const}$, tức là $H(x, y) = \text{const}$.
3. Với $x = c/d + u$ và $y = a/b + v$, các phương trình tuyến tính là $u' = -\frac{b c}{d} v$ và $v' = \frac{a d}{b} u$. Vậy $u'' = -a c \, u$, với chu kỳ $2\pi / \sqrt{a c}$.
4. Với @ex:phpl-lv-numbers, $a c = 2$ và $2\pi/\sqrt2 = 4.4429$. Các chu kỳ từ $4.4455$ đến $5.3754$ tăng theo kích thước của chu trình, nên chu kỳ của các dao động nhỏ chỉ là giới hạn với các chu trình nhỏ.
:::
