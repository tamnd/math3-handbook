---
title: Bài tập
source: content/C24-control-theory/05-lyapunov-control/exercises.md
source_hash: "99f2dcc5"
translator: agent
reviewed_by: ""
---

::: exercise exr:lyct-cubic-rate {level=1}
Xét $x' = -x^3$ trên $\mathbb{R}$.

1. Chỉ ra rằng $|\varphi_t(x)| \le 1 / \sqrt{2t}$ với mọi $x$ và mọi $t > 0$. Vậy sau thời gian $t$ mỗi nghiệm đều nằm dưới cùng một cận, bất kể điểm xuất phát của nó.
2. Tìm thời gian mà nghiệm xuất phát từ $x = 1$ cần để tới $0.01$, và so sánh nó với thời gian cho $x' = -x$.
:::

::: exercise exr:lyct-which-k {level=1}
Những hàm nào trong các hàm sau trên $[0, \infty)$ thuộc lớp $\mathcal{K}$, và những hàm nào thuộc lớp $\mathcal{K}_\infty$? (a) $r^{1/3}$. (b) $1 - e^{-r}$. (c) $r - \sin r$. (d) $r (1 + \cos r)$.
:::

::: exercise exr:lyct-clf-square {level=1}
Với $x' = x^2 + u$ trên $\mathbb{R}$, chỉ ra rằng $V = \frac12 x^2$ là một hàm Lyapunov điều khiển. Tính luật điều khiển Sontag @eq:lyct-sontag và vòng kín, và quyết định xem $V$ có tính chất điều khiển nhỏ hay không.
:::

::: exercise exr:lyct-disk-three {level=1}
Cho $h = 1 - |x|^2$ trên $\mathbb{R}^2$, nên $C = \{ h \ge 0 \}$ là hình tròn đơn vị đóng. Dùng @thm:lyct-nagumo để quyết định xem $C$ có bất biến dương đối với mỗi hệ sau hay không.

1. $x_1' = -x_2$, $x_2' = x_1$.
2. $x_1' = -x_1 + x_2^2$, $x_2' = -x_2$.
3. $x_1' = x_2$, $x_2' = -x_1 + x_2$.
:::

::: exercise exr:lyct-spikes {level=2}
1. Dựng một hàm liên tục $g \colon [0, \infty) \to [0, \infty)$ sao cho $\int_0^t g$ có một giới hạn hữu hạn khi $t \to \infty$, trong khi $g(k) = k$ với mỗi số nguyên $k \ge 2$. Dùng các tam giác có chiều cao $k$ quanh các điểm $k$.
2. Chỉ ra rằng một hàm $g \ge 0$ có đạo hàm bị chặn và tích phân hội tụ thì dần tới $0$.
:::

::: exercise exr:lyct-iss-product {level=2}
Chỉ ra rằng $x' = -x^3 + xu$ trên $\mathbb{R}$ ổn định từ đầu vào tới trạng thái. Tìm $\chi$ và $\alpha$ cho @eq:lyct-iss-lyapunov với $V = \frac12 x^2$, và hàm $\gamma$ mà chứng minh của @thm:lyct-iss cho với $\alpha_1(r) = \alpha_2(r) = \frac12 r^2$. So sánh nó với điểm cân bằng cho một đầu vào hằng $u = s > 0$.
:::

::: exercise exr:lyct-small-input {level=2}
Xét $x' = -x + xu$ trên $\mathbb{R}$, hệ này không ổn định từ đầu vào tới trạng thái.

1. Chỉ ra rằng $|x(t)| \le e^{-t/2} |x(0)|$ với mỗi điều khiển chấp nhận được có $|u(t)| \le \frac12$ với hầu hết mọi $t$.
2. Chỉ ra rằng không có cận như vậy cho các đầu vào với $|u| \le 1$.
3. Giải thích vì sao cận trong phần 1 không cần số hạng $\gamma(\lVert u \rVert_t)$.
:::

::: exercise exr:lyct-swing-sharp {level=2}
Phần 4 của @thm:lyct-swing-up chặn luật điều khiển bởi $(4/3)^{3/2} k$, sau khi bỏ thừa số $|\cos \theta|$. Chỉ ra rằng cận này tốt nhất có thể: tìm một trạng thái với $-2 \le E \le 0$ tại đó $|k E \theta' \cos \theta| = (4/3)^{3/2} k$.
:::

::: exercise exr:lyct-square-brockett {level=2}
Xét $x_1' = x_2^2$, $x_2' = u$ trên $\mathbb{R}^2$.

1. Chỉ ra rằng ánh xạ $(x, u) \mapsto (x_2^2, u)$ không đưa một lân cận của $(0, 0)$ lên một lân cận của $0$. Từ @thm:lyct-brockett hãy kết luận rằng không có luật điều khiển Lipschitz địa phương $k$ nào với $k(0) = 0$ làm gốc tọa độ ổn định tiệm cận.
2. Chỉ ra khẳng định mạnh hơn: không có điều khiển chấp nhận được nào lái một điểm xuất phát với $x_1(0) > 0$ về gốc tọa độ, kể cả theo giới hạn $t \to \infty$.
3. Phần tuyến tính tại gốc tọa độ có điều khiển được không?
:::

::: exercise exr:lyct-swing-compute {level=2 compute=true}
Dùng luật điều khiển của @ex:lyct-swing-weak, với việc chuyển sang $u = 2\theta + 2\theta'$ trong tập $Q$. Xuất phát gần trạng thái đứng yên ở đáy, tại $\theta = \pi$ và $\theta' = 0.1$. Với các bước Runge-Kutta có độ dài bước $0.001$, tìm, với $k = 0.12$ và với $k = 0.06$, thời điểm trạng thái đi vào $Q$ và giá trị lớn nhất của $|u|$ trước thời điểm đó. Kiểm tra rằng năng lượng tăng ở mỗi bước trước khi chuyển, và so sánh giá trị lớn nhất của $|u|$ với phần 4 của @thm:lyct-swing-up.
:::

::: exercise exr:lyct-backstep-double {level=2}
Áp dụng @thm:lyct-backstepping cho $x_1' = x_2$, $x_2' = u$, với $V = \frac12 x_1^2$, $\alpha(x_1) = -a x_1$ và các hằng số $a > 0$ và $c > 0$.

1. Tìm luật điều khiển và đa thức đặc trưng $s^2 + ps + q$ của vòng kín.
2. Tìm $a$ và $c$ cho nghiệm kép $-2$.
3. Chỉ ra rằng các cặp $(p, q)$ mà phương pháp cuốn chiếu có thể cho là đúng các cặp với $1 < q \le 1 + p^2 / 4$ và $p > 0$. Vậy nó không thể cho nghiệm kép $-\frac12$.
:::

::: exercise exr:lyct-cascade-slow {level=3}
Xét hệ nối tầng $x' = -x + xz$, $z' = -z^3$ trên $\mathbb{R}^2$. Phần thứ nhất không ổn định từ đầu vào tới trạng thái, như Mục 5.4 chỉ ra cho $x' = -x + xu$.

1. Giải hệ: chỉ ra rằng $x(t) = x(0) \exp(-t + I(t))$, trong đó $I(t) = (\sqrt{1 + 2 z_0^2 t} - 1) / z_0$ với $z_0 = z(0) \ne 0$.
2. Chỉ ra rằng $|I(t)| \le \sqrt{2t}$ và $|x(t)| \le \sqrt e \, |x(0)|$ với mọi $t \ge 0$.
3. Chứng minh rằng gốc tọa độ ổn định tiệm cận toàn cục. Vậy giả thiết ổn định từ đầu vào tới trạng thái trong @thm:lyct-cascade là đủ nhưng không cần.
:::

::: exercise exr:lyct-bounded-damping {level=3}
Với @eq:lyct-affine, cho $V$ thỏa các giả thiết của @prop:lyct-damping, và dùng luật điều khiển bị chặn
$$ u = -\frac{b(x)^{\mathsf T}}{\sqrt{1 + |b(x)|^2}} . $$

1. Chỉ ra rằng $|u| < 1$ và luật điều khiển thuộc lớp $C^1$.
2. Chứng minh rằng gốc tọa độ ổn định tiệm cận toàn cục đối với vòng kín. Mệnh đề không áp dụng được cho luật điều khiển này, nên hãy đưa ra chứng minh.
3. Với bộ dao động $x_1' = x_2$, $x_2' = -x_1 + u$ và $V = \frac12 |x|^2$, chỉ ra rằng $|x(t)| \ge |x(0)| - t$. Từ đó kết luận rằng vòng kín không ổn định mũ toàn cục: không có $C$ và $\mu > 0$ nào cho $|x(t)| \le C e^{-\mu t} |x(0)|$ với mọi điểm xuất phát.
:::

::: exercise exr:lyct-cubic-error {level=3}
Gốc tọa độ của $x' = -x^3$ ổn định tiệm cận toàn cục nhưng không ổn định mũ.

1. Cho $\gamma > 0$. Giải $x' = -x^3 + \gamma x$ bằng phép đổi biến $y = 1/x^2$, và chỉ ra rằng mỗi nghiệm với $x(0) \ne 0$ dần tới $\sqrt\gamma$ hoặc tới $-\sqrt\gamma$.
2. Cho $\delta > 0$. Chỉ ra rằng mỗi nghiệm của $x' = -x^3 + \delta$ dần tới $\delta^{1/3}$.
3. Giải thích vì sao phần 2 của @prop:lyct-robust sẽ cho một giới hạn không quá $M \delta$ với một hằng số $M$, và vì sao cận này không đúng ở đây với $\delta$ nhỏ.
:::

::: exercise exr:lyct-wall {level=3}
Một vật trên một đường thẳng có vị trí $x$ và vận tốc $v$, với $x' = v$, $v' = u$ và $|u| \le 1$. Một bức tường đặt tại $x = 0$, và vật phải giữ $x \ge 0$. Đặt
$$ S = \{ (x, v) : x \ge 0 , \ v \ge 0 \} \cup \{ (x, v) : v < 0 , \ x \ge \tfrac12 v^2 \} . $$

1. Chỉ ra rằng từ mỗi điểm xuất phát ngoài $S$ mỗi điều khiển cho $x(t) < 0$ tại một thời điểm nào đó.
2. Đưa ra một điều khiển giữ $x(t) \ge 0$ với mọi $t \ge 0$ từ mỗi điểm xuất phát trong $S$. Xét riêng trường hợp $v \ge 0$.
3. Chỉ ra rằng với mọi tập mở $D$ và mọi $\alpha$, hàm $h(x, v) = x$ đều không phải là một hàm chắn điều khiển theo nghĩa của @def:lyct-cbf, kể cả khi $u$ có thể nhận mọi giá trị thực.
:::

::: exercise exr:lyct-clf-square-plus {level=3}
Cho $V$ là một hàm Lyapunov điều khiển cho @eq:lyct-affine, và đặt $W = V + V^2$.

1. Chỉ ra rằng $W$ là một hàm Lyapunov điều khiển. Dùng $1 + 2V > 0$.
2. Chỉ ra rằng $W$ có tính chất điều khiển nhỏ nếu $V$ có tính chất đó.
3. Chỉ ra rằng nói chung các luật điều khiển Sontag của $V$ và của $W$ khác nhau, và tính cả hai cho $x' = x + u$ với $V = \frac12 x^2$.
:::

::: exercise exr:lyct-lean-sontag {level=2 lean=true}
Cho $a$ và $b$ là các số thực với $b \ne 0$, và đặt $k = -(a + \sqrt{a^2 + b^4}) / b$, dạng vô hướng của @eq:lyct-sontag. Trong Lean với Mathlib, hãy chứng minh rằng $a + bk = -\sqrt{a^2 + b^4}$, rằng $a + bk < 0$, và rằng $(a + bk)^2 = a^2 + b^4$. Dùng `Real.sqrt_pos` và `Real.sq_sqrt`.
:::

## Thảo luận

- Với động cơ yếu, luật điều khiển đưa con lắc lên cần khoảng $138$ đơn vị thời gian, theo các đơn vị của @eq:lyct-pendulum. Bạn sẽ thay đổi phần nào của luật điều khiển để làm nó nhanh hơn, và bạn sẽ mất gì?
- Một hàm Lyapunov cho mô hình cũng dùng được cho một hệ hơi khác, như @prop:lyct-robust chỉ ra. Bạn sẽ quyết định sai số của một mô hình thực lớn đến đâu bằng cách nào?
- Bộ lọc an toàn chỉ thay đổi luật điều khiển danh định gần biên của tập an toàn. Khi nào đây là một thiết kế tốt, và khi nào bạn thích một luật điều khiển lập kế hoạch trước hơn?
