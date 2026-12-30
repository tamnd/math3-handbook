---
title: Lời giải
source: content/C23-mathematical-biology/01-single-population/solutions.md
source_hash: "08837e5e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:popu-opening
1. Đặt $u = c e^{-rt}$, sao cho $x = K/(1 + u)$ và $u' = -ru$. Khi đó $x' = K r u/(1 + u)^2 = r x \cdot u/(1 + u)$, và $u/(1 + u) = 1 - 1/(1 + u) = 1 - x/K$.
2. Công thức @eq:popu-three-points cho $K = (12000 - 16000)/(300 - 400) = 40$. Khi đó $c = 40/10 - 1 = 3$, và $40/(1 + 3e^{-r}) = 20$ cho $e^{-r} = 1/3$. Đường cong là $x(t) = 40/(1 + 3 \cdot 3^{-t})$, và $x(2) = 40/(4/3) = 30$.
3. Ở đây $c = 400/100 - 1 = 3$, và $400/(1 + 3 \cdot 3^{-t}) = 300$ cho $3^{1 - t} = 1/3$, nên $t = 2$.
:::

::: answer chk:popu-growth-laws
1. Luật $2 - x$ có sức chứa $2$. Luật $(x - 1)(3 - x)$ có các không điểm $1$ và $3$. Nó dương trên $(1, 3)$ và âm phía trên $3$, nên $3$ là một sức chứa. Nó âm phía dưới $1$, nên $1$ là một ngưỡng chứ không phải một sức chứa.
2. Đàn 100 con giữ nguyên 100 con theo phần 2 của @prop:popu-allee, vì $A = 100$. Đàn 2000 con giảm xuống 1000 theo phần 3.
3. Luật $g$ giảm ngặt trên $[0, \infty)$ và $K > 0$, nên $g(0) > g(K) = 0$.
:::

::: answer chk:popu-harvest
1. Ở đây $a = 0.0004$ và $\delta = 64 - 100 = -36$, nên $\sqrt{-\delta/a} = 300$, và các điểm cân bằng là $200$ và $800$. Theo phần 1 của @prop:popu-quota, $800$ hút mọi điểm xuất phát phía trên $200$.
2. @prop:popu-effort cho cỡ $1000(1 - 0.25) = 750$ tấn, sản lượng $75$ tấn mỗi năm, và thời gian trở về $1/(0.4 - 0.1) = 3.33$ năm.
3. Thời gian là $2x_0/(r(K/2 - x_0))$. Khi $x_0 \to K/2$ từ phía dưới, tử số tiến tới $K > 0$ và mẫu số tiến tới $0$ qua các giá trị dương.
:::

::: answer chk:popu-budworm
1. Vì $3\sqrt3 = 5.196 > 5$, phần 1 của @thm:popu-budworm-cusp áp dụng được.
2. Tại $x = 2$, @eq:popu-fold cho $q = 16/3$ và $r = 16/(5^2) = 16/25$. Vì $2 > \sqrt3$, điểm này nằm trên nhánh $r_-$.
3. $R(3) = 30/(7 \cdot 10) = 0.4286 < 0.5 = r$. Vậy $r - R(3) > 0$, và quần thể tăng.
:::

::: answer chk:popu-seasons
1. Hằng số $x^* = K$.
2. Hàm $y^* = 1/x^*$ có chu kỳ $1$ và là nghiệm của $y' = -y + 1/K(t)$. Lấy tích phân trên một năm: $0 = -\langle y^* \rangle + \langle 1/K \rangle$. Vậy trung bình của $1/x^*$ là trung bình của $(1 + 0.5 \sin 2\pi t)/100$, bằng $0.01$.
3. Ở đây $\langle 1/K \rangle = 1/(100\sqrt{0.84})$ và $\langle K \rangle = 100$. Mệnh đề cho $100\sqrt{0.84} = 91.65 \le \langle x^* \rangle \le 100$.
:::

::: answer chk:popu-generations
1. Giới hạn là $M(R - 1) = 100$. Quỹ đạo của $200$ giảm tới nó; chẳng hạn $B(200) = 600/5 = 120$.
2. $f(0.5) = 0.5e = 1.359$, nằm giữa $0.5$ và $2 - 0.5 = 1.5$. Ngoài ra $f(1.5) = 1.5/e = 0.5518$, nằm giữa $2 - 1.5 = 0.5$ và $1.5$.
3. $f'(x) = (1 - rx) e^{r(1 - x)}$, nên $f'(1) = 1 - r$, và $\lvert 1 - r \rvert < 1$ khi và chỉ khi $0 < r < 2$.
:::

::: answer chk:popu-delay
1. Ở đây $r\tau = 1.5$. Vì $1.5 > 1$, @thm:popu-delay-global không áp dụng được. Vì $1.5 \le \pi/2 = 1.5708$, @thm:popu-wright áp dụng được, và mọi nghiệm dương tiến tới $K$.
2. Với $a = 1/e$, $-1 + e^{-1} e^{1} = 0$. Đạo hàm của $\lambda + a e^{-\lambda}$ là $1 - a e^{-\lambda}$, bằng $1 - 1 = 0$ tại $\lambda = -1$. Đạo hàm cấp hai là $a e^{-\lambda} = 1 \ne 0$, nên nghiệm là kép chứ không phải bội ba.
3. $K e^{r\tau} = 100 e = 271.8$.
:::

::: answer chk:popu-birth-death
1. Theo @thm:popu-extinction, gia đình chết hết với xác suất $\mu/\lambda = 1/2$. Theo @eq:popu-extinct-by với $e^{(\lambda - \mu) t} = e$, xác suất tuyệt chủng cho đến $t = 1$ là $(e - 1)/(2e - 1) = 0.3873$.
2. Ta cần $(5/6)^m < 0.01$, tức là $m > \ln 100/\ln 1.2 = 25.26$. Vậy 26 cá thể gốc là đủ, còn 25 thì không.
3. Ở trạng thái $n$, tốc độ sinh là $\lambda n$ và tốc độ rời khỏi trạng thái là $(\lambda + \mu) n$. Thừa số $n$ bị triệt tiêu trong thương.
:::

## Bài tập

::: solution exr:popu-steepest
1. Ở đây $f(x) = r x \ln(K/x)$, nên $f'(x) = r(\ln(K/x) - 1)$ và $f''(x) = -r/x < 0$. Do đó $f$ có giá trị lớn nhất trên $(0, \infty)$ tại không điểm $x = K/e$ của $f'$. Theo @ex:popu-gompertz, $x(t) = K \exp(\ln(x_0/K) e^{-rt})$, và $x(t) = K/e$ khi $\ln(K/x_0) e^{-rt} = 1$. Điều này cho $t^* = \ln(\ln(K/x_0))/r$, và số này dương vì $\ln(K/x_0) > 1$ với $x_0 < K/e$. Nghiệm tăng, nên nó đi qua $K/e$ chỉ một lần.
2. $t^* = \ln(\ln 100)/0.5 = \ln(4.6052)/0.5 = 3.054$.
3. Ở đây $f(x) = r x - r x^{1 + \theta}/K^\theta$, nên $f'(x) = r - r(1 + \theta) x^\theta/K^\theta$ và $f'' < 0$ trên $(0, \infty)$. Điểm dốc nhất là $x = K(1 + \theta)^{-1/\theta}$. Với $\theta = 1$ nó là $K/2$. Khi $\theta \to 0$ nó tiến tới $K/e$, vì $(1 + \theta)^{1/\theta} \to e$.
:::

::: solution exr:popu-return-time
Tại một không điểm $x^*$ của $g$, $f'(x^*) = g(x^*) + x^* g'(x^*) = x^* g'(x^*)$.

Với luật logistic, $f'(K) = K \cdot (-r/K) = -r$, nên thời gian trở về là $1/r$. Với luật Gompertz, $g'(x) = -r/x$, nên lại có $f'(K) = -r$ và thời gian trở về là $1/r$.

Với luật của @ex:popu-allee,
$$ g'(x) = -\frac{1}{1000} \Big( \frac{x}{100} - 1 \Big) + \frac{1}{100} \Big( 1 - \frac{x}{1000} \Big) . $$
Vậy $g'(1000) = -0.009$ và $f'(1000) = -9$: thời gian trở về là $1/9$ năm, khoảng sáu tuần. Ngoài ra $g'(100) = 0.009$ và $f'(100) = 0.9 > 0$. Thời gian trở về chỉ được định nghĩa khi $f'(x^*) < 0$. Gần ngưỡng, khoảng cách tới $100$ tăng $e$ lần sau khoảng $1/0.9 = 1.1$ năm, nên quần thể đi ra xa ngưỡng.
:::

::: solution exr:popu-allee-graph
1. Ở đây $f(x) = x(x - 1)(4 - x)/4$, với các không điểm $0$, $1$ và $4$. Nó âm trên $(0, 1)$, dương trên $(1, 4)$ và âm trên $(4, \infty)$. Trên đường pha, $0$ và $4$ hút còn $1$ đẩy. Vì $g(0) = -1 < 0$ và các dấu là @eq:popu-allee-signs với $A = 1$ và $K = 4$, hiệu ứng Allee là mạnh.
2. Ở đây $f(x) = x(1 + x)(4 - x)/4$, với các không điểm $0$ và $4$ trong $[0, \infty)$. Nó dương trên $(0, 4)$ và âm trên $(4, \infty)$. Vậy $0$ đẩy, $4$ hút, và mọi điểm xuất phát dương tiến tới $4$ theo @thm:foe-phase-line. Luật $g(x) = (4 + 3x - x^2)/4$ có $g'(x) = (3 - 2x)/4 > 0$ trên $[0, 1.5)$, nên nó có hiệu ứng Allee theo @def:popu-allee. Hiệu ứng này không mạnh, vì $g(0) = 1 > 0$. @thm:popu-carrying-capacity không áp dụng được, vì $g$ không giảm, nhưng đường pha cho cùng kết luận.
:::

::: solution exr:popu-effort-yield
1. Với $E \ge r$, đàn cá tiến tới $0$ và sản lượng ở trạng thái cân bằng là $0$. Với $0 < E < r$, sản lượng là $Y(E) = E K (1 - E/r)$, và $Y(E) = Y$ là phương trình bậc hai $(K/r) E^2 - K E + Y = 0$. Các nghiệm của nó là $E_\pm = \frac{r}{2}\big(1 \pm \sqrt{1 - 4Y/(rK)}\big)$. Cả hai đều thực và nằm trong $(0, r)$, vì căn bậc hai nằm trong $(0, 1)$ với $0 < Y < rK/4$.
2. Ở đây $4Y/(rK) = 0.75$, nên $E_\pm = 0.2(1 \pm 0.5)$, tức là $E_- = 0.1$ và $E_+ = 0.3$. Các cỡ đàn cá là $K(1 - E/r) = 750$ và $250$ tấn. Các thời gian trở về là $1/(r - E) = 3.33$ và $10$ năm.
3. Cường độ $0.1$ là lựa chọn tốt hơn. Nó lấy cùng một sản lượng với một phần ba công sức, giữ lượng cá gấp ba, và đàn cá hồi phục sau một năm xấu nhanh gấp ba.
:::

::: solution exr:popu-bh-hand
$x_1 = 20/1.2 = 16.667$, $x_2 = 33.333/1.3333 = 25$, $x_3 = 50/1.5 = 33.333$ và $x_4 = 66.667/1.6667 = 40$. Hệ thức truy hồi là $u_{n+1} = u_n/2 + 1/100$, với điểm bất động $1/50$. Vậy $u_n - 1/50 = (1/10 - 1/50)/2^n = 0.08/2^n$, và $u_4 = 0.02 + 0.005 = 0.025$, cho $x_4 = 40$. Giới hạn là $M(R - 1) = 50$.
:::

::: solution exr:popu-slow-collapse
1. Đặt $z_0 = x_0 - K/2 > 0$. Khi $\delta \to 0$, $\sqrt{a/\delta} \to \infty$, nên cả hai giá trị arctan trong @eq:popu-collapse-time tiến tới $\pi/2$. Do đó $T(\delta) \sqrt{a\delta} \to \pi$.
2. Ở đây $a = 0.0004$, $\delta = 1$, $\sqrt{a/\delta} = \sqrt{a\delta} = 0.02$ và $z_0 = 500$. Vậy $T = 2\arctan(10)/0.02 = 2 \cdot 1.4711/0.02 = 147.1$ năm. Cận trên trong phần 3 của @prop:popu-quota là $\pi/0.02 = 157.1$ năm.
3. Trong chứng minh của @prop:popu-quota, $w = \arctan(z\sqrt{a/\delta})$ giảm với tốc độ không đổi $\sqrt{a\delta} = 0.02$. Đàn cá nằm giữa $450$ và $550$ khi và chỉ khi $\lvert z \rvert \le 50$, tức là khi $\lvert w \rvert \le \arctan 1 = \pi/4$. Vậy đàn cá ở trong dải này $(\pi/2)/0.02 = 78.5$ năm, hơn một nửa toàn bộ thời gian. Ở đó $\lvert x' \rvert = a z^2 + \delta \le 2$ tấn mỗi năm, nên hai mươi năm làm đàn cá thay đổi nhiều nhất 40 tấn. Một người quản lý thấy một đàn cá ổn định gần $K/2$ và một sản lượng gần mức tối đa, và không có gì trông bất thường.
:::

::: solution exr:popu-budworm-scaling
1. Với $N = Ax$ và $t = As/B$, quy tắc dây chuyền cho $dN/dt = B \, dx/ds$. Vế phải trở thành $\rho A x (1 - x/q) - B x^2/(1 + x^2)$ với $q = \kappa/A$. Chia cho $B$ để được @eq:popu-budworm với $r = \rho A/B$.
2. Với $q = 3\sqrt3$, $S(\sqrt3) = 6\sqrt3 - 9\sqrt3 + 3\sqrt3 = 0$. Tiếp theo, $S'(x) = 6x^2 - 2qx$, nên $S'(\sqrt3) = 18 - 18 = 0$. Cuối cùng, $S''(x) = 12x - 2q$, nên $S''(\sqrt3) = 6\sqrt3 > 0$.
3. Theo chứng minh của @thm:popu-budworm-cusp, $R' = \varphi S$ với $\varphi = R/(x(q - x)(1 + x^2))$, hàm này trơn và dương gần $\sqrt3$. Khi đó $R'' = \varphi' S + \varphi S'$ và $R''' = \varphi'' S + 2\varphi' S' + \varphi S''$. Tại $\sqrt3$ điều này cho $R' = R'' = 0$ và $R''' = \varphi(\sqrt3) S''(\sqrt3) > 0$. Với $r = R(\sqrt3) = 3\sqrt3/8$, định lý Taylor cho $R(x) - r = \frac16 R'''(\xi)(x - \sqrt3)^3$ với một $\xi$ nằm giữa $x$ và $\sqrt3$. Vậy $R(x) - r$ có một không điểm bội ba tại $\sqrt3$, và vế phải $x(1 - x/q)(r - R(x))$ của phương trình cũng vậy.
:::

::: solution exr:popu-gompertz-effort
1. Vế phải là $x g(x)$ với $g(x) = r\ln(K/x) - E = r\ln(x_E/x)$, trong đó $x_E = K e^{-E/r}$. Đây là luật Gompertz với sức chứa $x_E$, nên mọi nghiệm với $x_0 > 0$ tiến tới $x_E$ theo @ex:popu-gompertz.
2. Sản lượng $Y(E) = E K e^{-E/r}$ có $Y'(E) = K e^{-E/r}(1 - E/r)$, dương với $E < r$ và âm với $E > r$. Vậy $Y$ lớn nhất tại $E = r$, ở đó $Y = rK/e$. Ngoài ra $g'(x) = -r/x$, nên $f'(x_E) = x_E g'(x_E) = -r$, và thời gian trở về là $1/r$ với mọi $E$.
3. Với $r = 0.4$ và $K = 1000$, luật Gompertz cho sản lượng lớn nhất $400/e = 147.15$ tấn tại $E = 0.4$, với cỡ đàn cá $367.88$ và thời gian trở về $2.5$ năm. Luật logistic cho $100$ tấn tại $E = 0.2$, với cỡ đàn cá $500$ và thời gian trở về $5$ năm. Vậy luật Gompertz hứa hẹn nhiều cá hơn và sự hồi phục nhanh hơn. Theo luật Gompertz, không cường độ nào làm cạn đàn cá, vì tốc độ bình quân đầu cá thể của nó không bị chặn gần $0$. Một người quản lý chọn luật nào là đã chọn một phần của lời khuyên.
:::

::: solution exr:popu-rhythm-capacity
1. Hàm $\ln x^*$ có chu kỳ $T$, và đạo hàm của nó là $r(1 - x^*/K)$. Lấy tích phân trên một chu kỳ để được $\langle r(1 - x^*/K) \rangle = 0$. Tiếp theo, $y^* = 1/x^*$ có chu kỳ $T$ và là nghiệm của @eq:popu-seasonal-linear với $a = r/K$. Lấy tích phân trên một chu kỳ: $0 = -\langle r y^* \rangle + \langle r/K \rangle$.
2. Vì $r > 0$ và $x^* > 0$, đạo hàm $r x^* (1 - x^*/K)$ có dấu của $K - x^*$. Nếu $x^* < K$ trên toàn $[0, T]$, thì $r(1 - x^*/K) > 0$ ở đó và trung bình của nó dương, mâu thuẫn với phần 1. Vậy $x^*(t_1) \ge K(t_1)$ với một $t_1$. Tương tự, $x^*(t_2) \le K(t_2)$ với một $t_2$. Hàm $x^* - K$ liên tục, nên nó có một không điểm $t_0$ theo định lý giá trị trung gian.
3. Hàm $x^*$ liên tục và tuần hoàn, nên nó đạt giá trị lớn nhất và giá trị nhỏ nhất. Tại một điểm như vậy $x^{*\prime} = 0$, nên $x^* = K$ theo phần 2. Trong @ex:popu-seasons, các cực trị là $94.40$ gần $t = 0.518$ và $79.59$ gần $t = 0.933$. Một chương trình với bước $1/20000$ cho $K = 94.40$ và $K = 79.60$ tại các điểm lưới của các cực trị, khớp với các cực trị trong sai số $0.01$.
:::

::: solution exr:popu-period-map
Một chương trình Runge-Kutta với bước $1/20000$ cho $y = 1/x$ cho các con số sau. Qua một chu kỳ, $y(1) = e^{-r} y(0) + d$, nên các khoảng cách của $y$ co lại theo hệ số $e^{-r}$ mỗi năm.

| đại lượng | $r = 0.25$ | $r = 1$ | $r = 4$ |
| --- | --- | --- | --- |
| $x^*(0)$ | 84.84 | 80.16 | 70.85 |
| $P^k(50)$, $k = 1, \dots, 4$ | 55.00, 59.64, 63.83, 67.53 | 65.60, 74.11, 77.82, 79.29 | 70.31, 70.84, 70.85, 70.85 |
| hệ số $e^{-r}$ | 0.7788 | 0.3679 | 0.0183 |
| giá trị lớn nhất, thời điểm | 88.50 tại 0.537 | 94.40 tại 0.518 | 117.12 tại 0.444 |
| giá trị nhỏ nhất, thời điểm | 84.76 tại 0.951 | 79.59 tại 0.933 | 65.30 tại 0.878 |
| trung bình | 86.62 | 86.92 | 90.33 |

Mọi trung bình nằm giữa $86.60$ và $100$. Với $r$ nhỏ, quần thể thay đổi chậm, nó hầu như không cảm thấy mùa, và trung bình của nó ở gần trung bình điều hòa của $K$. Với $r$ lớn, nó theo $K$ sát hơn, dao động của nó lớn lên, và trung bình của nó đi về phía $100$. Cột $r = 1$ lặp lại @ex:popu-seasons để thử chương trình.
:::

::: solution exr:popu-ricker-two-cycle
1. Ta có $\ln q - \ln p = r(1 - p)$ và $\ln p - \ln q = r(1 - q)$. Cộng hai phương trình để được $r(2 - p - q) = 0$, nên $p + q = 2$.
2. Cho $p < q$. Vì $p > 0$, ta có thể viết $p = 1 - y$ và $q = 1 + y$ với $0 < y < 1$. Phương trình đầu của phần 1 là $\ln((1 + y)/(1 - y)) = r y$. Nhưng @eq:popu-artanh cho $\ln((1 + y)/(1 - y)) > 2y \ge r y$ với $r \le 2$, mâu thuẫn.
3. Ngược lại, giả sử $0 < y < 1$ là nghiệm của $h(y) = \ln((1 + y)/(1 - y)) - r y = 0$. Khi đó $f(1 - y) = (1 - y) e^{ry} = 1 + y$ và $f(1 + y) = (1 + y) e^{-ry} = 1 - y$, nên $\{1 - y, 1 + y\}$ là một chu trình chu kỳ $2$. Ta có $h(0) = 0$, $h'(y) = 2/(1 - y^2) - r$, nên $h'(0) = 2 - r < 0$, và $h''(y) = 4y/(1 - y^2)^2 > 0$ trên $(0, 1)$. Ngoài ra $h(y) \to \infty$ khi $y \to 1$. Vậy $h$ âm trên một khoảng $(0, \varepsilon)$ và có một không điểm trong $(0, 1)$. Một hàm lồi ngặt với $h(0) = 0$ có nhiều nhất một không điểm nữa, nên chu trình là duy nhất. Phép chia đôi với $r = 2.3$ cho $y = 0.5922$, nên chu trình là $\{0.4078, 1.5922\}$, như trong @ex:popu-ricker.
:::

::: solution exr:popu-critical-colony
1. Hằng số $1$ là một nghiệm của phương trình nhưng không bắt đầu tại $0$. Theo tính duy nhất $p < 1$ với mọi $t$, và ta có thể chia: $p'/(1 - p)^2 = \lambda$. Lấy tích phân từ $0$ tới $t$: $1/(1 - p(t)) - 1 = \lambda t$. Vậy $1 - p = 1/(1 + \lambda t)$, và $p = \lambda t/(1 + \lambda t)$.
2. $p(t)^m = 1/2$ có nghĩa là $\lambda t/(1 + \lambda t) = 2^{-1/m}$, tức là $1 + 1/(\lambda t) = 2^{1/m}$. Vậy trung vị là $t = 1/(\lambda(2^{1/m} - 1))$. Với $\lambda = 1$ nó là $1$ khi $m = 1$ và $13.93$ khi $m = 10$. Với $m$ lớn, $2^{1/m} - 1$ gần với $(\ln 2)/m$, nên trung vị gần với $m/(\lambda \ln 2)$, bằng $14.43$ khi $m = 10$.
3. Vì $\min(T, t) \ge 0$, trung bình của nó là $\int_0^t \mathbb{P}(T > s) \, ds = \int_0^t ds/(1 + \lambda s) = \ln(1 + \lambda t)/\lambda$. Khi $t \to \infty$, $\min(T, t)$ tăng tới $T$, và trung bình tiến tới $\infty$ theo định lý hội tụ đơn điệu. Nó chỉ tăng như một lôgarit: đàn chết hết với xác suất $1$, nhưng một số ít đàn tồn tại rất lâu.
:::

::: solution exr:popu-delay-oscillation
1. Cho $h(\lambda) = \lambda + \alpha e^{-\lambda}$. Khi đó $h'(\lambda) = 1 - \alpha e^{-\lambda}$, nên $h$ có giá trị nhỏ nhất tại $\lambda = \ln\alpha$, và $h(\ln\alpha) = \ln\alpha + 1 \le 0$ với $\alpha \le 1/e$. Vì $h(0) = \alpha > 0$, $h$ có một không điểm $\lambda$ trong $[\ln\alpha, 0)$. Hàm $v = e^{\lambda s}$ dương, và $v'(s) = \lambda e^{\lambda s} = -\alpha e^{-\lambda} e^{\lambda s} = -\alpha v(s - 1)$.
2. Với $s \ge s_0 + 1$ ta có $s - 1 \ge s_0$, nên $v'(s) = -\alpha v(s - 1) < 0$, và $v$ giảm trên $[s_0 + 1, \infty)$. Do đó $w(s) \ge 1$ với $s \ge s_0 + 2$. Cho $s \ge s_0 + 5/2$. Với $\sigma \in [s - \frac12, s]$ ta có $s_0 + 1 \le \sigma - 1 \le s - 1$, nên $v(\sigma - 1) \ge v(s - 1)$, và
$$ v(s - \tfrac12) \ge v(s - \tfrac12) - v(s) = \alpha \int_{s - 1/2}^{s} v(\sigma - 1) \, d\sigma \ge \frac{\alpha}{2} v(s - 1) . $$
Tương tự, $v(s) \ge \alpha \int_s^{s + 1/2} v(\sigma - 1) \, d\sigma \ge \frac{\alpha}{2} v(s - \frac12)$. Vậy $v(s) \ge (\alpha/2)^2 v(s - 1)$, tức là $w(s) \le 4/\alpha^2$.
3. Với $\sigma \ge s_0 + 1$, $(\ln v)'(\sigma) = v'(\sigma)/v(\sigma) = -\alpha w(\sigma)$. Lấy tích phân trên $[s - 1, s]$ với $s \ge s_0 + 2$: $\ln v(s) - \ln v(s - 1) = -\alpha \int_{s-1}^{s} w$, và đó là công thức cần chứng minh. Theo phần 2, $1 \le L \le 4/\alpha^2$. Cho $0 < \varepsilon < L$. Với $S$ lớn, $w \ge L - \varepsilon$ trên $[S, \infty)$, nên $w(s) \ge e^{\alpha(L - \varepsilon)}$ với $s \ge S + 1$. Do đó $L \ge e^{\alpha(L - \varepsilon)}$ với mọi $\varepsilon$ như vậy, và $L \ge e^{\alpha L}$. Tiếp tuyến của $e^y$ tại $y = 1$ cho $e^y \ge e y$, nên $e^{\alpha L} \ge e\alpha L > L$, vì $e\alpha > 1$ và $L > 0$. Đó là một mâu thuẫn.
4. Phần 3 cho thấy không nghiệm nào dương trên một khoảng $[s_0, \infty)$. Nếu $v < 0$ trên một khoảng như vậy, thì $-v$ là một nghiệm dương ở đó, vì phương trình là tuyến tính. Vậy mọi nghiệm đều dao động. Kết hợp với @thm:popu-delay-roots: với $1/e < \alpha < \pi/2$, các nghiệm của phương trình Hutchinson tuyến tính hóa tắt dần, nhưng chúng cắt qua điểm cân bằng hết lần này đến lần khác.
:::

::: solution exr:popu-periodic-effort
Đặt $\rho(t) = r - E(t)$, $b = r/K$ và $P(t) = \int_0^t \rho$. Khi đó $P(t + T) = P(t) + P(T)$, và $P(T) = T(r - \bar E)$. Với một nghiệm dương $x$, $y = 1/x$ là nghiệm của $y' = -\rho(t) y + b$, và
$$ y(t) = e^{-P(t)} \Big( y_0 + b \int_0^t e^{P(s)} \, ds \Big) . $$
Với $y_0 > 0$ biểu thức này dương và hữu hạn với mọi $t \ge 0$, nên $x = 1/y$ tồn tại với mọi $t \ge 0$.

1. Cho $\bar E < r$, nên $P(T) > 0$. Khi đó $y(T) = e^{-P(T)} y_0 + c$ với $c = b e^{-P(T)} \int_0^T e^{P} > 0$. Một nghiệm với $y(T) = y(0)$ có chu kỳ $T$, theo tính duy nhất, vì phương trình có chu kỳ $T$. Ánh xạ $y_0 \mapsto e^{-P(T)} y_0 + c$ có một điểm bất động duy nhất $y_0^* = c/(1 - e^{-P(T)}) > 0$. Vậy có đúng một nghiệm tuần hoàn dương $x^* = 1/y^*$. Với mọi nghiệm khác, $y(t) - y^*(t) = e^{-P(t)}(y_0 - y_0^*)$. Vì $P(t) = kP(T) + P(t - kT)$ với $0 \le t - kT < T$, $P(t) \to \infty$, và $y - y^* \to 0$. Hàm $y^*$ liên tục, tuần hoàn và dương, nên $y^* \ge \eta$ với một $\eta > 0$. Khi $t$ lớn, $y \ge \eta/2$, và $\lvert x - x^* \rvert = \lvert y - y^* \rvert/(y y^*) \le 2\lvert y - y^* \rvert/\eta^2 \to 0$. Lập luận không dùng dấu của $\rho(t)$ ở chỗ nào.
2. Hàm $\ln x^*$ có chu kỳ $T$ và đạo hàm $r - E(t) - (r/K) x^*$. Trung bình của đạo hàm này trên một chu kỳ là $0$, nên $r - \bar E - (r/K)\langle x^* \rangle = 0$, và $\langle x^* \rangle = K(1 - \bar E/r)$.
3. Cho $\bar E \ge r$, và đặt $C = T \max \lvert \rho \rvert$. Với $0 \le s \le t$, chia $[s, t]$ thành các chu kỳ trọn vẹn và một phần còn lại ngắn hơn $T$. Mỗi chu kỳ trọn vẹn đóng góp $T(r - \bar E) \le 0$, nên $P(t) - P(s) = \int_s^t \rho \le C$. Do đó $y(t) \ge b \int_0^t e^{P(s) - P(t)} \, ds \ge b t e^{-C} \to \infty$, và $x = 1/y \to 0$.
:::

::: solution exr:popu-variance
1. Viết $P_t(i, j)$ cho các xác suất chuyển. Xích không bùng nổ, như mục này đã chứng minh, nên theo @thm:ctq-backward
$$ \frac{d}{dt} P_t(1, j) = \lambda P_t(2, j) + \mu P_t(0, j) - (\lambda + \mu) P_t(1, j) . $$
Nhân với $s^j$ và lấy tổng theo $j$. Với $0 \le s < 1$, các số hạng của vế phải bị chặn bởi $2(\lambda + \mu) s^j$, nên chuỗi của nó hội tụ đều theo $t$. Vậy ta có thể lấy đạo hàm từng số hạng của chuỗi $F = \sum_j P_t(1, j) s^j$. Vì $0$ là trạng thái hấp thụ, $\sum_j P_t(0, j) s^j = 1$. Theo tính chất phân nhánh, $N(t)$ xuất phát từ $2$ là tổng của hai bản sao độc lập xuất phát từ $1$, nên $\sum_j P_t(2, j) s^j = F^2$. Điều này cho phương trình, và $F(s, 0) = s$.
2. Cố định $s$, và viết $E = e^{\rho t}$ và $u = s - 1 < 0$. Cho $\kappa = \lambda(E - 1)/\rho$, số này $\ge 0$ với cả hai dấu của $\rho$. Ta khẳng định rằng
$$ F(s, t) = 1 + \frac{E u}{1 - \kappa u} . $$
Mẫu số ít nhất là $1$, vì $\kappa u \le 0$. Tại $t = 0$, $E = 1$ và $\kappa = 0$, nên vế phải là $s$. Viết $D = 1 - \kappa u$ và $G = 1 + Eu/D$. Khi đó $G - 1 = Eu/D$ và $\lambda G - \mu = (\rho D + \lambda E u)/D = (\rho + \lambda u)/D$, vì $\rho\kappa = \lambda(E - 1)$. Ngoài ra $E' = \rho E$ và $\kappa' = \lambda E$, nên
$$ G' = \frac{\rho E u D + E u \cdot \lambda E u}{D^2} = \frac{E u (\rho + \lambda u)}{D^2} = (G - 1)(\lambda G - \mu) . $$
Đây là phương trình của phần 1, vì $(1 - G)(\mu - \lambda G) = (G - 1)(\lambda G - \mu)$. Vế phải của nó là một đa thức theo $F$, nên nghiệm là duy nhất, và $F = G$. Khai triển $G$ theo các lũy thừa của $u$: $G = 1 + Eu + E\kappa u^2 + \cdots$. Các đạo hàm $\partial_s F = \sum_j j P_t(1, j) s^{j-1}$ và $\partial_s^2 F$ tăng khi $s \uparrow 1$. Vậy theo định lý hội tụ đơn điệu $\mathbb{E}[N(t)] = E$ và $\mathbb{E}[N(t)(N(t) - 1)] = 2E\kappa = 2\lambda E(E - 1)/\rho$. Để thử lại, $s = 0$ cho $F(0, t) = 1 - E/(1 + \kappa) = \mu(E - 1)/(\lambda E - \mu)$, và đó là @eq:popu-extinct-by.
3. Với $N(0) = 1$, phương sai là $2\lambda E(E - 1)/\rho + E - E^2 = E(E - 1)(2\lambda/\rho - 1) = E(E - 1)(\lambda + \mu)/\rho$. Với $N(0) = m$, tính chất phân nhánh làm $N(t)$ thành một tổng của $m$ bản sao độc lập, nên các phương sai cộng lại. Với mười cá thể gốc tại $t = 5$, $E = e$, trung bình là $10e = 27.18$, và phương sai là $10 \cdot 11 \cdot e(e - 1) = 513.8$, với độ lệch chuẩn $22.67$. Độ phân tán gần lớn bằng trung bình. Đường cong $10 e^{0.2 t}$ mô tả trung bình của nhiều đàn, nhưng một đàn có thể ở xa nó, và $6.4$ phần trăm đã tuyệt chủng theo @ex:popu-colonists-time.
:::

::: solution exr:popu-allee-chance
1. Việc tới $L$ trước $0$ chỉ phụ thuộc vào xích nhảy. Xích nhảy đi từ $n$ lên với xác suất $p_n = \lambda_n/(\lambda_n + \mu_n)$ và xuống với xác suất $q_n = 1 - p_n$. Từ mọi trạng thái trong $\{1, \dots, L - 1\}$, xích đi thẳng lên $L$ trong vòng $L$ bước với xác suất ít nhất $\eta = p_1 p_2 \cdots p_{L-1} > 0$. Vậy nó tránh $\{0, L\}$ suốt $kL$ bước với xác suất nhiều nhất $(1 - \eta)^k$, và nó tới $\{0, L\}$ hầu chắc chắn. Tính Markov ở bước đầu tiên cho $h(n) = p_n h(n + 1) + q_n h(n - 1)$ với $1 \le n \le L - 1$, cùng với $h(0) = 0$ và $h(L) = 1$. Viết $d_n = h(n + 1) - h(n)$. Khi đó $p_n d_n = q_n d_{n-1}$, nên $d_n = (\mu_n/\lambda_n) d_{n-1}$ và $d_n = \pi_n d_0$. Lấy tổng, $1 = h(L) = d_0 \sum_{k=0}^{L-1} \pi_k$ và $h(m) = d_0 \sum_{k=0}^{m-1} \pi_k$.
2. $\lambda_n/n - \mu_n/n = 2n/(n + 5) - 1 = (n - 5)/(n + 5)$. Luật $g(x) = (x - 5)/(x + 5)$ tăng ngặt trên $[0, \infty)$, và nó âm phía dưới $5$ và dương phía trên.
3. Ở đây $\mu_i/\lambda_i = (i + 5)/(2i)$, nên $\pi_k = \binom{k + 5}{5}/2^k$. Các giá trị với $k = 0, \dots, 9$ là $1$, $3$, $5.25$, $7$, $7.875$, $7.875$, $7.2188$, $6.1875$, $5.0273$ và $3.9102$, với tổng $54.344$. Với quá trình tuyến tính, $\pi_k = 2^{-k}$ và $h(m) = (1 - 2^{-m})/(1 - 2^{-10})$.

| $m$ | 1 | 3 | 5 | 8 |
| --- | --- | --- | --- | --- |
| quá trình Allee | 0.0184 | 0.1702 | 0.4439 | 0.8355 |
| quá trình tuyến tính | 0.5005 | 0.8759 | 0.9697 | 0.9971 |

Ba con vật vượt qua $10$ với xác suất $0.17$ khi có hiệu ứng Allee, so với $0.88$ khi không có nó. Ngay cả khi xuất phát tại ngưỡng $5$, đàn thành công trong chưa đến một nửa số lần.
:::

::: solution exr:popu-lean
Đặt $y = 1 - x$, nên $0 < y < 1$ và khẳng định trở thành $(1 - y)e^{2y} < 1 + y$. `Real.hasSum_log_sub_log_of_abs_lt_one` của Mathlib cho chuỗi $\sum_k \frac{2}{2k + 1} y^{2k + 1}$ của $\ln(1 + y) - \ln(1 - y)$, và các số hạng của nó $\ge 0$. Vậy `sum_le_hasSum` với hai số hạng đầu cho $2y + \frac23 y^3 \le \ln(1 + y) - \ln(1 - y)$, do đó $2y < \ln((1 + y)/(1 - y))$. Áp dụng hàm mũ và nhân với $1 - y > 0$.

Tệp đã được kiểm tra với Mathlib; nó chỉ dùng các tiên đề `propext`, `Classical.choice` và `Quot.sound`.

```lean
import Mathlib

/-- The wedge inequality behind the Ricker map with `r = 2`:
for `0 < x < 1`, the image `x * exp (2 * (1 - x))` lies below `2 - x`. -/
theorem ricker_wedge (x : ℝ) (h0 : 0 < x) (h1 : x < 1) :
    x * Real.exp (2 * (1 - x)) < 2 - x := by
  obtain ⟨y, rfl⟩ : ∃ y, x = 1 - y := ⟨1 - x, by ring⟩
  have hy0 : 0 < y := by linarith
  have hy1 : y < 1 := by linarith
  have habs : |y| < 1 := by
    rw [abs_lt]
    constructor <;> linarith
  -- the series of `log (1 + y) - log (1 - y)` has positive terms
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one habs
  have hle := sum_le_hasSum (Finset.range 2)
    (fun i _ => mul_nonneg (mul_nonneg (by norm_num) (by positivity))
      (pow_pos hy0 _).le) hs
  rw [Finset.sum_range_succ, Finset.sum_range_one] at hle
  norm_num at hle
  have hy3 : 0 < y ^ 3 := pow_pos hy0 3
  have hlog : 2 * y < Real.log (1 + y) - Real.log (1 - y) := by nlinarith
  have hm : 0 < 1 - y := by linarith
  have hp : 0 < 1 + y := by linarith
  have hexp : Real.exp (2 * y) < (1 + y) / (1 - y) := by
    calc Real.exp (2 * y)
        < Real.exp (Real.log (1 + y) - Real.log (1 - y)) := Real.exp_lt_exp.mpr hlog
      _ = (1 + y) / (1 - y) := by
        rw [Real.exp_sub, Real.exp_log hp, Real.exp_log hm]
  have key : (1 - y) * Real.exp (2 * y) < 1 + y := by
    rw [lt_div_iff₀ hm] at hexp
    linarith
  have e : 2 * (1 - (1 - y)) = 2 * y := by ring
  rw [e]
  linarith
```
:::
