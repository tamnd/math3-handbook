---
title: Lời giải
source: content/N10-dynamical-systems/13-julia-sets/solutions.md
source_hash: "0f1d08a9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jul-quadratic
1. Ở đây $\alpha = 2$, $\beta = 4$, $\gamma = 1$, nên $c = 2 + 2 - 4 = 0$, và $h(z) = 2z + 2$ cho $h(p(z)) = 4z^2 + 8z + 4 = h(z)^2$.
2. $R = 3$. Khi đó $f(2.5) = 3.25 > R$, còn $2 \mapsto 1 \mapsto -2 \mapsto 1$ bị chặn.
3. $f(-z) = f(z)$, nên các quỹ đạo của $z$ và $-z$ trùng nhau từ bước đầu tiên trở đi.
:::

::: answer chk:jul-examples
1. Với $z^2$: các nghiệm của $z^3 = 1$ khác $1$, tức là $e^{\pm 2\pi i/3}$. Với $z^2 - 2$: các nghiệm của $z^2 + z - 1$, tức là $(-1 \pm \sqrt5)/2$.
2. $w^2 - 3w + 1 = 0$ cho $w = (3 + \sqrt5)/2$; nghiệm kia $(3 - \sqrt5)/2$ là nghịch đảo của nó.
3. $f^n(z) = h(w^{2^n})$ có môđun ít nhất $|w|^{2^n} - |w|^{-2^n}$, đại lượng này dần tới $\infty$.
:::

::: answer chk:jul-basins
1. $f'(0) = 0$, và $\lambda = f'(0) f'(-1) = 0$. Cả hai đều siêu hút.
2. Các điểm bất động là các nghiệm của $z^2 - z + c$, có tổng bằng $1$, nên $2z_1 + 2z_2 = 2$.
3. Quỹ đạo của nó là hằng, nên nó chỉ dần tới một chu trình hút nếu nó nằm trên chu trình đó, và khi đó nó sẽ hút.
:::

::: answer chk:jul-properties
1. $f^{-1}(0) = \{0\}$ với $c = 0$. Với $c = -1$, $f^{-1}(0) = \{1, -1\}$, và $1$ không thuộc tập đó.
2. $P'(0)$ bằng $0$ với $d \ge 2$, trong khi cận là $r^{d-1}$. Với $d = 1$ cả hai vế đều bằng $1$, nên cận là chặt.
3. $\beta = \frac12 + \sqrt{9/4} = 2$. Nếu $z \in [-2, 2]$ thì $z + 2 \in [0, 4]$ và $\pm\sqrt{z + 2} \in [-2, 2]$.
:::

::: answer chk:jul-mandelbrot
1. $c = -2$: $0, -2, 2, 2, \ldots$. $c = i$: $0, i, -1 + i, -i, -1 + i, \ldots$. Cả hai đều bị chặn.
2. Với $c = 0$, $\lambda = 0$. Với $c = -3/4$, $\lambda^2 - 2\lambda - 3 = 0$ cho $\lambda = -1$ (hoặc $3$, ứng với điểm bất động kia).
3. Không, vì $\frac12 > \frac14$. Quỹ đạo $\frac12, 0.75, 1.0625, 1.6289, 3.1533$ rời khỏi $D_2$ ở bước $5$.
:::

::: answer chk:jul-dichotomy
1. $c = i$ nằm trong $M$, nên $K_i$ liên thông. $c = 3i$ thì không, nên $K_{3i}$ là một tập Cantor, và $|3i| = 3$ nằm trong miền của chứng minh.
2. $V_0$ nằm trong nửa mặt phẳng mở $H$ và $V_1$ nằm trong $-H$.
3. Điểm bất động của $G_0$, cũng là điểm bất động của $f$ trong $V_0$.
:::

## Bài tập

::: solution exr:jul-escape-3i
$R = 3$. Khi đó $|f(0)| = |3i| = 3$, không lớn hơn $R$, và $f^2(0) = -9 + 3i$ có môđun $\sqrt{90} = 9.4868 > 3$. Vậy $n = 2$ và $3i \notin M$. Theo @thm:jul-dichotomy, $K_{3i} = J_{3i}$ là một tập Cantor, và vì $3 \ge 2.7247$ nên chứng minh của @thm:jul-cantor bao quát trường hợp này. Với $c = -2.1$, $R = 2.1$, $|f(0)| = 2.1$ không lớn hơn $R$, và $f^2(0) = 4.41 - 2.1 = 2.31 > 2.1$. Vậy lại có $n = 2$, $-2.1 \notin M$ và $K_{-2.1}$ là một tập Cantor. Ở đây $2.1 < 2.368034$, nên chứng minh của @thm:jul-cantor và phần mở rộng của nó trong @exr:jul-cantor-extend không với tới, nhưng @thm:jul-dichotomy thì có.
:::

::: solution exr:jul-orbit-i
$0 \mapsto i \mapsto -1 + i \mapsto -i \mapsto -1 + i$, vì $(-1 + i)^2 = -2i$ và $(-i)^2 = -1$. Quỹ đạo bị chặn, nên $0 \in K_i$ và $i \in M$. Các điểm bất động $z_\pm = \frac12 \pm \sqrt{\frac14 - i}$ có các nhân tử $2z_\pm = 1 \pm \sqrt{1 - 4i}$. Gói Go cho các môđun $2.885147$ và $1.386411$. Cả hai đều vượt quá $1$, nên cả hai điểm bất động đều đẩy và nằm trong $J_i$ theo @prop:jul-repelling.
:::

::: solution exr:jul-fixed-chebyshev
$z^2 - z - 2 = (z - 2)(z + 1)$. Các nhân tử là $f'(2) = 4$ và $f'(-1) = -2$, cả hai có môđun lớn hơn $1$, nên cả hai điểm đều đẩy và nằm trong $J_{-2}$ theo @prop:jul-repelling. $2 = 2\cos 0$ và $-1 = 2\cos(2\pi/3)$; theo góc, $t = 0$ và $t = 2\pi/3$ được giữ cố định bởi $t \mapsto 2t$ sai khác dấu.
:::

::: solution exr:jul-conjugacy
1. @prop:jul-normal-form với $\alpha = 1$, $\beta = a$, $\gamma = b$ cho $h(z) = z + a/2$ và $c = b + a/2 - a^2/4$.
2. $\mu x(1 - x) = -\mu x^2 + \mu x$, nên $\alpha = -\mu$, $\beta = \mu$, $\gamma = 0$, và $c = \mu/2 - \mu^2/4$. Khi đó $h(x) = -\mu x + \mu/2 = \mu(\frac12 - x)$.
3. $\mu$ và $2 - \mu$ cho cùng một $c$. Khi đó $f_\mu$ và $f_{2 - \mu}$ đều liên hợp với $f_c$, nên liên hợp với nhau, qua ánh xạ afin $y = \frac12 - \mu(\frac12 - x)/(2 - \mu)$ với $\mu \ne 0, 2$.
4. $c = 1.6 - 2.56 = -0.96$, và $|c + 1| = 0.04 < 1/4$. Vậy $f_c$ có một chu trình hút chu kỳ $2$, và theo phép liên hợp, ánh xạ logistic với $\mu = 3.2$ cũng vậy, giá trị này nằm giữa $3$ và $1 + \sqrt6$.
:::

::: solution exr:jul-period-two
1. Cả hai vế đều bằng $z^4 + 2cz^2 - z + c^2 + c$.
2. $c = -1$: $z^2 + z = 0$, chu trình $0, -1$. $c = 0$: $z^2 + z + 1 = 0$, chu trình $e^{2\pi i/3}, e^{4\pi i/3}$.
3. Một nghiệm chung của hai nhân tử là một nghiệm của hiệu $2z + 1$ của chúng, nên $z = -\frac12$ và $c = z - z^2 = -3/4$. Tại đó nhân tử thứ hai là $(z + \frac12)^2$, và điểm bất động $-\frac12$ có nhân tử $2 \cdot (-\frac12) = -1$.
4. Với $c = -2$, nhân tử thứ hai là $z^2 + z - 1$, với các nghiệm $(-1 \pm \sqrt5)/2$, khoảng $0.618$ và $-1.618$. Cả hai nằm trong $[-2, 2]$, như @thm:jul-chebyshev đòi hỏi. Theo góc, chúng là $2\cos(2\pi/5)$ và $2\cos(4\pi/5)$, được hoán đổi bởi $t \mapsto 2t$ sai khác dấu.
:::

::: solution exr:jul-disc-boundary
Nhân tử là $4z_1 z_2 = 4(c + 1) = e^{i\theta}$. Các điểm thực là $\theta = 0$, $c = -3/4$, nơi nhân tử bằng $1$ và chu trình nhập vào điểm bất động $-\frac12$, và $\theta = \pi$, $c = -5/4$, nơi nhân tử bằng $-1$ và chu trình nhân đôi thành chu kỳ $4$. Đó là $\mu = 3$ và $\mu = 1 + \sqrt6$ của họ logistic.
:::

::: solution exr:jul-real-steps
Theo chứng minh của @prop:jul-real-line, $x_n \ge n(c - \frac14)$, nên $x_n > 2$ ngay khi $n > 2/(c - \frac14)$. Với $c = 0.26$, cận là $201$ bước, trong khi quỹ đạo cần $30$ bước. Với $c = \frac14 + 10^{-4}$, cận là $20001$ bước, so với $312$. Cận tăng như $1/\varepsilon$ và số bước thực tế tăng như $\pi/\sqrt\varepsilon$. Phần lớn thời gian được dùng gần $x = \frac12$, nơi các bước gần bằng $c - \frac14$.
:::

::: solution exr:jul-cardioid-third
Với $\lambda = e^{2\pi i/3}$, $c = \lambda/2 - \lambda^2/4 = -\frac18 + \frac{3\sqrt3}{8} i = -0.1250 + 0.6495 i$. Con thỏ nằm phía trên điểm này, trong phần của $M$ gắn vào đường tim tại đó (@fig:jul-mandelbrot). Điểm bất động $\alpha$ của nó đã mất tính ổn định, nhưng nhân tử của nó vẫn quay $0.333176$ vòng, gần với $\frac13$. Điều này khớp với ba phần của $K_c$ gặp nhau tại $\alpha$ và được $f$ hoán vị.
:::

::: solution exr:jul-misiurewicz
Theo @exr:jul-orbit-i, quỹ đạo của $0$ đến $-1 + i$ ở bước $2$ rồi luân phiên với $-i$. Nhân tử của chu trình này là $4(-1 + i)(-i) = 4(1 + i)$, có môđun $4\sqrt2 = 5.657$, nên chu trình đẩy. Nếu $f_i$ có một chu trình hút thì quỹ đạo của $0$ sẽ dần tới nó theo @rem:jul-one-cycle. Nhưng quỹ đạo của $0$ ở lại trên một chu trình đẩy.
:::

::: solution exr:jul-escape-sharp
1. Đặt $\varphi(s) = s^2 - s - |c|$, hàm này dương và tăng với $s > r_0$. Nếu $|z| > r_0$ thì $|f(z)| - |z| \ge |z|^2 - |c| - |z| = \varphi(|z|) > 0$. Bằng quy nạp, các môđun tăng ít nhất $\varphi(|z|)$ ở mỗi bước, nên chúng dần tới $\infty$.
2. Nếu $|c| \le 2$ thì $r_0 \le \frac12 + \frac32 = 2$, với dấu bằng chỉ khi $|c| = 2$. Nếu $|c| > 2$ thì $r_0 < |c|$ tương đương với $\frac14 + |c| < (|c| - \frac12)^2$, tức là $|c| > 2$.
3. Với $c = -|c|$, điểm $r_0$ là một điểm bất động thực, vì $r_0^2 - r_0 = |c|$, nên $r_0 \in K_c$.
4. Với $c = i$, $r_0 = \frac12 + \sqrt{5/4} = (1 + \sqrt5)/2$, khoảng $1.618$, nằm khá sâu bên trong $R = 2$.
:::

::: solution exr:jul-chebyshev-cycles
Với $z = 2\cos t$ và $t \in [0, \pi]$, $f^n(z) = z$ nghĩa là $2^n t \equiv \pm t \pmod{2\pi}$, nên $t = 2\pi k/(2^n - 1)$ hoặc $t = 2\pi k/(2^n + 1)$. Trong $[0, \pi]$ có $2^{n-1}$ giá trị loại thứ nhất và $2^{n-1} + 1$ giá trị loại thứ hai, và chỉ $t = 0$ thuộc cả hai loại. Vậy có $2^n$ điểm, là tất cả các nghiệm của $f^n(z) - z$, đa thức có bậc $2^n$. Lấy đạo hàm $f^n(2\cos t) = 2\cos(2^n t)$ cho $(f^n)'(z) = 2^n \sin(2^n t)/\sin t = \pm 2^n$ khi $\sin t \ne 0$. Điểm $z = -2$ không tuần hoàn, và tại $z = 2$ đạo hàm bằng $4^n$. Vậy mọi chu trình đều đẩy, và các góc $2\pi k/(2^n - 1)$ trù mật trong $[0, \pi]$.
:::

::: solution exr:jul-circle-two
Cho $|c| = 2$, nên $R = 2$. Khi đó $|f^2(0)| = |c|\,|c + 1| = 2|c + 1|$, và $|c + 1| \ge |c| - 1 = 1$, với dấu bằng chỉ khi $c$ là một số thực âm, $c = -2$. Với $c \ne -2$, $|f^2(0)| > 2$, và $c \notin M$ theo @thm:jul-mandelbrot-disc. Với $c = -2$, quỹ đạo $0, -2, 2, 2, \ldots$ bị chặn.
:::

::: solution exr:jul-cantor-extend
Giá trị $r$ nhỏ nhất với $r^2 - r \ge |c|$ là $r_* = \frac12 + \sqrt{\frac14 + |c|}$. Điều kiện $r_* < |c| - \frac14$ là $\frac14 + |c| < (|c| - \frac34)^2$, tức là $|c|^2 - \frac52 |c| + \frac{5}{16} > 0$, điều này đúng với $|c| > (5 + 2\sqrt5)/4$. Lấy $r$ bất kỳ trong $[r_*, |c| - \frac14)$. Bước 1 của chứng minh chỉ dùng $r^2 - r \ge |c|$, bước 2 chỉ dùng $r < |c|$, và bước 4 cho $\kappa = 1/(2\sqrt{|c| - r}) < 1$, nên các bước 5 đến 7 vẫn đúng. Với $|c| = 2.5$, $r_* = 2.1583$, và $r = 2.2$ cho $r^2 - r = 2.64 \ge 2.5$ và $\kappa = 1/(2\sqrt{0.3}) = 0.9129$.
:::

::: solution exr:jul-area-compute
Gói Go cho:

| $h$ | $n_{\max} = 100$ | $10^3$ | $10^4$ | phần biên tại $10^4$ |
|---|---|---|---|---|
| $0.01$ | $1.54580$ | $1.51120$ | $1.50660$ | $0.17820$ |
| $0.005$ | $1.54630$ | $1.51130$ | $1.50790$ | $0.11005$ |
| $0.0025$ | $1.54670$ | $1.51032$ | $1.50683$ | $0.06506$ |

Một ô vượt qua phép thử với $n_{\max}$ bước có thể không vượt qua khi có nhiều bước hơn, như trong @pit:jul-slow, nên các số đếm giảm. Số hạng biên đo các ô bị $\partial M$ cắt qua, đại lượng này phụ thuộc vào $h$, không phụ thuộc vào $n_{\max}$. Nếu nó tỉ lệ với $h$ thì $h = 0.0025 \cdot 0.065^{-1} \cdot 0.01 = 0.00038$ là đủ. Các tỉ số đo được $0.62$ và $0.59$ cho mỗi lần chia đôi $h$ lớn hơn $\frac12$, nên cần một $h$ nhỏ hơn.
:::

::: solution exr:jul-two-methods-compute
Thời gian thoát chạm tới mọi ô biên của lưới, vì nó kiểm tra mọi ô, nhưng nó không phân biệt được một ô gần $J_c$ với một ô chứa một điểm của tập đó. Phép lặp ngược đặt mọi điểm nằm đúng trên $J_c$ sai khác sai số làm tròn, nhưng tỉ lệ ô biên mà nó chạm tới tăng chậm theo số điểm, như chương trình của @fig:jul-inverse kiểm tra. Với cả $c = -1$ lẫn con thỏ, nó chạm tới sau cùng những chỗ hẹp nơi các phần của $K_c$ gặp nhau: điểm bất động $\alpha$ nơi hai hoặc ba phần tiếp xúc, và các nghịch ảnh của nó. Với $c = -1$, điểm này là $\alpha = (1 - \sqrt5)/2$.
:::

::: solution exr:jul-lean
```lean
import Mathlib.Analysis.Complex.Norm
import Mathlib.Dynamics.FixedPoints.Basic

open Function

/-- The map `z ↦ z ^ 2 - 2` on `ℂ`. -/
def g (z : ℂ) : ℂ := z ^ 2 - 2

theorem fixed_two : IsFixedPt g 2 := by
  unfold IsFixedPt g
  norm_num

theorem orbit_bounded (n : ℕ) : ‖g^[n] 0‖ ≤ 2 := by
  rcases n with _ | _ | n
  · simp
  · show ‖g 0‖ ≤ 2
    norm_num [g]
  · show ‖g^[n + 2] 0‖ ≤ 2
    rw [iterate_add_apply]
    have h2 : g^[2] 0 = 2 := by
      show g (g 0) = 2
      norm_num [g]
    have h3 : g^[n] 2 = 2 := fixed_two.iterate n
    rw [h2, h3]
    norm_num
```
Quỹ đạo là $0, -2, 2, 2, \ldots$. Sau hai bước nó nằm tại điểm bất động, và `IsFixedPt.iterate` giữ nó ở đó. Tệp đã được kiểm tra với Mathlib của sổ tay.
:::

::: solution exr:jul-dense-cycles
1. $h_n(z) = 0$ nghĩa là $f^n(z) = g_1(z)$, và $h_n(z) = 1$ nghĩa là $f^n(z) = g_2(z)$.
2. Các $h_n$ chỉnh hình trên $U$ và bỏ qua $0$ và $1$, nên chúng lập thành một họ chuẩn tắc. Vì $f^n = g_1 + (g_2 - g_1) h_n$ với $g_2 - g_1$ không bao giờ bằng $0$, một dãy con của $f^n$ hội tụ đều địa phương, tới một hàm hoặc tới $\infty$. Vậy $U \subseteq F_c$, mâu thuẫn với $U \cap J_c \ne \emptyset$ và @prop:jul-fatou.
3. Vậy $f^n(z) = g_i(z)$ với một $z \in U$ và $n \ge 1$ nào đó, và khi đó $f^{n+1}(z) = f(g_i(z)) = z$. Mọi tập mở có gặp $J_c$ đều chứa một đĩa nhỏ hơn có gặp $J_c$ và không chứa $c$, vì $J_c$ không có điểm cô lập (sự kiện 1). Vậy các điểm tuần hoàn đến gần tùy ý mỗi điểm của $J_c$. Chỉ có hữu hạn chu trình không đẩy, theo @rem:jul-one-cycle với các chu trình hút và một lập luận khác của Fatou với các chu trình trung hòa [@milnor2006], nên các chu trình đẩy cũng trù mật.
:::

::: solution exr:jul-full
1. Viết $P(c_0 + u) = \sum_k a_k u^k$. Như trong chứng minh của @lem:jul-coefficient, trung bình của $P(c_0 + re^{it})$ theo $t$ là $a_0 = P(c_0)$, và trung bình của $|P(c_0 + re^{it})|^2$ là $\sum_k |a_k|^2 r^{2k}$. Nếu $|P|$ đạt giá trị lớn nhất $m$ trên $\overline{W}$ tại $c_0 \in W$ thì với $r$ nhỏ ta được $\sum_k |a_k|^2 r^{2k} \le m^2 = |a_0|^2$, nên $a_k = 0$ với $k \ge 1$. Khi đó $P$ là hằng, và nó cũng nhận giá trị $m$ trên $\partial W$.
2. $W$ mở, vì $M$ đóng, và $\partial W \subseteq M$. Trên $M$, $|P_n| \le 2$ theo @thm:jul-mandelbrot-disc, nên $|P_n| \le 2$ trên $W$ với mọi $n$, và $W \subseteq M$ theo cùng định lý đó. Điều này mâu thuẫn với $W \cap M = \emptyset$.
:::
