---
title: "Lời giải"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/solutions.md
source_hash: "c3bbb768"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pbt-cycles
1. Các đường tròn $r = 1$ và $r = 2$, nơi $r' = 0$. Với $0 < r < 1$ ta có $r' < 0$, với $1 < r < 2$ ta có $r' > 0$, và với $r > 2$ lại có $r' < 0$. Vậy các nghiệm rời xa $r = 1$ từ cả hai phía, tức là chu trình này đẩy, và tiến về $r = 2$ từ cả hai phía, tức là chu trình này hút.
2. Nếu $\mathbf{x}(t)$ là một nghiệm tuần hoàn thì $c \, \mathbf{x}(t)$ cũng vậy với mọi $c > 0$. Vậy mọi lân cận của một quỹ đạo tuần hoàn đều chứa những quỹ đạo tuần hoàn khác, và không quỹ đạo nào là chu trình giới hạn.
3. $E = \frac12 (x^2 + y^2)$ có $E' = \mu (1 - x^2) y^2$, bằng $1 \cdot (1 - 4) \cdot 1 = -3$ tại $(2, 1)$. Năng lượng giảm.
:::

::: answer chk:pbt-limit-sets
1. Nghiệm là $(\cos t, \sin t)$, nên $\omega(\boldsymbol{\xi})$ là đường tròn đơn vị.
2. Mọi nghiệm $(x_0 e^{-t}, y_0 e^{t})$ tồn tại với mọi $t \ge 0$. Nếu $y_0 \ne 0$ thì nó rời khỏi mọi tập bị chặn và $\omega(\boldsymbol{\xi})$ là tập rỗng. Nếu $y_0 = 0$ thì nó tiến tới $\mathbf{0}$, và $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$.
3. Không. Khi đó nghiệm nằm trong một tập compact, và theo @thm:pbt-limit-set tập giới hạn của nó liên thông, còn một tập gồm hai điểm thì không liên thông.
:::

::: answer chk:pbt-theorem
1. Tập giới hạn của nó chứa các điểm cân bằng: bốn đỉnh của hình vuông thuộc tập đó.
2. Một quỹ đạo tuần hoàn. Bao đóng của quỹ đạo là một tập compact trong mặt phẳng, nên @thm:pbt-poincare-bendixson áp dụng được, và không điểm cân bằng nào có thể nằm trong tập giới hạn.
3. Nghiệm $(1 + t, 0)$ không nằm trong tập compact nào, và tập giới hạn $\omega$ của nó là tập rỗng.
:::

::: answer chk:pbt-transversals
1. Với hệ thứ nhất, $\mathbf{f}(s, 0) = (0, -s)$, bằng $\mathbf{0}$ tại đầu mút $s = 0$ của đoạn đóng, nên đó không phải là một đoạn cắt ngang. Đoạn $\{ (s, 0) : a < s < 2 \}$ với $a > 0$ là một đoạn cắt ngang. Với $x' = x$, $y' = y$, trường $(s, 0)$ song song với đoạn, nên đó không phải là một đoạn cắt ngang.
2. Qua các điểm cân bằng. Tại đó $\mathbf{f} = \mathbf{0}$, và $\mathbf{n} \cdot \mathbf{f} = 0$ với mọi $\mathbf{n}$. Qua mọi điểm khác đều có một đoạn cắt ngang, như đã chỉ ra sau @def:pbt-transversal.
3. Nếu $\mathbf{x}(t^*) = \mathbf{x}(\sigma)$ với $\sigma \in [t_1, t_2]$ thì theo tính duy nhất, $\mathbf{x}(t^* - r) = \mathbf{x}(\sigma - r)$. Với $r > 0$ nhỏ, điểm này nằm trên cung trừ khi $\sigma = t_1$, nhưng theo cách chọn $t^*$ nó không nằm trên $C$. Vậy điểm duy nhất của cung mà nghiệm có thể quay lại là $\mathbf{q}_1$, điểm này cũng nằm trên đoạn.
:::

::: answer chk:pbt-trapping
1. Trên đường tròn $r = 2$, $r' = 2(1 - 4) < 0$, nên trường hướng hẳn vào trong đĩa, và theo @lem:pbt-boundary đĩa là một miền bẫy. Điểm cân bằng duy nhất của nó là $\mathbf{0}$, với ma trận Jacobi $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ có vết $2$ và định thức $2$, nên nó đẩy. Các giả thiết được thỏa mãn, và định lý tìm ra đường tròn đơn vị.
2. Hình vành khăn không chứa điểm cân bằng nào, nên không tập giới hạn nào của một nghiệm trong đó có thể chứa một điểm cân bằng.
3. $dE/dt = -x F(x) = -2 \cdot \big( \frac83 - 2 \big) = -\frac43$. Năng lượng giảm.
:::

::: answer chk:pbt-poincare-map
1. Mỗi vòng nhân khoảng cách với khoảng $0.2$. Vì $0.2^k = 10^{-6}$ khi $k = 6 / \log_{10} 5 \approx 8.6$, cần khoảng $9$ vòng.
2. Divergence của $J \nabla H = (H_y, -H_x)$ là $H_{yx} - H_{xy} = 0$, nên tích phân bằng $0$ và $P'(0) = 1$. Điều này phù hợp với các họ quỹ đạo đóng của những hệ như vậy.
3. $(3 - 2\ln 2) \cdot 5 = 8.07$, thấp hơn $11.61$ một lượng $3.54$. Số hạng hiệu chỉnh $7.014 \cdot 5^{-1/3} = 4.10$ đưa nó lên $12.17$.
:::

::: answer chk:pbt-next
1. Với $a = 2/3$, nghiệm quay về điểm xuất phát khi cả $t$ lẫn $\frac23 t$ đều là số nguyên, lần đầu tiên tại $t = 3$. Vậy mỗi quỹ đạo đều tuần hoàn với chu kỳ $3$, và $\omega(\boldsymbol{\xi})$ là quỹ đạo của $\boldsymbol{\xi}$.
2. Bước dùng định lý đường cong Jordan trong @thm:pbt-monotone. Một đường cong đóng trên mặt xuyến không nhất thiết chia cắt nó, nên nghiệm có thể quay lại đoạn cắt ngang ở bất kỳ phía nào của các lần cắt trước.
3. Con lắc có ngoại lực không phải là hệ ôtônôm. Khi viết thành một hệ ôtônôm, nó có thời gian là biến thứ ba, và trong ba chiều định lý không còn đúng.
:::

## Bài tập

::: solution exr:pbt-polar-cycle
Bán kính không đổi ở những chỗ $r' = 0$, nên các quỹ đạo tuần hoàn là các đường tròn $r = 1$, $r = 2$ và $r = 3$. Dấu của $r'$ dương trên $(0, 1)$, âm trên $(1, 2)$, dương trên $(2, 3)$ và âm trên $(3, \infty)$. Vậy các nghiệm tiến về $r = 1$ và $r = 3$ từ cả hai phía, và hai chu trình này hút, còn chúng rời xa $r = 2$ từ cả hai phía, và chu trình này đẩy. Với $|\boldsymbol{\xi}| = \frac52$, bán kính tăng tới $3$, nên $\omega(\boldsymbol{\xi})$ là đường tròn $r = 3$. Ngược thời gian, nó giảm về $2$, nên $\alpha(\boldsymbol{\xi})$ là đường tròn $r = 2$.
:::

::: solution exr:pbt-linear-omega
Mọi nghiệm đều tồn tại với mọi $t$. Mỗi tập giới hạn của $\mathbf{0}$ là $\{ \mathbf{0} \}$; cho $\boldsymbol{\xi} = (x_0, y_0) \ne \mathbf{0}$.

1. Nghiệm $(x_0 e^{-t}, y_0 e^{-2t})$ tiến tới $\mathbf{0}$, nên $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$. Khi $t \to -\infty$ nó rời khỏi mọi tập bị chặn, nên $\alpha(\boldsymbol{\xi})$ là tập rỗng.
2. Quỹ đạo là đường tròn bán kính $|\boldsymbol{\xi}|$, được chạy với chu kỳ $2\pi$, và $\omega(\boldsymbol{\xi}) = \alpha(\boldsymbol{\xi})$ là đường tròn này.
3. Nghiệm là $(x_0 e^{t}, y_0 e^{-t})$. $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ nếu $x_0 = 0$ và là tập rỗng trong trường hợp còn lại. $\alpha(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ nếu $y_0 = 0$ và là tập rỗng trong trường hợp còn lại.
4. Trong tọa độ cực, $r' = -r$ và $\theta' = 1$, nên $r = r_0 e^{-t}$. Do đó $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ và $\alpha(\boldsymbol{\xi})$ là tập rỗng.
:::

::: solution exr:pbt-is-transversal
1. Với $\mathbf{v} = (1, 0)$ và $\mathbf{n} = (0, 1)$ ta được $\mathbf{n} \cdot \mathbf{f}(s, 1) = -s - 1$. Nó không có nghiệm trên $[-c, c]$ khi và chỉ khi $c < 1$. Vậy đoạn là một đoạn cắt ngang khi $0 < c < 1$.
2. Ở đây $\mathbf{n} \cdot \mathbf{f}(s, 0) = -\sin s$. Bao đóng của đoạn thứ nhất chứa điểm cân bằng $(0, 0)$, nên nó không phải là một đoạn cắt ngang. Trên $[\frac12, 1]$ ta có $\sin s > 0$, nên đoạn thứ hai là một đoạn cắt ngang.
3. $\mathbf{f}(s, 0) = (0, -s)$. Trên một đoạn đóng $[a, b]$ với $0 < a$, nó không song song với $(1, 0)$ tại điểm nào, và với $\mathbf{n} = (0, -1)$ ta có $\mathbf{n} \cdot \mathbf{f} = s > 0$. Vậy các quỹ đạo cắt qua từ $y > 0$ sang $y < 0$, tức là đi xuống, và chạy theo chiều kim đồng hồ quanh $\mathbf{0}$.
:::

::: solution exr:pbt-annulus
1. $r r' = x x' + y y' = x^2 + y^2 - (x^2 + y^2)(x^2 + 2y^2) = r^2 - r^4 (1 + \sin^2 \theta)$, và $r^2 \theta' = x y' - y x' = x^2 + y^2$, vì các số hạng bậc ba triệt tiêu nhau: $-x y (x^2 + 2y^2) + y x (x^2 + 2y^2) = 0$.
2. Vì $1 \le 1 + \sin^2 \theta \le 2$, trên đường tròn $r = \frac12$ ta có $r' \ge \frac12 (1 - \frac12) > 0$, và trên đường tròn $r = 2$ ta có $r' \le 2 (1 - 4) < 0$. Vậy trường hướng hẳn vào trong $K = \{ \frac12 \le r \le 2 \}$, và theo @lem:pbt-boundary đây là một miền bẫy. Vì $\theta' = 1$, $K$ không có điểm cân bằng. Theo @thm:pbt-poincare-bendixson, $\omega(\boldsymbol{\xi})$ là một quỹ đạo tuần hoàn với mọi $\boldsymbol{\xi} \in K$.
3. Tại điểm của một quỹ đạo tuần hoàn nơi $r$ nhỏ nhất, $r' = 0$, nên $r^2 (1 + \sin^2 \theta) = 1$ và $r = (1 + \sin^2 \theta)^{-1/2} \ge 1/\sqrt2$. Tại điểm nơi $r$ lớn nhất, cũng có $r' = 0$, và $r \le 1$. Vậy quỹ đạo nằm trong $1/\sqrt2 \le r \le 1$.
:::

::: solution exr:pbt-polar-map
1. Phương trình bán kính là phương trình logistic, với nghiệm $r(t) = \big( 1 + (r_0^{-1} - 1) e^{-t} \big)^{-1}$. Vì $\theta' = 1$, thời gian quay về là $2\pi$, và
$$ P(r_0) = \big( 1 + (r_0^{-1} - 1) e^{-2\pi} \big)^{-1} . $$
2. Mẫu số giảm theo $r_0$, nên $P$ tăng. $P(r_0) = r_0$ nghĩa là $(r_0^{-1} - 1)(1 - e^{-2\pi}) = 0$, nên $r_0 = 1$. Đạo hàm là $P'(r_0) = e^{-2\pi} r_0^{-2} \big( 1 + (r_0^{-1} - 1) e^{-2\pi} \big)^{-2}$, bằng $e^{-2\pi}$ tại $r_0 = 1$.
3. Với $\partial r / \partial x = x/r$, divergence là $2(1 - r) - x^2/r - y^2/r = 2 - 3r$, bằng $-1$ trên đường tròn đơn vị. @eq:pbt-multiplier cho $P'(1) = e^{-2\pi}$.
:::

::: solution exr:pbt-multiplier
1. Đạo hàm của dòng của $r' = r h(r)$ theo $r_0$ là nghiệm của phương trình tuyến tính $u' = \big( h(r) + r h'(r) \big) u$, $u(0) = 1$, dọc theo nghiệm. Tại $r = \rho$ hệ số là $\rho h'(\rho)$, và thời gian quay về là $2\pi$, nên $P'(\rho) = e^{2\pi \rho h'(\rho)}$.
2. Trường là $x' = x h(r) - y$, $y' = y h(r) + x$. Divergence là $2h(r) + x h'(r) \frac{x}{r} + y h'(r) \frac{y}{r} = 2h(r) + r h'(r)$. Trên $r = \rho$ nó bằng $\rho h'(\rho)$, và tích phân của nó trên chu kỳ $2\pi$ cho phần 1.
3. $h(r) = (1 - r^2)(r^2 - 4)$ có $h'(r) = -2r(r^2 - 4) + 2r(1 - r^2)$, nên $h'(1) = 6$ và $h'(2) = -12$. Các nhân tử là $e^{12\pi}$ với $r = 1$, chu trình này đẩy, và $e^{-48\pi}$ với $r = 2$, chu trình này hút.
:::

::: solution exr:pbt-connected
Viết $\mathbf{f} = J \nabla H - \varepsilon H \nabla H$ với $\nabla H = \big( -\frac{2x}{1 + y^2}, -\frac{2y (1 - x^2)}{(1 + y^2)^2} \big)$.

1. Trên đường thẳng $x = 1$ ta có $H = 0$ và $H_y = 0$, nên $\mathbf{f} = (H_y, -H_x) = (0, \frac{2}{1 + y^2})$. Hàm $(1, y(t))$ với $y + y^3/3 = 2t + c$ là một nghiệm, và $y$ chạy qua toàn bộ $\mathbb{R}$, nên đường thẳng là một quỹ đạo. Đường thẳng $x = -1$ là một quỹ đạo được chạy theo chiều đi xuống. Một nghiệm xuất phát trong $S$ không thể chạm tới các đường thẳng này, vì khi đó nó sẽ là một trong hai quỹ đạo này, nên $S$ là bất biến.
2. $\frac{d}{dt} H = \nabla H \cdot J \nabla H - \varepsilon H \lVert \nabla H \rVert^2 = -\varepsilon H \lVert \nabla H \rVert^2$. Các vectơ $J \nabla H$ và $\nabla H$ trực giao và có cùng độ dài, nên $\mathbf{f} = \mathbf{0}$ chỉ ở những chỗ $\nabla H = \mathbf{0}$. Trong $S$ điều này có nghĩa là $x = 0$ và $y = 0$.
3. Trong $S$, $0 < H < 1$ trừ tại $\mathbf{0}$, nơi $H = 1$. Dọc theo nghiệm, $H$ giảm, nên nó có giới hạn $h \le H(\boldsymbol{\xi}) < 1$. Nếu $\mathbf{q} \in \omega(\boldsymbol{\xi}) \cap S$ thì $H = h$ trên toàn bộ quỹ đạo của $\mathbf{q}$, quỹ đạo này nằm trong $\omega(\boldsymbol{\xi})$ do tính bất biến. Vậy tại đó $\frac{d}{dt} H = 0$, $\nabla H(\mathbf{q}) = \mathbf{0}$, và $\mathbf{q} = \mathbf{0}$, mâu thuẫn với $H(\mathbf{0}) = 1 > h$.
4. Theo phần 3, $\omega(\boldsymbol{\xi})$ nằm trong $\bar S \setminus S$, hợp của hai đường thẳng. Một điểm $(1, y_0)$ thuộc tập đó nếu nghiệm đi qua ngày càng gần nó vào những thời điểm ngày càng muộn. Các vòng đi tới gần đường thẳng $x = 1$ tùy ý dọc theo những quãng đạt tới $|y|$ ngày càng lớn, nên điều này đúng với mọi $y_0$, và tương tự trên $x = -1$. Tập giới hạn không liên thông, nhưng nghiệm không bị chặn, nên @thm:pbt-limit-set không áp dụng được.
:::

::: solution exr:pbt-torus
1. Nếu $\{ j a \} = \{ k a \}$ với $j < k$ thì $(k - j) a$ là một số nguyên và $a$ là số hữu tỉ.
2. $N + 1$ số $\{ k a \}$, $0 \le k \le N$, nằm trong $N$ khoảng $[\frac{i}{N}, \frac{i + 1}{N})$, nên có hai số, $\{ j a \}$ và $\{ k a \}$ với $j < k$, nằm trong cùng một khoảng. Đặt $m = k - j \ge 1$. Khi đó $\{ m a \}$ bằng $\{ k a \} - \{ j a \}$ hoặc $1 + \{ k a \} - \{ j a \}$, nên nó nằm trong $[0, \frac1N)$ hoặc trong $(1 - \frac1N, 1)$. Theo phần 1, nó khác $0$.
3. Đặt $\delta = \{ m a \} \in (0, \frac1N)$. Các số $\{ i m a \} = i \delta$, $0 \le i < 1/\delta$, chạy qua $[0, 1)$ với bước $\delta$, nên mọi khoảng có độ dài $\frac1N$ đều chứa một trong các số đó. Nếu $\{ m a \} = 1 - \delta$ thì các số $\{ i m a \} = 1 - i \delta$ cũng làm như vậy. Vì $N$ tùy ý, tập này trù mật. Các số $\{ k a \}$ với $k \ge K$ là các số $\{ K a \} + \{ k a \}$ theo modulo $1$, một phép quay của cùng tập đó, nên chúng cũng trù mật. Bây giờ cho $(u, v)$ là một điểm của mặt xuyến và $\boldsymbol{\xi} = (\theta_1, \theta_2)$. Lấy $\tau \in [0, 1)$ với $\theta_1 + \tau \equiv u$. Tại các thời điểm $t = \tau + k$, nghiệm ở tại $(u, \theta_2 + \tau a + k a)$, và với vô hạn giá trị $k$, tọa độ thứ hai đi tới gần $v$ theo modulo $1$ hơn bất kỳ khoảng cách cho trước nào. Vậy $(u, v) \in \omega(\boldsymbol{\xi})$.
:::

::: solution exr:pbt-glycolysis-corners
1. Trên cạnh trái, $x' = a y$ chỉ triệt tiêu tại $(0, 0)$. Trên cạnh trên, $y' = -x^2 b/a$ chỉ triệt tiêu tại $(0, b/a)$. Trên cạnh xiên, $(x + y)' = b - x$ chỉ triệt tiêu tại $(b, b/a)$. Trên cạnh thẳng đứng $x = x_c$, đạo hàm $x' = -x_c + y (a + x_c^2)$ chỉ triệt tiêu tại đầu trên $(x_c, y_c)$ với $y_c = x_c / (a + x_c^2)$. Trên cạnh dưới, $y' = b > 0$.
2. Tại $(0, 0)$ trường là $(0, b)$, và tại đó $x'' = -x' + a y' + 2 x x' y + x^2 y' = a b > 0$. Vậy $y \approx b t$ và $x \approx \frac12 a b t^2$, ở trong $K$. Tại $(0, b/a)$, $x' = b > 0$ và $y' = 0$. Lấy đạo hàm $y' = b - a y - x^2 y$ ta được $y'' = -a y' - 2 x x' y - x^2 y' = 0$ và $y''' = -a y'' - 2 x'^2 y - 4 x x' y' - 2 x x'' y - x^2 y'' = -2 b^2 \cdot \frac{b}{a} < 0$. Vậy $y(t) = \frac{b}{a} - \frac{b^3}{3a} t^3 + O(t^4)$ xuống dưới cạnh trên trong khi $x$ tăng, ở trong $K$. Tại $(b, b/a)$ trường là $\frac{b^3}{a} (1, -1)$, dọc theo cạnh xiên, và $(x + y)'' = -x' < 0$, nên $x + y$ xuống dưới $b + b/a$ trong khi $x$ tăng vượt quá $b$ và $y$ xuống dưới $b/a$. Tại $(x_c, y_c)$, $x' = 0$ và $y' = b - y_c (a + x_c^2) = b - x_c < 0$. Khi đó $x'' = -x' + y' (a + x^2) + 2 x x' y = (b - x_c)(a + x_c^2) < 0$, nên $x$ xuống dưới $x_c$, và $y$ xuống dưới $y_c$ với $(x + y)' < 0$. Trong mỗi trường hợp, nghiệm ở lại trong $K$ với $t > 0$ nhỏ, và @lem:pbt-boundary áp dụng được.
3. Điểm đó là nghiệm của $x + x / (a + x^2) = b + b/a = 8.1$. Tại $x = 7.9$ vế trái là $8.0264 < 8.1$, và tại $x = 8$ nó là $8.1248 > 8.1$. Phương pháp chia đôi cho $x_c = 7.9748$ và $y_c = 0.1252$.
:::

::: solution exr:pbt-compute
Với @alg:pbt-poincare-map trên nửa trục $x$ dương, các bước $h$ từ $0.004$ khi $\mu \le 1$ giảm xuống $0.0005$ khi $\mu = 10$, và phương pháp cát tuyến cho $P(s) - s$:

| $\mu$ | $s^*$ | $T$ | $(3 - 2\ln 2)\mu$ | $\int_0^T \operatorname{div} \mathbf{f}$ |
|---|---|---|---|---|
| $0.1$ | $2.0001$ | $6.2871$ | $0.161$ | $-0.629$ |
| $0.5$ | $2.0025$ | $6.3807$ | $0.807$ | $-3.240$ |
| $1$ | $2.0086$ | $6.6633$ | $1.614$ | $-7.059$ |
| $2$ | $2.0199$ | $7.6299$ | $3.227$ | $-18.18$ |
| $5$ | $2.0215$ | $11.612$ | $8.069$ | $-85.45$ |
| $10$ | $2.0143$ | $19.078$ | $16.137$ | $-311.8$ |

1. Khi $\mu$ nhỏ, chu kỳ gần với $2\pi = 6.2832$, và khi $\mu$ lớn, nó tiến tới $(3 - 2\ln 2)\mu$ một cách chậm chạp: tại $\mu = 10$ số hạng chính lệch $2.94$, tức là $15\%$.
2. Giá trị lớn nhất của $x$ đạt được ở chỗ $x' = y = 0$, nên nó là $s^*$, và theo tính đối xứng, giá trị lớn nhất của $|x|$ cũng là $s^*$. Với mọi giá trị $\mu$ này, nó lệch khỏi $2$ không quá $0.022$.
3. Với $\mu \le 2$, một sai phân trung tâm của $P$ với $\delta = 10^{-3}$ cho cùng các số như tích phân, chính xác tới ba chữ số. Với $\mu = 5$ và $\mu = 10$, nhân tử $e^{-85}$ hoặc $e^{-312}$ nhỏ hơn rất nhiều so với sai số làm tròn của $P$, và tỉ sai phân chỉ trả về nhiễu làm tròn; chỉ có tích phân cho được nhân tử.
:::

::: solution exr:pbt-lean
Trường bán kính triệt tiêu tại $r = 1$, điều mà `norm_num` kiểm tra. Đạo hàm của một hằng số là $0$, tức `hasDerivAt_const`, và viết lại mục tiêu bằng định lý thứ nhất là xong định lý thứ hai. Với tập giới hạn, `mem_omegaLimit_iff_frequently` nói rằng $\mathbf{p}$ nằm trong `omegaLimit atTop ϕ {p}` khi mọi lân cận $n$ của $\mathbf{p}$ đều gặp $\varphi_t(\{ \mathbf{p} \})$ với $t$ lớn tùy ý. Ở đây $\varphi_t(\mathbf{p}) = \mathbf{p} \in n$ với mọi $t$. Tệp đã được kiểm tra với Mathlib.

```lean
import Mathlib

open Filter Topology

theorem radial_field_one : (1 : ℝ) * (1 - 1 ^ 2) = 0 := by norm_num

theorem radius_one_solves (t : ℝ) :
    HasDerivAt (fun _ : ℝ => (1 : ℝ)) ((1 : ℝ) * (1 - 1 ^ 2)) t := by
  rw [radial_field_one]
  exact hasDerivAt_const t 1

theorem fixed_mem_omegaLimit {α : Type*} [TopologicalSpace α]
    (ϕ : ℝ → α → α) (p : α) (h : ∀ t, ϕ t p = p) :
    p ∈ omegaLimit atTop ϕ {p} := by
  rw [mem_omegaLimit_iff_frequently]
  intro n hn
  refine Frequently.of_forall fun t => ⟨p, rfl, ?_⟩
  show ϕ t p ∈ n
  rw [h t]
  exact mem_of_mem_nhds hn
```
:::

::: solution exr:pbt-semistable
1. $r' = 0$ tại $r = 1$, nên đường tròn đơn vị là một quỹ đạo tuần hoàn. Với $0 < r < 1$, $r' > 0$ và $r$ tăng tới một giới hạn $\le 1$, giới hạn này phải là một nghiệm của $r(1 - r)^2$, nên nó bằng $1$. Với $r_0 > 1$, $r' \ge r_0 (r_0 - 1)^2 > 0$ chừng nào $r \ge r_0$, nên $r$ tăng không bị chặn.
2. Ở đây $h(r) = (1 - r)^2$ và $h'(1) = 0$, nên theo @exr:pbt-multiplier, $P'(1) = e^0 = 1$. Divergence $2h + r h' = 2(1 - r)^2 - 2r(1 - r)$ triệt tiêu trên $r = 1$, nên @eq:pbt-multiplier cũng cho $1$.
3. Nó là một chu trình giới hạn, vì hình vành khăn $\frac12 < r < 2$ không chứa quỹ đạo tuần hoàn nào khác. Nó không hút, vì các nghiệm xuất phát bên ngoài nó rời khỏi mọi tập bị chặn. Nó không đẩy, vì các nghiệm xuất phát bên trong nó tiến tới nó.
:::

::: solution exr:pbt-omega-intersection
Viết $T_s = \{ \varphi_t(\boldsymbol{\xi}) : t \ge s \}$.

1. Nếu $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$ với $t_k \to \infty$ thì với mỗi $s$, mọi điểm trong số này, trừ hữu hạn điểm, đều nằm trong $T_s$, nên $\mathbf{q} \in \overline{T_s}$. Ngược lại, nếu $\mathbf{q} \in \overline{T_k}$ với mỗi số nguyên $k$ thì có một $t_k \ge k$ với $|\varphi_{t_k}(\boldsymbol{\xi}) - \mathbf{q}| < 1/k$, nên $\mathbf{q} \in \omega(\boldsymbol{\xi})$.
2. Giao của các tập đóng là một tập đóng.
3. Các phần đuôi của $\varphi_s(\boldsymbol{\xi})$ là $T_{s + s'}$, $s' \ge 0$. Vì các phần đuôi giảm dần, giao của các bao đóng của $T_u$ theo $u \ge s$ bằng giao theo $u \ge 0$.
4. Nếu nghiệm của $\boldsymbol{\xi}$ nằm trong $K$ với mọi $t \le 0$ thì $\alpha(\boldsymbol{\xi})$ là một tập con khác rỗng, compact, liên thông và bất biến của $K$, và $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \alpha(\boldsymbol{\xi})) \to 0$ khi $t \to -\infty$. Nghiệm của $\mathbf{y}' = -\mathbf{f}(\mathbf{y})$ xuất phát từ $\boldsymbol{\xi}$ là $\mathbf{y}(t) = \varphi_{-t}(\boldsymbol{\xi})$, nằm trong $K$ với $t \ge 0$. Tập giới hạn $\omega$ của nó là $\alpha(\boldsymbol{\xi})$, và các quỹ đạo của hai trường là cùng những tập hợp, nên @thm:pbt-limit-set cho $-\mathbf{f}$ cho ta khẳng định.
:::

::: solution exr:pbt-encloses
1. Lấy một $\boldsymbol{\xi} \in K$ bất kỳ. Nghiệm của nó ở lại trong $K$, và $\omega(\boldsymbol{\xi}) \subseteq K$ không chứa điểm cân bằng nào, nên theo @thm:pbt-poincare-bendixson nó là một quỹ đạo tuần hoàn $\Gamma$.
2. Theo @thm:phpl-orbit-encloses, phần bên trong của $\Gamma$ chứa một điểm cân bằng, điểm này không thuộc $K$. Tập $\{ r > b \}$ liên thông, không bị chặn và không giao với $\Gamma$, nên nó nằm bên ngoài $\Gamma$. Vậy điểm cân bằng nằm trong đĩa $r < a$. Đĩa này liên thông và không giao với $\Gamma$, và nó gặp phần bên trong của $\Gamma$, nên nó nằm bên trong $\Gamma$.
3. Theo @exr:phpl-dulac-annulus với $B = 1$ trên vành $D = \{ a' < r < b' \}$, trong đó $a'$ hơi nhỏ hơn $a$ và $b'$ hơi lớn hơn $b$ sao cho divergence vẫn âm, $D$ chứa nhiều nhất một quỹ đạo đóng. Phần 1 cho một quỹ đạo như vậy.
:::

::: solution exr:pbt-saddle-square
Cho $\mathbf{f} = J \nabla H - \varepsilon H \nabla H$ với $H = \sin x \sin y$. Đạo hàm của nó là $D\mathbf{f} = J D^2 H - \varepsilon (H D^2 H + \nabla H \nabla H^{\mathsf{T}})$.

1. Mỗi cạnh của $Q$ là một hợp của các quỹ đạo: các đỉnh là điểm cân bằng và các cạnh mở là quỹ đạo, như đã chỉ ra sau @eq:pbt-saddle-cycle. Một nghiệm xuất phát trên biên thì ở lại trên biên, và @lem:pbt-boundary cho thấy tập compact $Q$ là một miền bẫy.
2. Tại $\mathbf{c}$, $\nabla H = \mathbf{0}$, $H = 1$ và $D^2 H = -I$, nên $D\mathbf{f} = -J + \varepsilon I = \begin{pmatrix} \varepsilon & -1 \\ 1 & \varepsilon \end{pmatrix}$, với các trị riêng $\varepsilon \pm i$: một điểm tiêu đẩy. Tại $(0, 0)$, $H = 0$, $\nabla H = \mathbf{0}$ và $D^2 H = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, nên $D\mathbf{f} = J D^2 H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, một điểm yên ngựa. Tại các đỉnh khác, $D^2 H = \pm \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, nên chúng cũng là các điểm yên ngựa.
3. Bên trong $Q$, $\frac{d}{dt} H = -\varepsilon H \lVert \nabla H \rVert^2 < 0$ ở ngoài $\mathbf{c}$. Trên một quỹ đạo tuần hoàn, $H$ sẽ quay về giá trị ban đầu của nó, điều không thể xảy ra với một hàm giảm ngặt. Biên gồm các điểm cân bằng và các quỹ đạo không đóng.
4. Các đỉnh là những điểm cân bằng trong $Q$ không đẩy, nên @thm:pbt-trapping không áp dụng được.
:::

::: solution exr:pbt-lienard-apply
1. $g(x) = \mu (x^4 - 1)$ là hàm chẵn và $h(x) = x$ là hàm lẻ, dương khi $x > 0$. $G(x) = \mu (x^5/5 - x) = \mu x (x^4/5 - 1)$ âm trên $(0, a)$ với $a = 5^{1/4}$. Trên $(a, \infty)$ nó dương, tăng vì $G' = g > 0$ khi $x > 1$, và tiến tới $\infty$. Theo @prop:pbt-lienard, có đúng một quỹ đạo tuần hoàn.
2. Hệ Rayleigh là $x' = y$, $y' = -x + (1 - y^2) y$. Theo @exr:phpl-lienard, dọc theo các nghiệm của nó, $u = \sqrt3 \, y$ và $w = u'$ là nghiệm của hệ van der Pol với $\mu = 1$. Ánh xạ $(x, y) \mapsto (u, w) = \big( \sqrt3 \, y, \sqrt3 (-x + (1 - y^2) y) \big)$ là một vi phôi của mặt phẳng, với ánh xạ ngược $y = u/\sqrt3$ và $x = (1 - y^2) y - w/\sqrt3$, và nó giữ cố định $\mathbf{0}$. Nó biến quỹ đạo thành quỹ đạo. Vậy tính duy nhất và tính hút của chu trình van der Pol được chuyển sang phương trình Rayleigh.
3. $G(x) = x^5/5 - \frac53 x^3 + 4x = x \big( \frac15 z^2 - \frac53 z + 4 \big)$ với $z = x^2$. Tam thức bậc hai có biệt thức $\frac{25}{9} - \frac{16}{5} = -\frac{19}{45} < 0$, nên nó dương, và $G > 0$ trên $(0, \infty)$, không đổi dấu lần nào. Không có nghiệm dương $a$, và các giả thiết không được thỏa mãn. Trong trường hợp này hoàn toàn không có quỹ đạo tuần hoàn: trong mặt phẳng Liénard, $E = \frac12 (x^2 + y^2)$ có $E' = -x G(x) \le 0$, với dấu bằng chỉ trên trục $y$, nên $E$ không thể quay về giá trị ban đầu dọc theo một quỹ đạo đóng.
:::

::: solution exr:pbt-bendixson-paper
1. Bendixson xét một nửa đường cong tích phân ở lại trong một miền bị chặn. Ông chứng tỏ rằng các điểm giới hạn của nó tạo thành một đường cong tích phân đóng khi không có điểm kỳ dị nào trong số chúng. Khi có hữu hạn điểm kỳ dị, tập giới hạn cũng có thể gồm các điểm kỳ dị được nối với nhau bởi các đường cong tích phân. Đó là @thm:pbt-poincare-bendixson và @cor:pbt-general. Các hàm $X$ và $Y$ của ông liên tục với các đạo hàm riêng cấp một liên tục, yếu hơn các hàm giải tích của Poincaré.
2. Ông lấy một đoạn mà các đường cong cắt qua theo một chiều, như trong @def:pbt-transversal. Ông khép một cung của đường cong giữa hai lần cắt bằng một phần của đoạn và lập luận rằng đường cong không thể quay lại phần bị chặn. Ông coi việc đường cong đóng này chia cắt mặt phẳng là điều đã biết, như thường lệ vào thời đó; chứng minh chặt chẽ đầu tiên của định lý đường cong Jordan, của Veblen, ra đời năm 1905.
3. Tiêu chuẩn của ông nói rằng nếu $\frac{\partial X}{\partial x} + \frac{\partial Y}{\partial y}$ giữ nguyên một dấu và không đồng nhất bằng $0$ trong một miền đơn liên thì không có đường cong tích phân đóng nào trong miền đó. Chứng minh là định lý Green áp dụng cho miền bên trong đường cong. @thm:phpl-dulac là tiêu chuẩn này cho trường $B \mathbf{f}$, và trường hợp của Bendixson là $B = 1$.
:::

::: solution exr:pbt-vanderpol-paper
1. Van der Pol viết $\ddot v - \varepsilon (1 - v^2) \dot v + v = 0$ cho một mạch đèn ba cực, sau khi đổi thang đo điện áp và thời gian. Đây là @eq:pbt-van-der-pol với $x = v$ và $\mu = \varepsilon$. Tham số này đo độ mạnh của lực cản phi tuyến, lực cản này bơm năng lượng vào khi biên độ nhỏ và rút năng lượng ra khi biên độ lớn, đối lại với lực hồi phục của mạch dao động.
2. Đường đẳng khuynh có hệ số góc $k$ là đường cong $-x + (1 - x^2) y = k y$, tức là $y = x / (1 - x^2 - k)$. Với $k = 0$ nó là $y = x / (1 - x^2)$, với các tiệm cận tại $x = \pm 1$, và đường đẳng khuynh có hệ số góc vô hạn là trục $x$. Vẽ các nét ngắn có hệ số góc $k$ trên các đường cong này với $k = 0, \pm 1, \pm 2$ và đi theo chúng từ $(0.5, 0)$ và $(3, 0)$, ta được một đường cong đóng đi qua $(\pm 2.01, 0)$, gần với @fig:pbt-opening.
3. Khi $\varepsilon$ lớn, ông thấy rằng chu kỳ tăng tỉ lệ với $\varepsilon$, tức thời gian hồi phục, và vẽ những pha tích tụ chậm và những bước nhảy nhanh của @fig:pbt-relaxation. Số hạng chính $(3 - 2\ln 2)\mu$ cho $8.07$ khi $\mu = 5$ và $16.14$ khi $\mu = 10$, so với các giá trị tính được $11.61$ và $19.08$. Với số hạng hiệu chỉnh $7.014 \, \mu^{-1/3}$ của @sec:pbt-poincare-map, các ước lượng là $12.17$ và $19.39$, lệch $5\%$ và $1.6\%$.
:::
