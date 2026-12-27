---
title: Lời giải
source: content/N4-ordinary-differential-equations/01-first-order/solutions.md
source_hash: "d954e48a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:foe-models
1. Các mô hình làm nguội và pha trộn là tuyến tính. Cả bốn mô hình đều tách biến, vì trong mỗi mô hình $f$ chỉ phụ thuộc vào trạng thái. Vật rơi và quần thể không tuyến tính.
2. Với $v > v_T$, tích phân là $\frac{v_T}{2} \ln \frac{v + v_T}{v - v_T}$, và nghiệm là $v(t) = v_T \coth\big( gt/v_T + c \big)$, với $\coth c = 2$, tức là $c = \frac12 \ln 3$. Tốc độ giảm về $v_T$ và không đạt tới nó, vì $\coth > 1$ trên $(0, \infty)$.
3. Ở đây $T - 200 = -190 e^{-kt}$, và $T(4) = 50$ cho $e^{-4k} = 150/190 = 15/19$. Vậy $T(8) = 200 - 190 (15/19)^2 = 200 - 118.4 = 81.6^\circ$.
:::

::: answer chk:foe-isoclines
1. Đường đẳng tà có hệ số góc $c$ là đường thẳng $y = t + c$, có hệ số góc $1$. Đường đẳng tà có hệ số góc $1$ là $y = t + 1$, và dọc theo nó trường có đúng hệ số góc của chính đường thẳng đó. Vậy $y = t + 1$ là nghiệm là một đường thẳng.
2. Với $\beta(t) = t^2$ ta có $\beta' = 2t$ và $f(t, \beta) = t^2 - t^2 = 0$. Vậy $\beta' > f(t, \beta)$ với $t > 0$, và $\beta$ là một hàng rào trên. Một nghiệm $y = at^2 + bt + c$ cần $2at + b = (a - 1)t^2 + bt + c$ với mọi $t$, nên $a = 1$, $b = 2a = 2$ và $c = b = 2$. Nghiệm là $t^2 + 2t + 2$.
3. Hệ số góc $y^2 - t$ âm ở nơi $y^2 < t$, tức là ở bên phải parabol $t = y^2$, giữa hai nửa $y = \pm\sqrt{t}$ của nó. Ở đó các nghiệm giảm.
:::

::: answer chk:foe-exact
1. Ở đây $M = y \cos t + 2t$ và $N = \sin t - 1$, nên $M_y = \cos t = N_t$, và phương trình là toàn phần trên mặt phẳng. Một hàm thế là $F = y \sin t + t^2 - y$.
2. Ở đây $M_y = 1$ và $N_t = 2$, nên $(N_t - M_y)/M = 1/y$ chỉ phụ thuộc vào $y$, và trường hợp 2 của @prop:foe-integrating-factor cho $\mu = y$ với $y > 0$. Phương trình $y^2 + (2ty - y^2 e^y) y' = 0$ là toàn phần, với hàm thế $F = t y^2 - (y^2 - 2y + 2) e^y$.
3. Mức $F = 1$ là đồ thị của một hàm theo $t$ trên toàn đường thẳng, vì $y \mapsto F(t, y)$ tăng từ $-\infty$ tới $\infty$. Nó tránh gốc tọa độ, nơi $F = 0$. Ngoài gốc tọa độ, $N = t^2 + 3y^2 > 0$, nên theo định lý hàm ẩn, hàm này khả vi và là nghiệm của phương trình với mọi $t$.
:::

::: answer chk:foe-substitutions
1. Với $v = y/t$, @eq:foe-homogeneous-v trở thành $t v' = 1$, nên $v = \ln|t| + C$ và $y = t \ln|t| + Ct$. Như một phương trình tuyến tính, $y' - y/t = 1$ có thừa số tích phân $1/t$, và $(y/t)' = 1/t$ cho cùng đáp số.
2. Đây là một phương trình Bernoulli với $n = 3$, nên $w = y^{-2}$ thỏa mãn $w' - 2w = -2t$.
3. Cả hai vế triệt tiêu với $y = 1$. Ở đây $q_1 + 2 q_2 y_1 = -2 + 2 = 0$ và $q_2 = 1$, nên @eq:foe-riccati-known là $v' = -1$, $v = C - t$, và $y = 1 + 1/(C - t)$. Phương trình là $y' = (y - 1)^2$, và đây là các nghiệm tìm được bằng tách biến của nó.
:::

::: answer chk:foe-phase-line
1. Các điểm cân bằng là $k\pi$ với $k$ nguyên, và $f'(k\pi) = \cos k\pi = (-1)^k$. Vậy các bội chẵn của $\pi$ là điểm đẩy và các bội lẻ là điểm hút. Các mũi tên hướng lên trên $(0, \pi)$ và hướng xuống trên $(\pi, 2\pi)$, và mẫu này lặp lại với chu kỳ $2\pi$.
2. Các điểm cân bằng là $0$ và $1$. Tại $1$, $f'(1) = -1$, một điểm hút. Tại $0$, $f'(0) = 0$ và tiêu chuẩn không áp dụng được. Vì $f = y^2(1 - y) > 0$ ở cả hai phía của $0$ gần nó, các nghiệm nằm dưới $0$ đi lên tới $0$ và các nghiệm nằm trên $0$ đi lên và rời xa: $0$ là nửa ổn định.
3. Không. Giá trị $0.1$ nằm dưới điểm đẩy $0.2$, nên quần thể giảm và đạt tới $0$ trong thời gian hữu hạn.
:::

::: answer chk:foe-bifurcations
1. Các điểm cân bằng là nghiệm của $y^2 - 2y + r = 0$, nên $y = 1 \pm \sqrt{1 - r}$. Với $r < 1$ có hai điểm, một điểm hút $1 - \sqrt{1 - r}$ và một điểm đẩy $1 + \sqrt{1 - r}$, và với $r > 1$ không có điểm nào, mọi mũi tên đều hướng lên. Giá trị rẽ nhánh duy nhất là $r = 1$, một rẽ nhánh yên-nút.
2. Các điểm cân bằng là $y = \ln r$ với $r > 0$, và không có điểm nào với $r \le 0$. Vậy $r = 0$ là một giá trị rẽ nhánh. Nhưng nó không phải là một rẽ nhánh yên-nút tại một điểm của mặt phẳng: $f_y = -e^y$ không bao giờ triệt tiêu, và khi $r$ giảm về $0$, điểm hút duy nhất $\ln r$ đi ra $-\infty$ thay vì gặp một điểm đẩy.
3. Với $r = 1$, các điểm cân bằng là $-1$, $0$ và $1$, và $0$ là một điểm đẩy. Giá trị $-0.1$ nằm trong $(-1, 0)$, nơi $f < 0$, nên $y(t) \to -1$.
:::

::: answer chk:foe-numerics
1. Ở đây $s_1 = 0$, $s_2 = s_3 = 1$ và $s_4 = 2$, nên $y_1 = \tfrac16 (0 + 2 + 2 + 2) = 1 = 1^2$. Vế phải chỉ phụ thuộc vào $t$, nên bước này là công thức Simpson, chính xác với các đa thức bậc không quá $3$.
2. Thừa số là $1 - h + h^2/2 - h^3/6 + h^4/24$, đa thức Taylor bậc $4$ của $e^{-h}$. Nó dương với mọi $h$, và nhỏ hơn $1$ khi và chỉ khi $0 < h < 2.785$. Với $h$ lớn hơn, các giá trị tính được tăng, dù nghiệm giảm.
3. Với một phương pháp cấp $4$, sai số của lần chạy thứ hai bằng khoảng $1/16$ sai số của lần chạy thứ nhất, nên hiệu $0.0001$ bằng khoảng $15$ lần sai số của lần chạy thứ hai. Sai số của $2.4513$ vào khoảng $0.0001/15 \approx 7 \cdot 10^{-6}$.
:::

## Bài tập

::: solution exr:foe-classify
1. Riccati, với $q_0 = t^2$, $q_1 = 0$ và $q_2 = 1$.
2. Tuyến tính.
3. Tách biến, vì $y' = t(y + y^3)$, và Bernoulli với $n = 3$.
4. Toàn phần, vì $M_y = 1 = N_t$, và tuyến tính, vì $y' = -(y + 2t)/(t + 1)$. Một hàm thế là $F = ty + t^2 + y$.
5. Đẳng cấp, vì vế phải là $(1 + v)/(1 - v)$ với $v = y/t$.

Với phương trình 2, thừa số tích phân là $(100 + t)^4$, và $\big( (100 + t)^4 x \big)' = (100 + t)^4$. Vậy $(100 + t)^4 x = (100 + t)^5/5 + C$, và $x(0) = 0$ cho $C = -100^5/5$:
$$ x(t) = \frac{100 + t}{5} - \frac{100^5}{5 (100 + t)^4} . $$
Nồng độ $x/(100 + t)$ dần tới $\tfrac15$, nồng độ của dòng chảy vào.
:::

::: solution exr:foe-isoclines-linear
Đường đẳng tà có hệ số góc $c$ là đường thẳng $y = t - c$. Đường đẳng tà có hệ số góc $1$ là $y = t - 1$, một đường thẳng có hệ số góc $1$, nên nó là một nghiệm. Phía trên nó hệ số góc nhỏ hơn $1$, và phía dưới nó hệ số góc lớn hơn $1$, nên các nghiệm tiến lại gần nó từ cả hai phía. Công thức cho $y = t - 1 + Ce^{-t}$, và độ lệch $Ce^{-t}$ so với đường thẳng dần tới $0$.
:::

::: solution exr:foe-sine
Các điểm cân bằng trong $[-2\pi, 2\pi]$ là $-2\pi, -\pi, 0, \pi, 2\pi$. Vì $f'(k\pi) = (-1)^k$, các điểm $\pm\pi$ là điểm hút và $0, \pm 2\pi$ là điểm đẩy. Nghiệm với $y(0) = 1$ tăng tới $\pi$. Nghiệm với $y(0) = 3$ cũng tăng tới $\pi$, vì $3 < \pi$. Với $y(0) = -4$ ta có $-2\pi < -4 < -\pi$ và $\sin(-4) > 0$, nên nghiệm tăng tới $-\pi$.
:::

::: solution exr:foe-cooling
Cho $t$ tính bằng giờ kể từ nửa đêm. Khi đó $T - 20 = 10 e^{-kt}$, và $T(1) = 28$ cho $e^{-k} = 0.8$, nên $k = \ln 1.25 = 0.2231$. Nhiệt độ $37^\circ$ nghĩa là $10 e^{-kt} = 17$, nên $t = -\ln 1.7/k = -2.38$. Thời điểm tử vong là khoảng $2$ giờ $23$ phút trước nửa đêm, vào khoảng $21{:}37$.
:::

::: solution exr:foe-solve-exact
Ở đây $M_y = e^{ty} + ty e^{ty} = N_t$, nên phương trình là toàn phần trên mặt phẳng. Với $(t_0, y_0) = (0, 0)$, @eq:foe-rectangle-potential cho
$$ F(t, y) = \int_0^t 2s \, ds + \int_0^y \big( t e^{ts} + 2s \big) ds = t^2 + e^{ty} - 1 + y^2 . $$
Nghiệm với $y(0) = 1$ thỏa mãn $e^{ty} + t^2 + y^2 = 2$. Nó là một hàm của $t$ chừng nào $N = t e^{ty} + 2y \ne 0$. Dọc theo đường mức, $N = 0$ tại hai điểm $(\pm 1.0936, \mp 0.3663)$, tìm được bằng phương pháp Newton trên hai phương trình $F = 2$ và $N = 0$. Vậy nghiệm tồn tại trên $(-1.0936, 1.0936)$, và tiếp tuyến của nó trở thành thẳng đứng ở cả hai đầu. Tập mức là một đường cong đóng, vì trên nó $t^2 + y^2 \le 2$.
:::

::: solution exr:foe-mu-t
Ở đây $M_y - N_t = 2y - y = y$, và $(M_y - N_t)/N = 1/t$ chỉ phụ thuộc vào $t$. Vậy $\mu'/\mu = 1/t$ và $\mu = t$. Phương trình $(t^3 + t y^2 + t^2) + t^2 y \, y' = 0$ là toàn phần, với hàm thế
$$ F = \frac{t^4}{4} + \frac{t^2 y^2}{2} + \frac{t^3}{3} . $$
Giá trị tại $(1, 1)$ là $\frac14 + \frac12 + \frac13 = \frac{13}{12}$. Vậy
$$ y = \frac{1}{t} \sqrt{\frac{13}{6} - \frac{t^4}{2} - \frac{2t^3}{3}} , $$
trên khoảng chứa $t = 1$ mà trên đó biểu thức dưới căn dương.
:::

::: solution exr:foe-bernoulli-solve
Ở đây $n = 2$, và $w = 1/y$ là nghiệm của $w' - w/t = -t$. Thừa số $1/t$ cho $(w/t)' = -1$, nên $w = t(C - t)$ và
$$ y = \frac{1}{t (C - t)} . $$
Điều kiện $y(1) = y_0$ cho $C = 1 + 1/y_0 > 1$. Nghiệm đi ra vô cực khi $t \to C$, nên không có $y_0 > 0$ nào mà nghiệm tồn tại trên toàn $[1, \infty)$. Nó tồn tại trên $[1, 1 + 1/y_0)$. Nghiệm không, mà phép đổi biến bỏ sót, tồn tại với mọi $t$.
:::

::: solution exr:foe-homogeneous
Ở đây $F(v) = v^2 + 2v$, và @eq:foe-homogeneous-v là $t v' = v^2 + v$. Các nghiệm của $v^2 + v = 0$ cho các tia $y = 0$ và $y = -t$. Với các nghiệm khác, phân tích thành phân thức đơn giản cho
$$ \ln \Big| \frac{v}{v + 1} \Big| = \ln t + c , \qquad \frac{v}{v + 1} = Ct , \qquad v = \frac{Ct}{1 - Ct} , $$
nên $y = Ct^2/(1 - Ct)$. Giá trị $y(1) = 1$ cho $C = \frac12$, và $y = t^2/(2 - t)$ đi ra vô cực khi $t \to 2$.
:::

::: solution exr:foe-riccati-t
Với $y = t$, cả hai vế bằng $1$. Ở đây $q_0 = 1 - t^2$, $q_1 = 0$ và $q_2 = 1$, nên @eq:foe-riccati-known là $v' = -2tv - 1$. Thừa số $e^{t^2}$ cho $(e^{t^2} v)' = -e^{t^2}$, nên
$$ v(t) = e^{-t^2} \Big( C - \int_0^t e^{s^2} ds \Big) , \qquad y = t + \frac{e^{t^2}}{C - \int_0^t e^{s^2} ds} . $$
Nghiệm với $y(0) = 0$ chính là $y = t$, mà công thức chỉ đạt tới khi $C \to \infty$. Nghiệm với $y(0) = 1$ có $C = 1$. Nó đi ra vô cực tại điểm $t^*$ mà ở đó $\int_0^{t^*} e^{s^2} ds = 1$. Vì $t \le \int_0^t e^{s^2} ds \le t e^{t^2}$, ta được $t^* \le 1$, và $t^* e^{t^{*2}} \ge 1$, điều này cho $t^* \ge 0.652$. Công thức Simpson cho $t^* = 0.795$.
:::

::: solution exr:foe-transcritical
Các điểm cân bằng là $0$ và $r$, và $f_y = r - 2y$ bằng $r$ tại $0$ và bằng $-r$ tại $r$. Với $r < 0$, $0$ là một điểm hút và $r$ là một điểm đẩy. Với $r > 0$, $0$ là một điểm đẩy và $r$ là một điểm hút. Với $r = 0$, phương trình là $y' = -y^2$, và $0$ là nửa ổn định. Biểu đồ là hai đường thẳng $y = 0$ và $y = r$, cắt nhau tại gốc tọa độ, mỗi đường liền ở một phía và đứt ở phía kia. Vậy $r = 0$ là một giá trị rẽ nhánh. @prop:foe-saddle-node không áp dụng được, vì $f_r = y = 0$ tại $(0, 0)$.

Khi có $\varepsilon$, các điểm cân bằng là nghiệm của $y^2 - ry - \varepsilon = 0$, với biệt thức $r^2 + 4\varepsilon$. Với $\varepsilon > 0$, biệt thức dương với mọi $r$, luôn có hai điểm cân bằng đơn, và @lem:foe-no-bifurcation cho thấy không có rẽ nhánh. Với $\varepsilon < 0$, biệt thức triệt tiêu tại $r = \pm 2\sqrt{-\varepsilon}$, nơi $y = r/2$, $f_{yy} = -2$ và $f_r = y \ne 0$. Vậy đó là hai rẽ nhánh yên-nút, và không có điểm cân bằng nào với $|r| < 2\sqrt{-\varepsilon}$.
:::

::: solution exr:foe-exact-test-proof
Tích phân thứ hai là $\int_{y_0}^y N(t, s) \, ds$, và tích phân thứ nhất không phụ thuộc vào $y$. Vậy $F_y = N(t, y)$ theo định lý cơ bản của giải tích. Với $F_t$, tích phân thứ nhất cho $M(t, y_0)$. Trong tích phân thứ hai, $N_t$ liên tục trên hình chữ nhật, nên ta có thể lấy đạo hàm dưới dấu tích phân:
$$ \begin{aligned} F_t(t, y) &= M(t, y_0) + \int_{y_0}^y N_t(t, s) \, ds \\ &= M(t, y_0) + \int_{y_0}^y M_y(t, s) \, ds = M(t, y_0) + M(t, y) - M(t, y_0) = M(t, y) . \end{aligned} $$
Các đoạn của đường đi nằm trong $R$, vì $R$ là một hình chữ nhật. Trên một tập có hình dạng khác, chúng có thể đi ra ngoài tập, và khi đó cần đến bổ đề Poincaré.
:::

::: solution exr:foe-continuous-f
1. Với $0 \le t \le 1$, $y' = -2(1 - t) = -2\sqrt{(1 - t)^2}$, vì $1 - t \ge 0$. Với $t > 1$, cả hai vế bằng $0$. Tại $t = 1$, cả hai đạo hàm một phía đều bằng $0$.
2. Hàm $f(y) = -2\sqrt{|y|}$ không Lipschitz gần $0$, vì $f(y)/y \to -\infty$ khi $y \to 0^+$. Chứng minh dùng điều kiện Lipschitz hai lần: trong phần 1, nơi tính duy nhất của nghiệm làm cho một nghiệm đi qua một điểm cân bằng là hằng, và trong phần 3, nơi nó làm cho $G$ dần tới vô cực. Ở đây $G(z) = \int_1^z ds/(-2\sqrt{s}) = 1 - \sqrt{z}$ dần tới giá trị hữu hạn $1$ khi $z \to 0$, là thời điểm nghiệm đến nơi.
3. Hàm $0$ và hàm của phần 1 đều là nghiệm của phương trình và đều triệt tiêu tại $t = 1$.
:::

::: solution exr:foe-monotone
Trước hết cho $a < b$ trong $J$ với $y(a) = y(b)$. Ta chứng minh $y$ hằng trên $[a, b]$. Nếu không, $y$ có một giá trị trên $[a, b]$ lớn hơn $y(a)$ hoặc nhỏ hơn nó; xét trường hợp thứ nhất, và cho $y$ đạt giá trị lớn nhất trên $[a, b]$ tại $m$, với $Y = y(m) > y(a)$. Với $c$ thỏa mãn $y(a) < c < Y$, cho $p$ là thời điểm cuối cùng trong $[a, m]$ với $y(p) = c$. Khi đó $y > c$ trên $(p, m]$, nên $f(c) = y'(p) \ge 0$. Cho $q$ là thời điểm đầu tiên trong $[m, b]$ với $y(q) = c$. Khi đó $y > c$ trên $[m, q)$, nên $f(c) = y'(q) \le 0$. Vậy $f = 0$ trên $(y(a), Y)$, và trên $(y(a), Y]$ theo tính liên tục. Cố định một $c$ như vậy và thời điểm $p$ của nó. Trên $(p, m)$, các giá trị của $y$ nằm trong $(c, Y]$, nên ở đó $y' = f(y) = 0$, và $y(p) = y(m)$, tức là $c = Y$, điều này sai.

Bây giờ giả sử $y$ không đơn điệu. Khi đó có $t_1 < t_2 < t_3$ với $y(t_2)$ lớn hơn cả $y(t_1)$ và $y(t_3)$, hoặc nhỏ hơn cả hai. Trong trường hợp thứ nhất, theo định lý giá trị trung gian, một giá trị $c$ nằm ngặt giữa $\max(y(t_1), y(t_3))$ và $y(t_2)$ được đạt tại một thời điểm $a \in (t_1, t_2)$ và tại một thời điểm $b \in (t_2, t_3)$. Theo phần đầu, $y$ hằng trên $[a, b]$, khoảng này chứa $t_2$, nhưng $y(t_2) \ne c$. Trường hợp thứ hai tương tự.
:::

::: solution exr:foe-normal-form
1. Tại $(1, 0)$: $f = 1 - 0 - 1 = 0$, $f_y = -1 + e^{-y} = 0$, $f_{yy} = -e^{-y} = -1$ và $f_r = 1$. Theo @prop:foe-saddle-node, $\rho''(0) = 1 > 0$, nên $\rho$ có một cực tiểu, và có hai điểm cân bằng với $r > 1$ và không có điểm nào với $r < 1$.
2. Với $e^{-y} = 1 - y + y^2/2 - \dots$, phương trình là $f = (r - 1) - y^2/2 + O(y^3)$. Vậy $f = 0$ cho $y \approx \pm\sqrt{2(r - 1)}$.
3. Với $r = 1.02$, phần 2 cho $\pm 0.2$. Phương pháp Newton cho $y + e^{-y} = 1.02$ từ $\pm 0.3$ cho $0.2069$ và $-0.1935$. Độ lệch so với $\pm 0.2$ đến từ số hạng $y^3/6$, số hạng này dịch cả hai nghiệm lên khoảng $y^2/6 \approx 0.007$.
:::

::: solution exr:foe-bernoulli-history
Chia cho $y^n$: $a y^{-n} \, dy = y^{1 - n} p \, dx + b q \, dx$. Với $v = y^{1 - n}$ ta có $dv = (1 - n) y^{-n} \, dy$, nên
$$ \frac{a \, dv}{1 - n} = v p \, dx + b q \, dx , $$
một phương trình tuyến tính đối với $v$. Với $P = \int p \, dx$, thừa số tích phân $e^{-(1 - n)P/a}$ cho
$$ v = e^{(1 - n)P/a} \Big( C + \frac{(1 - n) b}{a} \int e^{-(1 - n)P/a} q \, dx \Big) . $$
Với phương pháp thứ hai, thay $y = uv$ vào phương trình: $a (u \, dv + v \, du) = uv p \, dx + b u^n v^n q \, dx$. Chọn $v$ với $a \, dv = v p \, dx$, tức là $v = e^{P/a}$. Khi đó $a v \, du = b u^n v^n q \, dx$, đó là phương trình tách biến $a u^{-n} du = b v^{n - 1} q \, dx$. Hai phương pháp cho cùng các nghiệm.
:::

::: solution exr:foe-riccati-history
1. Với $y = v/t$, $y' = v'/t - v/t^2$, và phương trình $y' = y^2 - 2/t^2$ trở thành $t v' = v^2 + v - 2 = (v + 2)(v - 1)$. Theo biến $s = \ln t$, đây là $dv/ds = (v + 2)(v - 1)$, một phương trình tách biến. Các nghiệm hằng $v = 1$ và $v = -2$ cho $y = 1/t$ và $y = -2/t$. Với các nghiệm khác, $\frac13 \ln |(v - 1)/(v + 2)| = s + c$, nên
$$ \frac{v - 1}{v + 2} = C t^3 , \qquad y = \frac{1 + 2Ct^3}{t (1 - Ct^3)} . $$
2. Với $m = 0$, phương trình $y' = a y^2 + b$ là tách biến. Nếu $ab > 0$ thì $y = \sqrt{b/a} \, \tan\big( a \sqrt{b/a} \, (t - t_0) \big)$. Nếu $ab < 0$ thì $y = -\sqrt{-b/a} \, \tanh\big( a \sqrt{-b/a} \, (t - t_0) \big)$, và còn có các nghiệm hằng $\pm\sqrt{-b/a}$ và các nghiệm với $\coth$ thay cho $\tanh$.
3. Ở đây $q_0 = b t^m$, $q_1 = 0$ và $q_2 = a$, nên @eq:foe-riccati-second là $u'' + ab \, t^m u = 0$. Với $m = 1$, $a = 1$ và $b = -1$, đó là phương trình Airy $u'' = tu$ của @ex:foe-airy, phương trình gắn với ví dụ xuyên suốt $y' = y^2 - t$.
:::

::: solution exr:foe-pitchfork-compute
Với phần 1, một lần đổi dấu của $f(r, \cdot)$ giữa hai điểm lưới khoanh vùng một không điểm, và phương pháp chia đôi tìm ra nó. Không điểm $0$ là một lần đổi dấu với mọi $r$, kể cả với $r = 0$, nơi $f = -y^3$. Một lưới các giá trị $y$ không chứa $0$ như một điểm lưới thì tránh được việc có không điểm nằm đúng trên lưới. Phương pháp tìm ra $0$ với mỗi $r$ và $\pm\sqrt{r}$ với $r > 0$, và dấu của $f_y$ đánh dấu $0$ bằng nét đứt với $r > 0$.

Với phần 2, mỗi nghiệm dần tới một điểm hút, nên các giá trị cuối chỉ nằm trên các điểm hút. Một điểm đẩy chỉ đạt được từ một giá trị ban đầu nằm đúng trên nó. Gần $r = 0$, sự tiến lại gần diễn ra chậm: tại $r = 0$, các nghiệm giảm như $t^{-1/2}$, và với $r \ne 0$ nhỏ, tốc độ là $|r|$ tại $0$ và $2r$ tại $\pm\sqrt{r}$. Vậy tại $t = 50$, các giá trị cuối gần gốc tọa độ trải ra thành một dải.

Với $y' = ry + y^3 - y^5$, các điểm cân bằng khác không là nghiệm của $y^4 - y^2 - r = 0$, nên $y^2 = \big( 1 \pm \sqrt{1 + 4r} \big)/2$. Với $-\frac14 < r < 0$, cả hai giá trị đều dương, và có bốn điểm cân bằng khác không: cặp ngoài là các điểm hút, cặp trong là các điểm đẩy, và $0$ là một điểm hút. Vậy hai điểm hút và điểm hút $0$ cùng tồn tại khi và chỉ khi $-\frac14 < r < 0$. Tại $r = -\frac14$, cặp ngoài và cặp trong gặp nhau trong hai rẽ nhánh yên-nút, và tại $r = 0$, cặp trong gặp $0$ trong một rẽ nhánh chĩa ba dưới tới hạn. Nếu $r$ tăng chậm từ $-1$, trạng thái ở tại $0$ cho tới $r = 0$ rồi nhảy tới một nhánh ngoài. Nếu sau đó $r$ giảm, trạng thái ở lại trên nhánh ngoài cho tới $r = -\frac14$ rồi nhảy về $0$. Đây là hiện tượng trễ của @sec:foe-bifurcations.
:::

::: solution exr:foe-lean
Bổ đề `hasDerivAt_id'` cho đạo hàm $1$ của $s \mapsto s$, và `HasDerivAt.const_mul`, `HasDerivAt.exp` và `HasDerivAt.mul` là các quy tắc cho một thừa số hằng, cho $\exp$ của một hàm và cho một tích. Lệnh `convert h using 1` đưa mỗi khẳng định về một đẳng thức giữa hai đạo hàm, và `ring` chứng minh đẳng thức đó.

```lean
open Real

example (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.exp (2 * s)) (2 * Real.exp (2 * t)) t := by
  have h := ((hasDerivAt_id' t).const_mul 2).exp
  convert h using 1
  ring

example : (fun s : ℝ => Real.exp (2 * s)) 0 = 1 := by simp

example (c t : ℝ) :
    HasDerivAt (fun s : ℝ => c * Real.exp (2 * s)) (2 * (c * Real.exp (2 * t))) t := by
  have h := (((hasDerivAt_id' t).const_mul 2).exp).const_mul c
  convert h using 1
  ring

example (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.exp (-s) * Real.exp s) 0 t := by
  have h := ((hasDerivAt_neg t).exp).mul (Real.hasDerivAt_exp t)
  convert h using 1
  ring
```

Ví dụ cuối cũng suy ra từ $e^{-t} e^t = 1$, một hằng số. Điểm chính của bài tập là quy tắc đạo hàm của tích, mà chứng minh của @prop:foe-integrating-factor dùng ở dạng $(\mu y)' = \mu' y + \mu y'$.
:::
