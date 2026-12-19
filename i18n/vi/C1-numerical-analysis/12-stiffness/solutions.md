---
title: "Lời giải"
source: content/C1-numerical-analysis/12-stiffness/solutions.md
source_hash: "b7465d73"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stf-stiffness
1. Phương pháp Euler hiện nhân sai số với $1 - 1000 h$, nên nó ổn định khi $h \le 2 \cdot 10^{-3}$. Phương pháp Euler ẩn nhân sai số với $1/(1 + 1000 h)$ và ổn định với mọi $h > 0$.
2. $(-0.04 y_1 + 10^{4} y_2 y_3) + (0.04 y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2}) + 3 \cdot 10^{7} y_2^{2} = 0$. Vậy $y_1 + y_2 + y_3$ là hằng số.
3. $h \le 2.8 \cdot 10^{-6}$, nên cần khoảng $100/(2.8 \cdot 10^{-6}) \approx 3.6 \cdot 10^{7}$ bước, dù thành phần chậm chỉ cần ít bước.
:::

::: answer chk:stf-regions
1. $A = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ và $b = (\frac{1}{2}, \frac{1}{2})$, nên $(I - z A)^{-1} \mathbb{1} = (1, 1 + z)$ và $R(z) = 1 + z (1 + \frac{1}{2} z) = 1 + z + \frac{1}{2} z^{2}$.
2. $\lvert 1 + (-1 + i) \rvert = \lvert i \rvert = 1$, nên $z = -1 + i$ nằm trên biên của miền, và thuộc miền. Với RK4, $R(-2.5) = 0.648$, nên $-2.5$ nằm trong miền.
3. Với $\Delta x = 1/41$, trị riêng có độ lớn lớn nhất là $-4 \cdot 41^{2} \sin^{2} (40 \pi/82) \approx -6714$, nên $h \le 2.79/6714 \approx 4.15 \cdot 10^{-4}$. Chia đôi $\Delta x$ thì bước giảm khoảng 4 lần.
:::

::: answer chk:stf-multistep-regions
1. $\rho(\zeta) = \zeta - 1$ và $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, nên $\rho - z \sigma = (1 - \frac{1}{2} z) \zeta - (1 + \frac{1}{2} z)$. Nghiệm của nó là $\zeta = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z)$, chính là $R(z)$ của phương pháp.
2. Với $\zeta = i$: $\rho(i) = -1 - i$ và $\sigma(i) = \frac{1}{2} (3 i - 1)$, nên $z = 2 (-1 - i)/(-1 + 3 i) = -0.4 + 0.8 i$.
3. Với $z = 3$, các nghiệm của $\rho - z \sigma$ thỏa $\zeta^{2} + \frac{4}{3} \zeta - \frac{1}{3} = 0$, và chúng là $0.215$ và $-1.549$. Với $z = 5$, chúng thỏa $7 \zeta^{2} + 4 \zeta - 1 = 0$, và chúng là $0.188$ và $-0.760$. Tập không ổn định của BDF2 đến 4 trên trục thực, nên 3 nằm trong nó còn 5 thì không.
:::

::: answer chk:stf-a-stability
1. $\lvert R(i y) \rvert = 1/\sqrt{1 + y^{2}} \le 1$. Vì $\lvert 1 - z \rvert \ge 1$ khi $\operatorname{Re} z \le 0$, phương pháp là A-ổn định, và $R(z) \to 0$ khi $z \to \infty$, nên nó L-ổn định.
2. Trên $y' = \lambda y$, phương pháp có dạng $y_1 = y_0 + (1 - \theta) z y_0 + \theta z y_1$, nên $y_1 = R(z) y_0$ với $R$ đã cho. Khi đó $R(\infty) = -(1 - \theta)/\theta$, bằng 0 khi $\theta = 1$ và $-1$ khi $\theta = \frac{1}{2}$.
3. Không. Góc của BDF5 là $51.84°$, và $\lvert \arg (1 - 100 i) \rvert = 89.4°$, nên $h \lambda$ ra khỏi hình quạt. Tính các nghiệm cho thấy BDF5 không ổn định trên cặp này khi $h$ nằm trong khoảng $[0.0078, 0.093]$. Trị riêng $-10^{4}$ không gây khó khăn với mọi $h$.
:::

::: answer chk:stf-second-barrier
1. Theo @eq:lmm-constants với $\alpha = (\frac{1}{3}, -\frac{4}{3}, 1)$ và $\beta = (0, 0, \frac{2}{3})$: $C_3 = \frac{1}{6} (-\frac{4}{3} + 8) - \frac{1}{2} \cdot \frac{8}{3} = \frac{10}{9} - \frac{4}{3} = -\frac{2}{9}$. Với $\sigma(1) = \frac{2}{3}$, hằng số sai số là $C = -\frac{1}{3} \le -\frac{1}{12}$, gấp bốn lần hằng số của phương pháp hình thang.
2. $\zeta = 3$ đi đến $w = 4/2 = 2$. Với $\zeta = e^{i \phi}$, $w = -i \cot (\phi/2)$, nên $\zeta = e^{i \pi/3}$ đi đến $w = -i \sqrt{3}$, trên trục ảo.
3. Phương pháp Euler ẩn có bậc 1, nên $2 (p + 1) = 4$ cánh gặp nhau tại 0. $R(z) = 1/(1 - z)$ có cực điểm tại $z = 1$, trong phần bị chặn của $A_{+}$.
:::

::: answer chk:stf-implicit-rk
1. $\ell_1 = 1$, nên $a_{11} = \theta$, $b_1 = 1$ và $c_1 = \theta$: $k = f(t_0 + \theta h, y_0 + \theta h k)$ và $y_1 = y_0 + h k$.
2. $M(\tau) = \tau^{2} - \frac{4}{3} \tau + \frac{1}{3}$, $M' = 2 \tau - \frac{4}{3}$ và $M'' = 2$. Vậy $D(z) = \frac{1}{3} z^{2} - \frac{4}{3} z + 2$ và $N(z) = 0 \cdot z^{2} + \frac{2}{3} z + 2$, và $N/D = (1 + \frac{1}{3} z)/(1 - \frac{2}{3} z + \frac{1}{6} z^{2})$.
3. Ba nấc, mỗi nấc ba thành phần: 9 ẩn. Ma trận $I - h A \otimes J$ có cỡ $9 \times 9$.
:::

::: answer chk:stf-milestone
1. Phương pháp 3 bước A-ổn định bậc 3 bị loại trừ. Phương pháp A($80°$)-ổn định thì không, vì BDF3 là A($86.03°$)-ổn định. Phương pháp Runge-Kutta không bị loại trừ: rào cản nói về các phương pháp đa bước, và phương pháp Gauss ba nấc có bậc 6 và A-ổn định.
2. BDF2 giải một hệ cỡ $n$ ở mỗi bước, và nó dùng các giá trị trước đó thay cho các nấc, nên nó cần khoảng 2.5 lần tính cho mỗi bước. Bậc của nó là 2, nên với dung sai $10^{-6}$, các bước của nó phải ngắn hơn nhiều so với các bước của Radau IIA bậc 5.
3. Bộ điều khiển tăng $h$ khi ước lượng nhỏ, đến khi $h \lambda$ ra khỏi miền với trị riêng nhanh nhất. Khi đó thành phần nhanh tăng và ước lượng loại bước đó. Ngoài ra, trị riêng nhanh nhất thay đổi dọc theo nghiệm, nên bước ổn định lớn nhất cũng thay đổi, và bộ điều khiển phải tìm lại nó bằng cách thử.
:::

## Bài tập

::: solution exr:stf-three-r
Phương pháp Euler hiện: $y_1 = (1 + z) y_0$, và với $A = 0$, $b = 1$, @eq:stf-stability-function cho $1 + z$. Phương pháp Euler ẩn: $y_1 = y_0 + z y_1$, nên $R = 1/(1 - z)$; với $A = 1$, $b = 1$, $1 + z/(1 - z) = 1/(1 - z)$. Phương pháp hình thang: $y_1 = y_0 + \frac{1}{2} z (y_0 + y_1)$, nên $R = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z)$. Bảng của nó có $c = (0, 1)$, các hàng $(0, 0)$ và $(\frac{1}{2}, \frac{1}{2})$ trong $A$, và $b = (\frac{1}{2}, \frac{1}{2})$. Khi đó $\det (I - z A) = 1 - \frac{1}{2} z$, và $\det (I - z A + z \mathbb{1} b^{T}) = 1 + \frac{1}{2} z$.
:::

::: solution exr:stf-euler-step
Thừa số là $R = 1 - 100 h$. Nó thỏa $\lvert R \rvert \le 1$ khi $0 < h \le 0.02$, và $R \ge 0$ khi $h \le 0.01$. Khi $0.01 < h \le 0.02$, nghiệm tính được tắt dần nhưng đổi dấu ở mỗi bước, điều mà nghiệm chính xác không bao giờ làm.
:::

::: solution exr:stf-ab2-poly
AB2 có $\rho(\zeta) = \zeta^{2} - \zeta$ và $\sigma(\zeta) = \frac{1}{2} (3 \zeta - 1)$, nên đa thức ổn định là $\zeta^{2} - (1 + \frac{3}{2} z) \zeta + \frac{1}{2} z$. Với $z = -1$, nó là $\zeta^{2} + \frac{1}{2} \zeta - \frac{1}{2} = (\zeta + 1)(\zeta - \frac{1}{2})$, với các nghiệm $-1$ và $\frac{1}{2}$. Nghiệm $-1$ là nghiệm đơn và nằm trên đường tròn, nên các nghiệm bị chặn và $z = -1$ nằm trong miền. Nó là đầu trái của khoảng ổn định $[-1, 0]$ của AB2.
:::

::: solution exr:stf-midpoint
Phương pháp trung điểm hiện có $R(z) = 1 + z + \frac{1}{2} z^{2}$, một đa thức. Theo @thm:stf-explicit-not-a-stable, nó không A-ổn định; chẳng hạn $R(-3) = 2.5$. Trên phương trình thử, công thức trung điểm ẩn cho $y_1 = y_0 + \frac{1}{2} z (y_0 + y_1)$, cùng $R$ với phương pháp hình thang. Vậy nó A-ổn định theo @prop:stf-trapezoid-a-stable.
:::

::: solution exr:stf-rk4-r
Với các nấc của RK4, $(I - z A)^{-1} \mathbb{1} = (1, \; 1 + \frac{1}{2} z, \; 1 + \frac{1}{2} z + \frac{1}{4} z^{2}, \; 1 + z + \frac{1}{2} z^{2} + \frac{1}{4} z^{3})$. Với $b = \frac{1}{6} (1, 2, 2, 1)$, $b^{T} (I - z A)^{-1} \mathbb{1} = 1 + \frac{1}{2} z + \frac{1}{6} z^{2} + \frac{1}{24} z^{3}$, nên
$$ R(z) = 1 + z + \frac{z^{2}}{2} + \frac{z^{3}}{6} + \frac{z^{4}}{24} . $$
$R(x) + 1$ không có nghiệm thực, nên trên trục thực điều kiện là $R(x) \le 1$. Phương trình $R(x) = 1$ là $x (1 + \frac{1}{2} x + \frac{1}{6} x^{2} + \frac{1}{24} x^{3}) = 0$, và thừa số bậc ba của nó có nghiệm thực $x = -2.785$. Vậy khoảng ổn định là $[-2.785, 0]$.
:::

::: solution exr:stf-trapezoid-l
Tính A-ổn định là @prop:stf-trapezoid-a-stable. Khi $z \to -\infty$, $R(z) = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z) \to -1 \ne 0$, nên phương pháp không L-ổn định. Với $h \lambda = -1000$, $R = -499/501 = -0.996$. Các sai số $y_n - \cos t_n$ trong năm bước đầu là $-0.996$, $0.992$, $-0.988$, $0.984$ và $-0.980$. Sai số chính xác giảm theo thừa số $e^{-1000}$ mỗi bước, nhưng sai số tính được đổi dấu ở mỗi bước và chỉ giảm $0.4 \%$.
:::

::: solution exr:stf-am1-locus
$\rho(\zeta) = \zeta - 1$ và $\sigma(\zeta) = \zeta$, nên $z(\theta) = (e^{i \theta} - 1)/e^{i \theta} = 1 - e^{-i \theta}$. Đây là đường tròn $\lvert z - 1 \rvert = 1$. Nghiệm của $\rho - z \sigma$ là $\zeta = 1/(1 - z)$, và $\lvert \zeta \rvert \le 1$ khi và chỉ khi $\lvert 1 - z \rvert \ge 1$. Vậy miền là phần bên ngoài đường tròn, cùng với chính đường tròn.
:::

::: solution exr:stf-bdf2-a-stable
$\rho(\zeta)/\sigma(\zeta) = \frac{3}{2} (1 - \frac{4}{3} \zeta^{-1} + \frac{1}{3} \zeta^{-2})$. Với $\zeta = e^{i \theta}$,
$$ \operatorname{Re} z(\theta) = \tfrac{3}{2} \big( 1 - \tfrac{4}{3} \cos \theta + \tfrac{1}{3} \cos 2 \theta \big) = \tfrac{3}{2} \cdot \tfrac{2}{3} \big( 1 - 2 \cos \theta + \cos^{2} \theta \big) = (1 - \cos \theta)^{2} . $$
Vậy quỹ tích nằm trong $\operatorname{Re} z \ge 0$ và chỉ gặp trục ảo tại $z = 0$. Tập $\{ \operatorname{Re} z \le 0 \} \setminus \{ 0 \}$ liên thông và không gặp quỹ tích, nên nó nằm trong một thành phần $G$, và $z_\infty = \frac{3}{2}$ không thuộc thành phần đó. Với $z = -1$, đa thức $5 \zeta^{2} - 4 \zeta + 1$ có các nghiệm $0.4 \pm 0.2 i$, nằm trong đĩa. Theo @prop:stf-boundary-locus, toàn bộ $G$ nằm trong miền. Điểm $z = 0$ cũng vậy, theo tính ổn định không, nên BDF2 là A-ổn định.
:::

::: solution exr:stf-gauss-one
Với $s = 1$, $M(\tau) = \tau - c_1$ phải thỏa $\int_0^{1} M \, d\tau = \frac{1}{2} - c_1 = 0$, nên $c_1 = \frac{1}{2}$. Khi đó $a_{11} = \int_0^{1/2} 1 \, d\tau = \frac{1}{2}$ và $b_1 = 1$. Bước là $k = f(t_0 + \frac{1}{2} h, y_0 + \frac{1}{2} h k)$, $y_1 = y_0 + h k$. Vì $y_0 + \frac{1}{2} h k = \frac{1}{2} (y_0 + y_1)$, đây là công thức trung điểm ẩn. Bậc của nó là $2 s = 2$.
:::

::: solution exr:stf-rk4-robertson
Với $f_1 = -0.04 y_1 + 10^{4} y_2 y_3$, $f_2 = 0.04 y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2}$ và $f_3 = 3 \cdot 10^{7} y_2^{2}$,
$$ J = \begin{bmatrix} -0.04 & 10^{4} y_3 & 10^{4} y_2 \\ 0.04 & -10^{4} y_3 - 6 \cdot 10^{7} y_2 & -10^{4} y_2 \\ 0 & 6 \cdot 10^{7} y_2 & 0 \end{bmatrix} \approx \begin{bmatrix} -0.04 & 2842 & 0.092 \\ 0.04 & -3393 & -0.092 \\ 0 & 551 & 0 \end{bmatrix} . $$
Tổng mỗi cột bằng 0, nên 0 là một trị riêng. Hai trị riêng còn lại là $-0.0214$ và $-3393$. RK4 cần $3393 h \le 2.785$, nên $h \le 8.2 \cdot 10^{-4}$, và khoảng $4.9 \cdot 10^{4}$ bước trên $[0, 40]$. Con số này cùng cỡ với 36140 bước của Dormand-Prince, mà khoảng ổn định đến $-3.31$.
:::

::: solution exr:stf-robertson-compute
Trên server3, với dung sai tuyệt đối bằng $10^{-4}$ nhân dung sai tương đối:

| Bộ giải | rtol | Số bước | Số lần tính | Bị loại |
| --- | --- | --- | --- | --- |
| Radau IIA | $10^{-6}$ | 23 | 1026 | 0 |
| Radau IIA | $10^{-8}$ | 35 | 1407 | 0 |
| BDF2 | $10^{-6}$ | 393 | 987 | 3 |
| BDF2 | $10^{-8}$ | 1747 | 3498 | 3 |
| Dormand-Prince | $10^{-6}$ | 36140 | 296305 | 13244 |

Một phương pháp bậc $p$ điều khiển một sai số địa phương cỡ $h^{p + 1}$, nên $h$ tỉ lệ với $\mathrm{tol}^{1/(p + 1)}$. Với BDF2, thừa số 100 trong dung sai dự báo số bước gấp $100^{1/3} = 4.6$ lần, và số bước thực tế tăng $4.4$ lần. Với Radau IIA, nó dự báo $100^{1/6} = 2.2$, và số bước tăng $1.5$ lần. Với ít bước như vậy, phần khởi động và các giới hạn của bộ điều khiển trên mức tăng của $h$ quyết định một phần lớn số bước.
:::

::: hint exr:stf-explicit-bound
$R$ là một đa thức bậc không quá $s$ với $R(0) = 1$ và $R'(0) = 1$. Đặt $P(t) = R(\frac{1}{2} \beta (t - 1))$, để $\lvert P \rvert \le 1$ trên $[-1, 1]$ và $P'(1) = \frac{1}{2} \beta$. Bất đẳng thức của A. A. Markov nói rằng $\lvert P'(t) \rvert \le s^{2} \max_{[-1, 1]} \lvert P \rvert$ trên $[-1, 1]$. Với đa thức $T_s(1 + z/s^{2})$, dùng $T_s(1) = 1$ và $T_s'(1) = s^{2}$.
:::

::: hint exr:stf-pade
$N$ và $D$ trong @eq:stf-mnd có bậc không quá $s$, và @thm:stf-collocation-order cho $R(z) - e^{z} = O(z^{s + r + 1})$. Xấp xỉ Padé với các bậc $k$ và $j$ là hàm hữu tỉ duy nhất với các bậc này mà khớp với $e^{z}$ đến $z^{k + j}$. Với Gauss, $r = s$. Với Radau IIA, $M(1) = 0$, nên $N$ có bậc không quá $s - 1$, và $r = s - 1$.
:::

::: hint exr:stf-barrier-two
Họ phương pháp này suy ra từ $C_0 = \dots = C_3 = 0$ với $\alpha_2 = 1$. Nó có tính ổn định không khi $-1 \le a < 1$. Đặt $\zeta = (w + 1)/(w - 1)$ như ở Bước 3 và $b = (1 + a)/(1 - a) \ge 0$. Một phép tính ngắn cho
$$ Q(w) = \frac{\sigma}{\rho} = \frac{w}{2} - \frac{1}{6 (w + b)} . $$
Với $w > 0$ thực và nhỏ, $Q(w) < 0$. Điều đó mâu thuẫn với Bước 1.
:::

::: hint exr:stf-bdf3-angle
Với BDF$k$, $\rho(\zeta)/\sigma(\zeta) = \sum_{j = 1}^{k} \frac{1}{j} (1 - \zeta^{-1})^{j}$. Tính $z(\theta)$ trên một lưới mịn của $\theta \in (0, \pi]$, giữ các điểm với $\operatorname{Re} z < 0$, vốn xuất hiện khi $\theta < 1.318$, và lấy $\lvert \arg(-z) \rvert$ nhỏ nhất. Bạn sẽ tìm được $\alpha = 86.03°$ tại $\theta \approx 53.8°$, nơi $z \approx -0.076 + 1.097 i$.
:::

::: hint exr:stf-dahlquist
Cả hai chứng minh đều bắt đầu từ dấu của $\operatorname{Re} (\sigma/\rho)$ bên ngoài đường tròn đơn vị. Hãy tìm bước đóng vai trò của nguyên lý cực đại ở Bước 5, và cách xử lý các cực điểm trên đường tròn.
:::

::: hint exr:stf-order-stars
Với $R(z) = 1/(1 - z + \frac{1}{2} z^{2} - \frac{1}{6} z^{3})$, bậc là 3, nên 8 cánh gặp nhau tại 0. Trên trục ảo, $\lvert 1/R(i y) \rvert^{2} = 1 - \frac{1}{12} y^{4} + \frac{1}{36} y^{6}$, nhỏ hơn 1 gần $y^{2} = 2$. Vậy $A_{+}$ gặp trục ảo tại đó. So sánh điều này với phép đếm số cánh so với ba cực điểm.
:::
