---
title: Lời giải
source: content/N10-dynamical-systems/06-circle-homeomorphisms/solutions.md
source_hash: "c4271afc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rotn-homeomorphisms
1. Chỉ phép nâng thứ hai. Đạo hàm của $x + \frac12 \sin 2\pi x$ là $1 + \pi \cos 2\pi x$, bằng $1 - \pi < 0$ tại $x = \frac12$, nên ánh xạ không tăng. Đạo hàm của $x + \frac{1}{2\pi} \cos 2\pi x$ là $1 - \sin 2\pi x \ge 0$, chỉ triệt tiêu tại các điểm $\frac14 + k$, nên ánh xạ tăng, và nó giao hoán với phép tịnh tiến một đoạn $1$. Ánh xạ $2x$ có bậc $2$.
2. $F(2) = F(0) + 2 = 2.3$, và $F^{-1}(1.3) = 1$, vì $F(1) = F(0) + 1 = 1.3$.
3. $F_{\omega, 1}(0) = \omega$, nên $f_{\omega, 1}(0) = 0$ đúng khi $\omega$ là một số nguyên.
:::

::: answer chk:rotn-rotation-number
1. $F^n(x) - x = 3.25 n$, nên $\rho(F) = 3.25$, và số quay của ánh xạ đường tròn là $\frac14$.
2. Theo @eq:rotn-error với $x = 0$, $|41.7 - 100 \rho(F)| < 1$, nên $0.407 < \rho(F) < 0.427$.
3. $(F^k)^n(x) - x = F^{kn}(x) - x$, nên $\big( (F^k)^n(x) - x \big)/n = k \cdot \big( F^{kn}(x) - x \big)/(kn)$, và biểu thức này dần tới $k \rho(F)$.
:::

::: answer chk:rotn-rational
1. Theo @thm:rotn-rational nó là $p/6$ tối giản, nên bằng $\frac16$ hoặc $\frac56$ theo modulo $1$.
2. Không. Một điểm bất động cho $\rho = 0 = 0/1$, và khi đó mọi điểm tuần hoàn đều có chu kỳ nguyên tố $1$.
3. Điểm $x_j$ nằm ở vị trí của $3j/7 \bmod 1$ đối với phép quay. Điểm theo sau $0$ là $\frac17$, và $3j \equiv 1 \pmod 7$ cho $j = 5$. Vậy $x_5$ theo sau $x_0$.
:::

::: answer chk:rotn-irrational
1. Không. Số $\sqrt2 - 1$ vô tỉ, và theo @thm:rotn-rational một ánh xạ như vậy không có điểm tuần hoàn nào.
2. Một phép liên hợp $h$ với $h \circ f = R_\rho \circ h$ biến quỹ đạo của $x$ thành quỹ đạo của $h(x)$, quỹ đạo này trù mật theo @thm:orb-irrational-rotation. Phép đồng phôi $h^{-1}$ biến một tập trù mật thành một tập trù mật.
3. Theo @thm:rotn-poincare, $\omega(x) = \Omega$, tập Cantor còn lại khi bỏ đi các cung $I_n$. Bản thân điểm $x$ không thuộc tập này.
:::

::: answer chk:rotn-denjoy
1. $F'(x) = 1 + \frac12 \cos 2\pi x$ giảm từ $\frac32$ tại $x = 0$ xuống $\frac12$ tại $x = \frac12$ rồi tăng trở lại $\frac32$. Vậy $\log F'$ giảm $\log 3$ và tăng $\log 3$, và $V = 2 \log 3 = 2.197$.
2. Ví dụ này có một khoảng lang thang, nên theo định lý thì $\log f'$ không thể có biến phân bị chặn. Nói riêng, ngay cả phiên bản $C^1$ cũng không thuộc lớp $C^2$. Phiên bản affine thậm chí không khả vi tại các đầu mút của các cung $I_n$.
3. Không. Nó là một phép đồng phôi, nhưng $F_{\omega, 1}'(\frac12) = 0$, nên ánh xạ ngược của nó không khả vi tại $f(\frac12)$.
:::

::: answer chk:rotn-staircase
1. Độ dời $F(x) - x = \omega + \frac{1}{4\pi} \sin 2\pi x$ nhận mọi giá trị trong $[\omega - \frac{1}{4\pi}, \omega + \frac{1}{4\pi}]$. Vậy $f$ có một điểm bất động đúng khi khoảng này chứa một số nguyên, tức là khi $\omega$ cách một số nguyên không quá $1/4\pi = 0.0796$: $\omega \in [0, 0.0796] \cup [0.9204, 1)$.
2. Với $K = 0$, $\rho(\omega) = \omega$ tăng chặt, nên nó không hằng trên khoảng nào.
3. $F_{\omega + 1, 1} = F_{\omega, 1} + 1$, nên $\rho(\omega + 1) = \rho(\omega) + 1$. Giá trị $\frac32$ được nhận trên $[1.4630, 1.5370]$.
:::

::: answer chk:rotn-link-t1
1. Các thương riêng $a_1 = 1$, $a_2 = 2$, $a_3 = 1$, $a_4 = 2$, $a_5 = 1$ cho $q_1 = 1$, $q_2 = 3$, $q_3 = 4$, $q_4 = 11$ và $q_5 = 15$. Vậy năm thời điểm trở về gần nhất đầu tiên là $1, 3, 4, 11, 15$, với $\| q\rho \| = 0.268$, $0.196$, $0.072$, $0.053$ và $0.019$.
2. Quỹ đạo $(x_0 + t, y_0 + 2t/5)$ trở về điểm xuất phát lần đầu tại $t = 5$. Vậy nó quấn $5$ vòng theo hướng $x$ và hai vòng theo hướng $y$.
3. Một: cả ba cung đều có độ dài $\frac13$.
:::

## Bài tập

::: solution exr:rotn-rotation-of-rotation
1. $F'(x) = 1 + 8\pi\varepsilon \cos 8\pi x \ge 1 - 8\pi\varepsilon \ge 0$, với nhiều nhất hữu hạn không điểm trong $[0, 1]$, nên $F$ tăng, và $F(x + 1) = F(x) + 1$. Theo @lem:rotn-lift nó là phép nâng của một đồng phôi đường tròn. Vì $\sin(8\pi x + 2\pi) = \sin 8\pi x$, ta có $F(x + \frac14) = x + \frac12 + \varepsilon \sin 8\pi x = F(x) + \frac14$.
2. $F(0) = \frac14$, và theo phần 1, $F(\frac14) = \frac12$, $F(\frac12) = \frac34$ và $F(\frac34) = 1$. Vậy $F^4(0) = 1$, $F^{4n}(0) = n$, và $\rho(F) = \frac14$.
3. Đặt $G(x) = F(x) - \frac14 = x + \varepsilon \sin 8\pi x$. Theo phần 1, $F$ là $G$ tiếp theo là phép tịnh tiến một đoạn $\frac14$, phép này giao hoán với $G$, nên $F^4(x) = G^4(x) + 1$. Ánh xạ $G$ giữ cố định $0$ và $\frac18$, tăng, và có $G(x) > x$ trên $(0, \frac18)$. Vậy nó biến $(0, \frac18)$ vào chính nó, và $G^4(\frac{1}{16}) > \frac{1}{16}$. Do đó $F^4(\frac{1}{16}) \ne \frac{1}{16} + 1$, và theo @thm:rotn-rational điểm này không tuần hoàn. Mọi điểm đều tuần hoàn với $R_{1/4}$, và một phép liên hợp biến điểm tuần hoàn thành điểm tuần hoàn (@thm:orb-conjugacy-keeps), nên $f$ không liên hợp với $R_{1/4}$.
:::

::: solution exr:rotn-sine-lift
1. $F'(x) = 1 + 0.2\pi \cos 2\pi x \ge 1 - 0.2\pi > 0$ và $F(x + 1) = F(x) + 1$, nên $F$ là phép nâng của một đồng phôi đường tròn. Các điểm bất động trong $[0, 1)$ là nghiệm của $\sin 2\pi x = 0$: chúng là $0$ và $\frac12$.
2. $F'(0) = 1 + 0.2\pi = 1.628$, nên $0$ đẩy, và $F'(\frac12) = 1 - 0.2\pi = 0.372$, nên $\frac12$ hút.
3. Một điểm bất động cho $\rho(F) = 0$. Trên $(0, \frac12)$, $F(x) > x$, và $F$ biến khoảng này vào chính nó, nên quỹ đạo của mỗi $x$ như vậy tăng tới một điểm bất động, đó là $\frac12$. Trên $(\frac12, 1)$ các quỹ đạo giảm tới $\frac12$. Vậy $\omega(x) = \{ \frac12 \}$ với $x \ne 0$, và $\omega(0) = \{ 0 \}$. Cả hai đều là quỹ đạo tuần hoàn, như @prop:rotn-rational-limit khẳng định.
:::

::: solution exr:rotn-fixed-point
1. Viết $x_i = F^i(x)$. Khi đó $F^n(x) - x = \sum_{i < n} (F(x_i) - x_i)$ nằm giữa $n \min (F(y) - y)$ và $n \max (F(y) - y)$. Chia cho $n$ và cho $n \to \infty$.
2. Hàm $F(x) - x$ liên tục và có chu kỳ $1$, nên nó đạt giá trị nhỏ nhất $c$ trên $[0, 1]$, và $c > 0$. Theo phần 1, $\rho(F) \ge c > 0$.
3. Nếu $\rho(F) = 0$, thì theo phần 2 không thể có $F(x) > x$ với mọi $x$, và theo cùng lập luận cũng không thể có $F(x) < x$ với mọi $x$. Vậy $F(x) - x$ nhận cả hai dấu, và theo @thm:intermediate-value nó triệt tiêu tại một điểm nào đó.
:::

::: solution exr:rotn-arnold-half
1. Với $k = K/2\pi$, $F_{1/2, K}(0) = \frac12 + k \sin 0 = \frac12$ và $F_{1/2, K}(\frac12) = 1 + k \sin \pi = 1$. Vậy $F^2(0) = 1$, $F^{2n}(0) = n$, và $\rho = \frac12$.
2. $S(F_{\omega, K}(S(x))) = -(-x + \omega - k \sin 2\pi x) = x - \omega + k \sin 2\pi x = F_{-\omega, K}(x)$. Vậy $F_{-\omega, K}^n = S \circ F_{\omega, K}^n \circ S$, và $F_{-\omega, K}^n(x) - x = -\big( F_{\omega, K}^n(-x) - (-x) \big)$. Chia cho $n$: $\rho(F_{-\omega, K}) = -\rho(F_{\omega, K})$. Vì $F_{1 - \omega, K} = F_{-\omega, K} + 1$, @thm:rotn-rotation-number cho $\rho(F_{1 - \omega, K}) = 1 - \rho(F_{\omega, K})$.
3. Theo phần 2, $\rho(F_{1 - \omega, K}) = \frac12$ đúng khi $\rho(F_{\omega, K}) = \frac12$, và $\rho(F_{1 - \omega, K}) = \frac23$ đúng khi $\rho(F_{\omega, K}) = \frac13$. Vậy $(\omega, K) \mapsto (1 - \omega, K)$ biến $T_{1/2}$ lên chính nó và $T_{1/3}$ lên $T_{2/3}$.
:::

::: solution exr:rotn-rotations-conjugate
1. $S(R_\alpha(S^{-1}(x))) = -(-x + \alpha) = x - \alpha$.
2. Ánh xạ $g = h \circ S$ có bậc $(-1)(-1) = 1$, nên nó là một đồng phôi đường tròn, và $h = g \circ S$ vì $S^2 = \mathrm{id}$. Khi đó $h \circ f \circ h^{-1} = g \circ (S \circ f \circ S) \circ g^{-1}$. Ánh xạ $S \circ f \circ S$ có phép nâng $x \mapsto -F(-x)$, phép nâng này tăng và có bậc $1$, và như trong @exr:rotn-arnold-half số tịnh tiến của nó là $-\rho(F)$. Theo @prop:rotn-conjugacy, $\rho(h \circ f \circ h^{-1}) = \rho(S \circ f \circ S) = -\rho(f)$.
3. Một phép đồng phôi của đường tròn có bậc $\pm 1$. Nếu $h \circ R_\alpha \circ h^{-1} = R_\beta$, thì $\beta \equiv \alpha$ theo @prop:rotn-conjugacy khi bậc bằng $1$, và $\beta \equiv -\alpha$ theo phần 2 khi bậc bằng $-1$. Ngược lại, ánh xạ đồng nhất và $S$ cho các phép liên hợp.
:::

::: solution exr:rotn-tongue-half
1. $F(x) = x + \frac12 + \delta + k \sin a$, nên $2\pi F(x) = a + \pi + 2\pi\delta + 2\pi k \sin a$, và $\sin 2\pi F(x) = -\sin(a + 2\pi\delta + 2\pi k \sin a)$. Khi đó $F^2(x) - x - 1 = (F(x) - x - \frac12) + (\delta + k \sin 2\pi F(x)) - \frac12$ cho công thức cần tìm.
2. Đặt $e = 2\pi\delta + 2\pi k \sin a$. Khi đó $\sin(a + e) = \sin a + e \cos a + O(e^2)$, và $k \cdot O(e^2)$ có bậc ba. Vậy $F^2(x) - x - 1 = 2\delta - k e \cos a = 2\delta - 2\pi k\delta \cos a - \pi k^2 \sin 2a$ sai khác các số hạng bậc ba.
3. Nếu $\omega$ nằm trên bậc, biểu thức của phần 2 nhận giá trị $0$, nên $2|\delta| \le 2\pi k |\delta| + \pi k^2 + O(k^3)$, và $\delta = O(k^2)$. Khi đó $2\pi k\delta \cos a = O(k^3)$, và giá trị lớn nhất và nhỏ nhất theo $a$ là $2\delta \pm \pi k^2$ sai khác $O(k^3)$. Theo @eq:rotn-locked, bậc là $|\delta| \le \frac12 \pi k^2 + O(k^3)$, có độ rộng $\pi k^2 = K^2/4\pi$. Tại $K = \frac12$ giá trị này là $0.0199$, gần với giá trị tính được $0.0195$.
:::

::: solution exr:rotn-composition
1. Vì $F$ và $G$ giao hoán, $(F \circ G)^n = F^n \circ G^n$. Đặt $y = G^n(0)$. Khi đó $(F \circ G)^n(0) = (F^n(y) - y) + G^n(0)$, và theo @eq:rotn-error hai số hạng cách $n\rho(F)$ và $n\rho(G)$ không quá $1$. Chia cho $n$.
2. $F'(x) = 1 + 0.3\pi \sin 2\pi x \ge 1 - 0.3\pi > 0$, và tương tự $G' > 0$. Cả hai đều giao hoán với phép tịnh tiến một đoạn $1$. $F$ giữ cố định $0$ và $G$ giữ cố định $\frac12$, nên cả hai có số quay $0$. Bây giờ $F(y) \ge y$ và $G(y) \ge y$ với mọi $y$, nên $F(G(x)) \ge G(x) \ge x$. Dấu bằng đòi hỏi $G(x) = x$, nên $x \in \frac12 + \mathbb{Z}$, và $F(G(x)) = G(x)$, nên $G(x) \in \mathbb{Z}$; hai điều này không thể cùng đúng. Vậy $F(G(x)) > x$ với mọi $x$, và $\rho(F \circ G) > 0$ theo @exr:rotn-fixed-point.
3. Không. Nếu chúng giao hoán, phần 1 sẽ cho $\rho(F \circ G) = 0$.
:::

::: solution exr:rotn-pruefer-zeros
1. @sec:rotn-homeomorphisms chỉ ra rằng $|N(nT) - (F^n(x) - x)| \le 1$, trong đó $x = \theta(0)/\pi$. Chia cho $n$ và dùng @thm:rotn-rotation-number. Giới hạn không phụ thuộc vào $x$, nên nó như nhau với mọi nghiệm.
2. Các nghiệm là $y = A \sin(ct + \varphi)$, với các không điểm cách nhau $\pi/c$. Vậy $N(nT) = ncT/\pi + O(1)$, và $\rho(F) = cT/\pi$.
3. Giả sử $y$ có các không điểm $t_1 < t_2$, và $y > 0$ trên $(t_1, t_2)$, sau khi thay $y$ bằng $-y$ nếu cần. Khi đó $y'(t_1) > 0$, vì $y'(t_1) = 0$ sẽ cho $y \equiv 0$. Trên $(t_1, t_2)$, $(p y')' = -Q y \ge 0$, nên $p y'$ không giảm và luôn dương, và $y$ tăng trên $[t_1, t_2]$. Điều này mâu thuẫn với $y(t_2) = 0$. Vậy $N(t) \le 1$ với mọi $t$, và $\rho(F) = 0$.
:::

::: solution exr:rotn-three-gaps
1. $\rho = 0.41421$, nên $\| \rho \| = 0.4142$, $\| 2\rho \| = 1 - 0.8284 = 0.1716$ và $\| 5\rho \| = 2.0711 - 2 = 0.0711$.
2. Các độ dài là $\{ 0.4142, 0.5858 \}$ với $N = 2$, $\{ 0.1716, 0.4142 \}$ với $N = 3$, $\{ 0.1716, 0.2426, 0.4142 \}$ với $N = 4$, $\{ 0.1716, 0.2426 \}$ với $N = 5$, $\{ 0.0711, 0.1716, 0.2426 \}$ với $N = 6$ và $\{ 0.0711, 0.1716 \}$ với $N = 7$. Có nhiều nhất ba độ dài, và $0.1716 + 0.2426 = 0.4142$ và $0.0711 + 0.1716 = 0.2427$ phù hợp với @prop:rotn-three-distance sai khác sai số làm tròn. Độ dài ngắn nhất là $\| \rho \|$ với $N = 2$, $\| 2\rho \|$ với $3 \le N \le 5$ và $\| 5\rho \|$ với $N = 6, 7$.
3. $\| \rho \| = \rho$ và $\| 2\rho \| = 1 - 2\rho$, nên $\| \rho \| - \| 2\rho \| = 3\rho - 1 = 0.2426$ và $\| \rho \| - 2 \| 2\rho \| = 5\rho - 2 = \| 5\rho \|$. Tổng quát, $q_{k+1}\rho - p_{k+1} = a_{k+1} (q_k \rho - p_k) + (q_{k-1}\rho - p_{k-1})$, và hai số hạng có dấu ngược nhau theo @prop:rotn-closest-returns. Vậy $\| q_{k+1}\rho \| = \| q_{k-1}\rho \| - a_{k+1} \| q_k \rho \|$; ở đây $k = 1$ và $a_2 = 2$.
:::

::: solution exr:rotn-inverse
1. Từ $\pi \circ F = f \circ \pi$ ta được $\pi \circ F^{-1} = f^{-1} \circ \pi$, nên $F^{-1}$ là một phép nâng của $f^{-1}$. Đặt $y = F^{-n}(x)$. Khi đó $F^{-n}(x) - x = -(F^n(y) - y)$, và số này cách $-n\rho(F)$ không quá $1$ theo @eq:rotn-error. Chia cho $n$.
2. $F^{-k} = (F^k)^{-1}$, nên theo phần 1 và câu hỏi thứ ba của @sec:rotn-rotation-number, $\rho(F^{-k}) = -\rho(F^k) = -k\rho(F)$. Chuyển sang đường tròn ta được $\rho(f^{-1}) = -\rho(f)$.
3. $f^n(x) = x$ khi và chỉ khi $x = f^{-n}(x)$. Điều này phù hợp với @thm:rotn-rational, vì $p/q$ và $-p/q$ có cùng mẫu số $q$.
:::

::: solution exr:rotn-staircase-compute
1. Với $K = 1$, `Tongue` cho các độ rộng $0.0740$ với $\frac12$, $0.0306$ với $\frac13$ và $\frac23$, $0.0159$ với $\frac14$ và $\frac34$, và $0.0102$ với $\frac25$ và $\frac35$. Cùng với các bậc của $0$ và $1$, có tổng độ rộng $1/\pi = 0.318$, các bậc với $q \le 5$ lấp đầy $0.524$ của $[0, 1]$, và các bậc với $q \le 8$ lấp đầy $0.577$.
2. Với $K = \frac12$, các bậc của $0$ và $1$ có tổng độ rộng $1/2\pi = 0.159$, bậc của $\frac12$ có độ rộng $0.0195$ và bậc của $\frac13$ có độ rộng $0.0042$. Các bậc với $q \le 5$ lấp đầy $0.191$, và các bậc với $q \le 8$ lấp đầy $0.192$.
3. Tại $K = 1$ tổng tăng chậm theo $q$, và định lý của Świątek nói rằng nó dần tới $1$. Tại $K = \frac12$ các bậc mới hầu như không thêm gì, và tổng vẫn ở xa dưới $1$. Điều này phù hợp với kết quả của Arnold rằng các số quay vô tỉ lấp đầy một tập có độ dài dương khi $K < 1$.
:::

::: solution exr:rotn-lean
Mathlib chứng minh rằng phép tịnh tiến theo $\alpha$ có số tịnh tiến $\alpha$ (`translationNumber_translate`), rằng số tịnh tiến của một lũy thừa là bội tương ứng (`translationNumber_pow`), và rằng phép liên hợp qua một phần tử khả nghịch không làm thay đổi nó (`translationNumber_conj_eq`). Định lý cuối là @prop:rotn-conjugacy cho các phép nâng. Ba định lý có được bằng cách viết lại. Tệp đã được kiểm tra với Mathlib.

```lean
import Mathlib

open CircleDeg1Lift

/-- The lift `x ↦ x + α` of the rotation by `α` has the translation number `α`. -/
theorem tau_translate (α : ℝ) :
    translationNumber (↑(translate (Multiplicative.ofAdd α)) : CircleDeg1Lift) = α :=
  translationNumber_translate α

/-- Its `n`-th power, the lift `x ↦ x + nα`, has the translation number `nα`. -/
theorem tau_translate_pow (α : ℝ) (n : ℕ) :
    translationNumber ((↑(translate (Multiplicative.ofAdd α)) : CircleDeg1Lift) ^ n) = n * α := by
  rw [translationNumber_pow, translationNumber_translate]

/-- A conjugate `h ∘ (x ↦ x + α) ∘ h⁻¹` by an invertible lift still has the number `α`. -/
theorem tau_conj_translate (h : CircleDeg1Liftˣ) (α : ℝ) :
    translationNumber ((h : CircleDeg1Lift) * ↑(translate (Multiplicative.ofAdd α)) * ↑h⁻¹) = α := by
  rw [translationNumber_conj_eq, translationNumber_translate]
```
:::

::: solution exr:rotn-semiconjugate-rho
1. Với $0 \le x < 1$, $H(0) \le H(x) \le H(1) = H(0) + 1$, nên $H(x) - x - H(0)$ nằm trong $[-x, 1 - x]$, và bằng $0$ tại $x = 0$, nên nằm trong $(-1, 1)$. Hàm $H(x) - x$ có chu kỳ $1$, nên cận này đúng với mọi $x$.
2. Bằng quy nạp $H \circ F^n = G^n \circ H$. Đặt $y = H(0)$. Khi đó $G^n(y) - y = H(F^n(0)) - H(0)$, và theo phần 1 số này khác $F^n(0)$ ít hơn $1$. Chia cho $n$: $\rho(G) = \rho(F)$.
3. Có. Phần 2 chỉ dùng tính bị chặn của $H(x) - x$, và một $H$ liên tục với $H(x + 1) = H(x) + 1$ có $H(x) - x$ liên tục và tuần hoàn, nên bị chặn.
:::

::: solution exr:rotn-rational-alternate
1. Nếu $f^q(x) = x$, quy tắc dây chuyền áp dụng cho $f^q \circ f = f \circ f^q$ tại $x$ cho $(f^q)'(f(x)) f'(x) = f'(x) (f^q)'(x)$, và $f'(x) \ne 0$. Đây là @prop:orb-cycle-derivative.
2. Theo @thm:rotn-rational, $\pi(x)$ tuần hoàn đúng khi $F^q(x) = x + p$, tức là $g(x) = 0$. Tại một không điểm, $g'(x) = (F^q)'(x) - 1 \ne 0$, nên không điểm là đơn và $g$ đổi dấu tại đó. Giữa hai không điểm liên tiếp $g$ giữ một dấu, nên nếu $g$ đi lên qua một không điểm thì nó đi xuống qua không điểm tiếp theo, và $g'$ đổi dấu luân phiên.
3. Vì $(f^q)' > 0$, một điểm tuần hoàn là hút khi $0 < (f^q)' < 1$, tức là $g' < 0$, và là đẩy khi $g' > 0$. Theo phần 2 hai loại xen kẽ nhau quanh đường tròn. Vì $g$ có chu kỳ $1$, số không điểm trong $[0, 1)$ là chẵn, một nửa thuộc mỗi loại. Theo phần 1 cả $q$ điểm của một quỹ đạo đều cùng một loại, nên số quỹ đạo hút bằng số quỹ đạo đẩy. Trong @fig:rotn-periodic năm điểm tô đặc và năm điểm rỗng xen kẽ nhau.
:::

::: solution exr:rotn-order
1. $F^{n + q}(x) = F^n(F^q(x)) = F^n(x + p) = F^n(x) + p$. Vậy $F^n(x) + m = F^j(x) + m + \ell p$ với $n = j + \ell q$ và $0 \le j < q$.
2. Ta cũng có $F^q(y) = y + p$, vì $F^q$ giao hoán với $F^j$. Nếu $F^k(y) = y + m$, thì $\pi(y)$ sẽ có chu kỳ $k < q$, điều mà @thm:rotn-rational loại trừ. Giả sử $F^k(y) < y + m$. Vì $F^k$ tăng và giao hoán với các phép tịnh tiến nguyên, $F^{2k}(y) < F^k(y) + m < y + 2m$, và sau $q$ bước $F^{qk}(y) < y + qm$. Nhưng $F^{qk}(y) = y + kp$, nên $kp < qm$. Trường hợp $F^k(y) > y + m$ cũng vậy, với các bất đẳng thức đổi chiều.
3. Theo phần 1, chỉ cần so sánh $F^{j}(x) + m$ và $F^{j'}(x) + m'$ với $0 \le j, j' < q$. Nếu $j = j'$, cả hai vế đều so sánh $m$ và $m'$. Nếu không, áp dụng phần 2 với $y = F^{\min(j, j')}(x)$ và $k = |j - j'|$: nó cho thấy hai điểm so sánh với nhau như $jp/q + m$ và $j'p/q + m'$, và không cặp nào bằng nhau. Điều này cho @eq:rotn-order với $\le$. Đọc các điểm $F^j(x) + m$ theo thứ tự tăng trên một khoảng có độ dài $1$ cho ta thứ tự vòng của các $x_j$, trùng với thứ tự của các điểm $jp/q \bmod 1$.
:::

::: solution exr:rotn-poincare-limit
1. Theo @thm:rotn-poincare, $f$ biến thớ $h^{-1}(t)$ lên $h^{-1}(t + \rho)$, nên nó biến các thớ là cung thành các thớ là cung và biến $E$ lên $E$. Phần trong $J$ của một thớ là cung là một khoảng lang thang, như đã chỉ ra sau chứng minh của @thm:rotn-poincare. Các cung mở này đôi một rời nhau, và mỗi cung chứa một điểm hữu tỉ, nên chỉ có đếm được cung như vậy.
2. Cho $U$ là một cung mở quanh $y$. Vì $y \in \Omega$, $U$ không nằm trong thớ nào, nên $h$ không hằng trên $U$, và vì $h$ liên tục với một phép nâng không giảm, $h(U)$ chứa một cung mở $V$. Quỹ đạo của $h(x)$ dưới $R_\rho$ trù mật, nên $h(f^n(x)) = h(x) + n\rho$ nằm trong $V$ với vô hạn $n \ge 0$. Một điểm $z$ có $h(z)$ trong cung mở $V$ giữa các giá trị của $h$ tại hai đầu của $U$ thì nằm trong $U$, do tính đơn điệu của phép nâng. Vậy $f^n(x) \in U$ với vô hạn $n$, và $y \in \omega(x)$.
3. Cho $z \in E$, nằm trong phần trong $J$ của một thớ là cung. Nếu $f^n(x) \in J$ và $f^m(x) \in J$ với $n < m$, thì $f^{m - n}(J)$ gặp $J$, điều này sai. Vậy quỹ đạo của $x$ đi vào lân cận $J$ của $z$ nhiều nhất một lần, và $z \notin \omega(x)$. Cùng với phần 2, $\omega(x) = \Omega$.
4. $\Omega$ đóng, vì $E$ mở. Cho $y \in \Omega$. Khi đó $y \in \omega(y)$ theo phần 2, và các điểm $f^n(y)$ thuộc $\Omega$, vì $f(E) = E$, và khác $y$, vì không có điểm tuần hoàn nào. Vậy $y$ là giới hạn của các điểm khác của $\Omega$. Nếu $E$ rỗng, $\Omega$ là đường tròn. Nếu không, cho $J \subseteq E$ là một khoảng lang thang và $x \in J$, và giả sử $\Omega$ chứa một cung mở $U$. Theo phần 2, $f^n(x) \in U$ với một $n$ nào đó, nhưng $f^n(x) \in f^n(J) \subseteq E$, tập này rời với $\Omega$. Vậy $\Omega$ có phần trong rỗng.
:::

::: solution exr:rotn-denjoy-source
1. Denjoy giả thiết rằng ánh xạ trở về có đạo hàm với biến phân bị chặn, bị chặn xa $0$, và đó là giả thiết của @thm:rotn-denjoy, vì khi đó $\log f'$ cũng có biến phân bị chặn [@denjoy1932]. Một ánh xạ $C^2$ thỏa mãn điều kiện này, và một ánh xạ $C^1$ có đạo hàm Lipschitz cũng vậy.
2. Ông thổi phồng một quỹ đạo của một phép quay, như trong @prop:rotn-denjoy-example, với các độ dài $\ell_n$ có tổng nhỏ hơn $1$ và có các tỉ số $\ell_{n+1}/\ell_n$ dần tới $1$, chẳng hạn các bội của $1/(n^2 + 1)$. Trên mỗi cung được chèn vào, ông lấy một ánh xạ có đạo hàm bằng $1$ tại cả hai đầu mút và gần tỉ số của các độ dài ở bên trong. Khi đó đạo hàm liên tục tại các điểm của tập Cantor.
3. Trong trường hợp ngoại lệ, Denjoy nói rằng mọi đường cong tích phân đều tích tụ trên một tập đóng duy nhất, tập này cắt đường cong của mặt cắt theo một tập hoàn hảo không có điểm trong. Với ánh xạ trở về, điều này nói rằng $\omega(x)$ là cùng một tập Cantor $\Omega$ với mọi $x$, như trong @exr:rotn-poincare-limit.
:::

::: solution exr:rotn-arnold-source
1. Hình vẽ của Arnold cho thấy các miền có số quay hữu tỉ là các lưỡi bắt đầu từ các điểm $\omega = p/q$ của trục $\varepsilon = 0$ và mở rộng ra khi $\varepsilon$ tăng [@arnold1961]. Gần $\varepsilon = 0$, lưỡi của $p/q$ có độ rộng cỡ $\varepsilon^q$, như @exr:rotn-tongue-half tìm được với $q = 2$.
2. Điều kiện là một điều kiện Diophantus: $|\rho - p/q| \ge c/q^{2 + \tau}$ với mọi phân số, với các hằng số $c, \tau > 0$. Theo ngôn ngữ của @sec:rotn-link-t1, các thương riêng của $\rho$ không được tăng quá nhanh, vì $|\rho - p_k/q_k|$ vào khoảng $1/(a_{k+1} q_k^2)$ theo @thm:cfr-error.
3. Theo nghĩa độ đo: với $\varepsilon$ nhỏ, tập các $\omega \in [0, 1]$ có số quay vô tỉ có độ dài dần tới $1$ khi $\varepsilon \to 0$.
:::
