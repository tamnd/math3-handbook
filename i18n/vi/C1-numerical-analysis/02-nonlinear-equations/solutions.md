---
title: Lời giải
source: content/C1-numerical-analysis/02-nonlinear-equations/solutions.md
source_hash: "c1d6fd78"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nle-brackets
1. Dây cung qua $(1, -1)$ và $(2, 2)$ cắt trục tại $x = 2 - 2/3 = 4/3$. Vì $f(4/3) = -2/9 < 0$ nên khoảng chứa nghiệm mới là $[4/3, 2]$.
2. Dây cung nằm trên đồ thị lồi, nên không điểm của nó nằm bên trái nghiệm, nơi $f < 0$. Đầu mút trái di chuyển còn đầu mút phải đứng yên.
3. Phép thử khoảng chứa nghiệm: nghiệm nằm trong khoảng chứa nghiệm, nên độ dài của khoảng chặn trên sai số.
:::

::: answer chk:nle-fixed-point
1. $g'(x) = -2/x^2$, nên $g'(\sqrt{2}) = -1$. Từ $x_0 = 1$, các điểm là $1, 2, 1, 2, \dots$, một chu trình.
2. $\Delta x_0 = -1/2$ và $\Delta^2 x_0 = 1/4$, nên $\hat{x}_0 = 1 - (1/4)/(1/4) = 0$, chính là giới hạn.
3. Nó thay $f'$ bằng một thương sai phân qua các điểm có khoảng cách đến $p$ co lại cùng với sai số, nên thương đó trở nên chính xác đủ nhanh. @exr:nle-aitken-secant chỉ ra mối liên hệ với phương pháp cát tuyến.
:::

::: answer chk:nle-newton
1. $x_1 = 2 - 2/4 = 1.5$ và $x_2 = 1.5 - 0.25/3 = 17/12 \approx 1.41667$.
2. $1 - a x_n (2 - a x_n) = 1 - 2 a x_n + a^2 x_n^2 = (1 - a x_n)^2$.
3. Tốc độ $1/2$. Bước $x - 2 f(x)/f'(x)$ khôi phục bậc 2.
:::

::: answer chk:nle-secant
1. $f(1) = -1$ và $f(2) = 2$, nên $x_2 = 2 - 2 \cdot 1/3 = 4/3$.
2. $F_{11} = 144$. Sau mười một bước, cận là $\delta^{144}$, chẳng hạn $2^{-144}$ với $\delta = 1/2$.
3. Với $\theta = 1 > 0.44$, đó là phương pháp cát tuyến.
:::

::: answer chk:nle-brent
1. Với $(a, f_a) = (0, -1)$, $(b, f_b) = (1, 1)$ và $(c, f_c) = (2, 5)$, @eq:nle-iqi cho $0 + 5/8 - 1/12 = 13/24 \approx 0.542$.
2. $a$ và $b$ có thể nằm cùng một phía của nghiệm. Điểm $c$ giữ một lần đổi dấu, nên luôn có thể thực hiện một bước chia đôi.
3. Khi $a = c$, tức là khi chỉ biết hai điểm phân biệt: lúc bắt đầu và sau một bước chia đôi.
:::

::: answer chk:nle-polynomials
1. $q = 1, 1, -1, -6$ và $d = 0, 1, 2, 1$, nên $p(1) = -6$ và $p'(1) = 1$.
2. Tiến: $b_2 = 1$, $b_1 = -6 + 1 = -5$, $b_0 = 11 - 5 = 6$. Lùi: $b_0 = 6$, $b_1 = (6 - 11)/1 = -5$, $b_2 = (-5 + 6)/1 = 1$. Cả hai đều cho $x^2 - 5x + 6$.
3. Ma trận có các hàng $(0, -2)$ và $(1, 3)$. Đa thức đặc trưng của nó là $\lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$.
:::

::: answer chk:nle-systems
1. $J_{\mathbf{f}}$ có các hàng $(y, x)$ và $(1, -1)$. Tại $(2, 1)$, $\mathbf{f} = (1, 1)$, và $s_1 + 2 s_2 = -1$, $s_1 - s_2 = -1$ cho $\mathbf{s} = (-1, 0)$. Bước lặp rơi đúng vào nghiệm $(1, 1)$.
2. Bán kính đó giữ cho $J_{\mathbf{f}}$ khả nghịch trên cả quả cầu với $\lVert J_{\mathbf{f}}^{-1} \rVert \le 2\beta$, và làm sai số co lại ngay ở bước đầu tiên.
3. Nó tiết kiệm các ma trận Jacobi và các phép phân tích sau lần đầu tiên, và mất sự hội tụ bậc hai: nó hội tụ tuyến tính.
:::

## Bài tập

::: solution exr:nle-by-hand
1. Các trung điểm là $1.5$, $1.25$ và $1.375$, với các sai số $0.175$, $-0.075$ và $0.050$.
2. Cả hai đều cho $1.16667$ và $1.25311$, vì trong hai bước, phương pháp cát tuyến dùng đúng hai điểm như khoảng chứa nghiệm. Sau đó phương pháp dây cung cho $1.29344$, với sai số $-0.031$, còn phương pháp cát tuyến cho $1.33721$, với sai số $0.012$.
3. $1.347826$, $1.325200$ và $1.3247182$, với các sai số $2.3 \cdot 10^{-2}$, $4.8 \cdot 10^{-4}$ và $2.2 \cdot 10^{-7}$.
:::

::: solution exr:nle-half-plus
Điểm bất động là $p = \sqrt{2}$. $g'(x) = 1/2 - 1/x^2$ triệt tiêu tại đó còn $g''(x) = 2/x^3$ thì không, nên theo @thm:nle-fixed-point-order, bậc là 2 với hằng số $g''(p)/2 = 1/(2\sqrt{2}) \approx 0.354$. Đó là phương pháp Newton cho $x^2 - 2$.
:::

::: solution exr:nle-reciprocal
1. $f'(x) = -1/x^2$, nên $x - f/f' = x + x^2 (1/x - a) = x(2 - ax)$.
2. $r_n = r_0^{2^n}$ tiến đến 0 khi và chỉ khi $\lvert r_0 \rvert < 1$, tức là $0 < x_0 < 2/a$.
3. $r_0 = 0.1$, và $x_1 = 0.33$, $x_2 = 0.3333$, $x_3 = 0.33333333$, với $r_3 = 10^{-8}$.
:::

::: solution exr:nle-stopping
Phép thử phần dư chấp nhận mọi $x$ với $\lvert x - 1 \rvert < 10^{-1.2} \approx 0.063$. Phương pháp Newton hội tụ tuyến tính với tốc độ $9/10$ theo @prop:nle-multiple-root, nên sai số lớn gấp khoảng 9 lần bước. Phép thử khoảng chứa nghiệm không thể bắt đầu, vì $f \ge 0$ không đổi dấu.
:::

::: solution exr:nle-falsi-sqrt2
1. Từ $[1, 2]$, dây cung cho $4/3$ với $f = -2/9$, rồi $2 - 2 (2/3)/(20/9) = 7/5$ với $f = -1/25$, rồi $2 - 2 (3/5)/(51/25) = 24/17$.
2. $f'(p)(2 - p)/f(2) = 2\sqrt{2}(2 - \sqrt{2})/2 = 2\sqrt{2} - 2$, nên tốc độ là $3 - 2\sqrt{2}$. Các sai số $-0.0809$, $-0.0142$, $-0.00245$ có các thương $0.176$ và $0.172$.
:::

::: solution exr:nle-aitken-secant
1. $f(x_n) = \Delta x_n$ và $f(x_{n + 1}) = \Delta x_{n + 1}$, nên bước cát tuyến là $x_{n + 1} - \Delta x_{n + 1} \Delta x_n / \Delta^2 x_n$. Hiệu của nó với $\hat{x}_n$ là $\Delta x_n - \Delta x_n (\Delta x_{n + 1} - \Delta x_n)/\Delta^2 x_n = 0$.
2. $\Delta x_n = -1/((n + 1)(n + 2))$ và $\Delta^2 x_n = 2/((n + 1)(n + 2)(n + 3))$ cho $\hat{x}_n = 1/(2(n + 2))$. Các thương $e_{n + 1}/e_n$ tiến đến $C = 1$, trường hợp mà mệnh đề loại trừ.
:::

::: solution exr:nle-triple
1. $f/f' = (x - 1)/3$, nên $x - f/f' - 1 = \frac{2}{3}(x - 1)$, và $x - 3f/f' = 1$.
2. $(m - 1)/m = 0.75$ cho $m = 4$.
:::

::: solution exr:nle-cos-forms
$\lvert g_1'(p) \rvert = \sin p = 0.674$. Vì $\sqrt{1 - p^2} = \sin p$ nên $\lvert g_2'(p) \rvert = 1/\sin p = 1.485 > 1$, do đó $g_2$ đi xa khỏi $p$. $\lvert g_3'(p) \rvert = (1 - \sin p)/2 = 0.163$. Các dạng $g_1$ và $g_3$ hội tụ, và $g_3$ nhanh nhất.
:::

::: solution exr:nle-system-circle
Tại $(2, 0)$, $\mathbf{f} = (2, 2)$ và $J_{\mathbf{f}}$ có các hàng $(4, 0)$ và $(1, -1)$, nên $\mathbf{x}_1 = (1.5, 1.5)$. Trên đường chéo, phương pháp chính là phương pháp Newton cho $2t^2 - 2$: $\mathbf{x}_2 = (13/12, 13/12)$ và $\mathbf{x}_3 = (1.003205, 1.003205)$. Các sai số $0.5$, $0.0833$, $0.0032$, $5.1 \cdot 10^{-6}$ có các thương $e_{n + 1}/e_n^2$ là $0.33$, $0.46$, $0.50$.
:::

::: solution exr:nle-cost-digits
Phương pháp Newton nhân đôi số chữ số: $1, 2, 4, 8, 16$ trong 4 bước, với chi phí $4(1 + \theta)$, tức là $5$ hoặc $8$. Phương pháp cát tuyến cộng số chữ số của hai bước cuối: $1, 1, 2, 3, 5, 8, 13, 21$ trong 6 bước, với chi phí 6. Phương pháp Newton thắng khi $\theta = 0.25$ và thua khi $\theta = 1$, đúng như @eq:nle-cost nói.
:::

::: hint exr:nle-secant-full
Đặt $\rho_n = \lvert e_{n + 1} \rvert / \lvert e_n \rvert^\phi$ và $c_n = e_{n + 1}/(e_n e_{n - 1}) \to C$. Dùng $\phi^2 = \phi + 1$ để chỉ ra $\rho_n = \lvert c_n \rvert \rho_{n - 1}^{-1/\phi}$. Khi đó $\log \rho_n$ thỏa mãn một hệ thức truy hồi tuyến tính với hệ số $-1/\phi$, và tiến đến $\log \lvert C \rvert / (1 + 1/\phi) = \log \lvert C \rvert / \phi$.
:::

::: hint exr:nle-halley
Chỉ ra rằng bước Halley là bước Newton cho $h = f/\sqrt{\lvert f' \rvert}$, và rằng $h''(p) = 0$. Khi đó phần 1 của @thm:nle-newton-local cho $h$ cho ta $e_{n + 1} = O(e_n^3)$.
:::

::: hint exr:nle-convex-everywhere
Tiếp tuyến nằm dưới đồ thị, nên $f(x_1) \ge 0$ và $x_1 \ge p$ với mọi $x_0$. Từ đó trở đi, @prop:nle-newton-convex áp dụng được. Với $f(x) = e^x - 2$ và $x_0 = -5$, ta được $x_1 = 2e^5 - 6 \approx 290.8$.
:::

::: hint exr:nle-double-condition
Định lý Taylor cho $p(x) - \varepsilon = \tfrac12 p''(r) (x - r)^2 + O(\lvert x - r \rvert^3) - \varepsilon$. Một sai số tương đối $u$ trong các hệ số tác động như $\varepsilon \approx u \sum \lvert a_i r^i \rvert$, nên sai số của nghiệm có cỡ $\sqrt{u}$, khoảng $10^{-8}$.
:::

::: hint exr:nle-basins-four
Với $z = t(1 + i)$, bước Newton cho $(1 + i)(12 t^4 - 1)/(16 t^3)$, lại nằm trên đường chéo, trong khi không có căn bậc bốn nào của 1 nằm ở đó.
:::
