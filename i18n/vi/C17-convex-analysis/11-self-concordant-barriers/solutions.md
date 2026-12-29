---
title: "Lời giải"
source: content/C17-convex-analysis/11-self-concordant-barriers/solutions.md
source_hash: "1ec46d24"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scbr-opening
1. $\lVert h \rVert_3 = \lvert h \rvert/3 < 1$ nghĩa là $\lvert h \rvert < 3$, nên khoảng đơn vị là $(0, 6)$.
2. $r = \lvert h \rvert/x = \frac14$. Tỉ số là $16/25 = 0.64$. Ngoài ra $(1 + r)^{-2} = 0.64$ và $(1 - r)^{-2} = 16/9 \approx 1.78$. Tỉ số nằm giữa hai số này và bằng đầu mút dưới.
3. $r < 1$ nghĩa là $\lvert h \rvert < x$, nên $x + h > x - x = 0$.
:::

::: answer chk:scbr-functions
1. $\phi''(\frac12) = 4 + 4 = 8$, nên khoảng đó là $\lvert y - \frac12 \rvert < 1/\sqrt8 \approx 0.354$, tức là khoảng $(0.146, 0.854)$.
2. $r = \lvert 3 - 1 \rvert/1 = 2$ và $\omega(2) = 2 - \log 3 \approx 0.901$. Phần 3 cho $\phi(3) \ge 0 + (-1) \cdot 2 + 2 - \log 3 = -\log 3$. Vì $\phi(3) = -\log 3$, ở đây cận là một đẳng thức.
3. Đạo hàm cấp ba của nó bằng $0$, nên nó tự tương hợp, và miền xác định $\mathbb{R}^n$ của nó không có biên. Một hàm liên tục trên $\mathbb{R}^n$ có trên đồ thị đóng. $W(x) = \{ y : \langle A(y - x), y - x \rangle < 1 \}$: một ellipsoid nếu $A$ xác định dương, một hình trụ nếu $A$ suy biến và $A \ne 0$, và $\mathbb{R}^n$ nếu $A = 0$.
:::

::: answer chk:scbr-newton
1. $\phi'(x) = 1 - 1/x$ và $\phi''(x) = 1/x^2$, nên $n(x) = -x^2 (1 - 1/x) = x(1 - x)$ và $\lambda(x) = \lvert 1 - 1/x \rvert \, x = \lvert x - 1 \rvert$. Vậy $\lambda < 1$ đúng trên $(0, 2)$.
2. $\big( \frac{1/2}{1/2} \big)^2 = 1$. Tại $\lambda = \frac12$ cận này không cho điều gì có ích; nó chỉ cho một sự giảm khi $\lambda < (3 - \sqrt5)/2 \approx 0.38$.
3. Với $\tilde\phi(u) = \phi(2u)$, ma trận Hesse được nhân với $4$ và đạo hàm cấp ba được nhân với $8$, nên các hằng số $\mu$ và $M$ nhận thừa số $4$ và $L$ nhận thừa số $8$. Qua phép đổi $x = A u$, gradient trở thành $A^{\mathsf T} \phi'$ và ma trận Hesse trở thành $A^{\mathsf T} \phi'' A$, nên $\langle \phi', (\phi'')^{-1} \phi' \rangle$ không đổi.
:::

::: answer chk:scbr-parameter
1. Ba nghịch ảnh qua ánh xạ afin của $1$-hàm chắn $-\log$, nên $\nu = 3$ theo các phần 1 và 2.
2. $\phi'(1) = -1$, nên $\langle \phi'(1), 5 - 1 \rangle = -4 < 1$. Với $y \in [0, \infty)$, giá trị là $1 - y \le 1$, và dấu bằng chỉ xảy ra tại $y = 0$, một điểm biên.
3. $(9 + \sqrt{21})/10 \approx 1.36 > 1$, nên $(s, s)$ không nằm trong hình vuông.
:::

::: answer chk:scbr-cones
1. $\phi'(x) = (-1/x_1, \dots, -1/x_n)$, nên $\langle \phi'(x), x \rangle = -\sum_i 1 = -n$.
2. Không: $t \mapsto t$ không có dạng $-\nu \log t$, và $\phi(sx) - \phi(x)$ phụ thuộc vào $x$. Hàm này đóng và tự tương hợp, vì một số hạng tuyến tính không làm thay đổi đạo hàm cấp hai hay cấp ba nào. Nó không phải là một hàm chắn: trên tia $s(0, 1)$, gradient của phần lôgarit là $O(1/s)$ và $\lVert e \rVert_{s(0,1)} = O(1/s)$ với $e = (0, 1)$, trong khi số hạng tuyến tính cộng thêm $1$ vào $\langle \phi', e \rangle$. Vậy $\langle \phi', e \rangle^2 / \lVert e \rVert^2 \to \infty$.
3. $\phi(e + t y) = -\log 1 - \log(1 + t) = -\log(1 + t) \to -\infty$. Vậy $-\langle s, e + ty \rangle - \phi(e + ty) = -1 + \log(1 + t) \to \infty$, và $\phi_*(s) = \infty$ tại điểm biên này của $K^*$.
:::

::: answer chk:scbr-lower-bounds
1. Tại đỉnh $0$ lấy $p_1 = e_1$, $p_2 = e_2$ và $\delta = \frac13$: một góc cấp $2$, nên $\nu \ge 2$. Hàm chắn lôgarit của ba hàng là một $3$-hàm chắn.
2. $-\log x_1$, một nghịch ảnh qua ánh xạ afin của $-\log$. Điều kiện (b) tại $\bar x$ với $\bar x_1 = 0$ đòi hỏi $(p_1)_1 \le 0$ và $(p_2)_1 \le 0$, và khi đó (a) không thỏa mãn. Vậy không có góc cấp $2$, và $\nu = 1$ là tốt nhất theo phần 1.
3. Với $t = \varepsilon$, số hạng $\varepsilon/(\varepsilon + t)$ bằng $\frac12$, và ta chỉ nhận được $\nu \ge k/2$. Ta cần $t/\varepsilon \to \infty$ và $t \to 0$, để $\varepsilon/(\varepsilon + t) \to 0$ và $\varepsilon\nu/(S - t) \to 0$.
:::

::: answer chk:scbr-entropic
1. $F(x) = \int_0^\infty e^{-xy} \, dy = 1/x$ và $F(x) = 1/(x_1 x_2)$.
2. Mật độ này có trung bình $1$, nên ta áp dụng chứng minh cho $X = Z - 1$. Khi đó $p = q$. Ta được $\psi = 0$ trên $[-1, \infty)$, nên $I = \emptyset$, $b = c = -1$ và $d = 0$.
3. $K = \{ (w, t) : w \ge 0 , \ t \ge 0 \} = \mathbb{R}^2_+$, và $\phi_K(w, t) = -\log w - \log t$. Vậy $\phi_K(x, 1) = -\log x$.
:::

## Bài tập

::: solution exr:scbr-dikin-interval
$\phi''(\frac14) = 16 + \frac{16}{9} = \frac{160}{9}$, nên bán kính là $3/\sqrt{160} = 3/(4\sqrt{10}) \approx 0.237$. Khoảng đó xấp xỉ $(0.013, 0.487)$. Nó nằm trong $(0, 1)$, như @thm:scbr-dikin khẳng định. Nó gần chạm tới $0$, vách gần, và dừng lại trước $\frac12$.
:::

::: solution exr:scbr-decrement
$\phi' = c - 1/x$ và $\phi'' = 1/x^2$, nên $\lambda = \lvert c - 1/x \rvert \, x = \lvert c x - 1 \rvert$. Nếu $c > 0$, điểm cực tiểu là $1/c$, và $\lambda < 1$ trên $(0, 2/c)$. Nếu $c \le 0$ thì $\phi' < 0$, không có điểm cực tiểu, và $\lambda = 1 - c x \ge 1$ ở mọi nơi. Cả hai trường hợp đều phù hợp với @prop:scbr-minimum.
:::

::: solution exr:scbr-inverse
$\phi'' = 2/x^3$ và $\phi''' = -6/x^4$, nên tỉ số là $6 x^{-4}/(2^{3/2} x^{-9/2}) = (3/\sqrt2) \sqrt x$. Tỉ số này không bị chặn, nên $\phi$ không tự tương hợp. Với $a\phi$, tỉ số là $a^{-1/2} (3/\sqrt2) \sqrt x$, vẫn không bị chặn.
:::

::: solution exr:scbr-box
1. Mỗi số hạng $-\log(x_i - a_i)$ và $-\log(b_i - x_i)$ là một nghịch ảnh qua ánh xạ afin của $1$-hàm chắn $-\log$. Các phần 1 và 2 cho $2n$.
2. Đặt $u_i = 1/(x_i - a_i)$ và $v_i = 1/(b_i - x_i)$. Khi đó $\phi''(x)$ là ma trận đường chéo với $d_i = u_i^2 + v_i^2$, và $g_i = \partial_i \phi = v_i - u_i$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \langle \phi'(x), h \rangle^2 = \Big( \sum_i \frac{g_i}{\sqrt{d_i}} \sqrt{d_i} h_i \Big)^2 \le \Big( \sum_i \frac{g_i^2}{d_i} \Big) \lVert h \rVert_x^2 , \qquad \frac{g_i^2}{d_i} = 1 - \frac{2 u_i v_i}{u_i^2 + v_i^2} < 1 . $$
Vậy $\phi$ là một $n$-hàm chắn. Với $h = \phi''(x)^{-1} \phi'(x)$, bất đẳng thức Cauchy-Schwarz xảy ra dấu bằng, nên $\nu$ nhỏ nhất không nhỏ hơn $\sum_i g_i^2/d_i$. Khi $x \to (a_1, \dots, a_n)$, mỗi $u_i \to \infty$ trong khi $v_i$ vẫn bị chặn, nên tổng này tiến tới $n$. Tham số là $n$.
:::

::: solution exr:scbr-psd-identity
$\det X = 1$ và $X^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$. Vậy $\phi'(X) = -X^{-1}$ và $\phi''(X)[X] = X^{-1} X X^{-1} = X^{-1} = -\phi'(X)$. Ngoài ra $\langle \phi'(X), X \rangle = -\operatorname{tr}(X^{-1} X) = -2$, và $\lVert X \rVert_X^2 = \operatorname{tr}(X^{-1} X X^{-1} X) = 2$.
:::

::: solution exr:scbr-sum-rule
1. Dọc theo một đường thẳng, đặt $s_i = \psi_i'' \ge 0$, nên $\lvert \psi_i''' \rvert \le 2 s_i^{3/2}$. Nếu $s_1 + s_2 > 0$, đặt $w_i = s_i/(s_1 + s_2) \in [0, 1]$; khi đó $w_1^{3/2} + w_2^{3/2} \le w_1 + w_2 = 1$. Vậy $\lvert \psi_1''' + \psi_2''' \rvert \le 2(s_1^{3/2} + s_2^{3/2}) \le 2(s_1 + s_2)^{3/2}$.
2. $\lvert a \psi''' \rvert \le 2 a s^{3/2} = 2 a^{-1/2} (a s)^{3/2} \le 2 (a s)^{3/2}$.
3. Với $-a \log x$, tỉ số $\lvert \phi''' \rvert/(\phi'')^{3/2}$ bằng $2a x^{-3}/(a x^{-2})^{3/2} = 2/\sqrt a > 2$.
:::

::: solution exr:scbr-epi-log
Với $s = -t$, tập này là $\{ (u, s) : u > 0 , \ s < \log u \}$, dưới đồ thị của $f = \log$. Lấy $\psi = -\log u$, một $1$-hàm chắn với $\lVert h \rVert_u = \lvert h \rvert/u$. Khi đó $f'' = -1/u^2$ và $f''' = 2/u^3$, nên
$$ \lvert f''' h^3 \rvert = \frac{2 \lvert h \rvert^3}{u^3} \le 3 \cdot \frac{h^2}{u^2} \cdot \frac{\lvert h \rvert}{u} . $$
@lem:scbr-hypograph cho $2$-hàm chắn $-\log(\log u - s) - \log u$. Ánh xạ tuyến tính $(u, t) \mapsto (u, -t)$ và phần 2 của @prop:scbr-barrier-rules cho khẳng định.
:::

::: solution exr:scbr-epi-entropy
Với $s = -t$, tập này là dưới đồ thị của $f(x) = -x \log x$. Lấy $\psi = -\log x$. Khi đó $f'' = -1/x$ và $f''' = 1/x^2$, nên $\lvert f''' h^3 \rvert = \lvert h \rvert^3/x^2 \le 3 (h^2/x)(\lvert h \rvert/x)$. @lem:scbr-hypograph cho $2$-hàm chắn $-\log(-x \log x - s) - \log x$, và $-x \log x - s = t - x \log x$.
:::

::: solution exr:scbr-twice
Hàm chắn là $-\log x_1 - 2\log(1 - x_1) - \log x_2 - \log(1 - x_2)$, một $5$-hàm chắn. Gradient của nó triệt tiêu khi $-1/x_1 + 2/(1 - x_1) = 0$ và $-1/x_2 + 1/(1 - x_2) = 0$, nên tâm là $(\frac13, \frac12)$. Tập vẫn như khi có bốn hàng, nhưng tâm đã dời xa khỏi cạnh được lặp hai lần.
:::

::: solution exr:scbr-random-polygon
1. Mỗi cung $[2\pi i/m, 2\pi(i+1)/m)$ chứa một $a_i$. Một vectơ đơn vị $d$ nằm trong một cung nào đó, nên có một $a_i$ tạo với $d$ một góc nhỏ hơn $30°$, và $\langle a_i, d \rangle > \cos 30° = \sqrt3/2$. Với $x = \tau d \in Q$, điều này cho $\tau < 2/\sqrt3$. Và $\langle a_i, 0 \rangle = 0 < 1$.
2. Hàm `RandomPolygon` và phép thử `TestRandomPolygon` trong `examples/C17/barriers` làm điều này, với một bộ sinh đồng dư tuyến tính và hạt giống $2026$. Bước tắt dần $x + n/(1 + \lambda)$ được dùng khi $\lambda > \frac14$, và bước đầy đủ được dùng sau đó. Kết quả in ra là $\lambda = 0.1428$, $3.7 \cdot 10^{-4}$, $2.6 \cdot 10^{-9}$, với tâm $(-0.056096, -0.017419)$. Giá trị tiếp theo là $1.8 \cdot 10^{-19}$. Trong float64, độ giảm tính được có nhiễu làm tròn lớn hơn giá trị này rất nhiều, và chương trình in ra $2.4 \cdot 10^{-16}$.
3. Cả hai thương $\lambda_{k+1}/\lambda_k^2$ đều xấp xỉ $0.018$. @thm:scbr-newton chặn chúng bởi $(1 - \lambda_k)^{-2} \le 1.4$. Một hạt giống khác cho các số khác nhưng cùng một quy luật.
:::

::: solution exr:scbr-logdet-conjugate
Hàm $X \mapsto -\operatorname{tr}(S X) + \log \det X$ lõm trên $\operatorname{int} \mathbb{S}^n_+$, với gradient $-S + X^{-1}$. Với $S \succ 0$, gradient này triệt tiêu tại $X = S^{-1}$, và đó là điểm cực đại. Giá trị là $-\operatorname{tr}(I) + \log \det S^{-1} = -\log \det S - n$. Vậy $-\phi'(X) = X^{-1}$, và $-\phi_*'(S) = S^{-1}$ là ánh xạ ngược của nó. Ngoài ra $\phi_*''(S)[H] = S^{-1} H S^{-1}$, là nghịch đảo của $H \mapsto S H S$, tức là $\phi''(X)^{-1}$ tại $X = S^{-1}$.
:::

::: solution exr:scbr-geomean
1. Dọc theo $(y + \tau b, z + \tau c)$ ta có $f = f(y, z) e^{g(\tau)}$ với $g = \alpha \log(1 + \tau p) + (1 - \alpha) \log(1 + \tau q)$. Tại $\tau = 0$, với $\beta = 1 - \alpha$: $g' = \alpha p + \beta q$, $g'' = -(\alpha p^2 + \beta q^2)$ và $g''' = 2(\alpha p^3 + \beta q^3)$. Khi đó $f''/f = g'' + g'^2 = -\alpha\beta (p - q)^2$. Tiếp theo, $f'''/f = g''' + 3 g' g'' + g'^3$ là một dạng bậc ba theo $(p, q)$. Tại $(1, 0)$, $(0, 1)$, $(1, 1)$ và $(1, -1)$ nó nhận các giá trị $\alpha\beta(2 - \alpha)$, $\alpha\beta(1 + \alpha)$, $0$ và $4\alpha\beta(1 - 2\alpha)$. Dạng bậc ba trong khẳng định nhận cùng các giá trị đó, và bốn giá trị như vậy xác định một dạng bậc ba hai biến.
2. Với $\lVert h \rVert_u^2 = p^2 + q^2$ cho $\psi = -\log y - \log z$, bất đẳng thức Cauchy-Schwarz cho $\lvert (2 - \alpha) p + (1 + \alpha) q \rvert \le \sqrt{5 - 2\alpha\beta} \, \lVert h \rVert_u \le \sqrt5 \, \lVert h \rVert_u$. Vậy $\lvert D^3 f \rvert \le \sqrt5 (-D^2 f) \lVert h \rVert_u$, và $\sqrt5 < 3$. @lem:scbr-hypograph cho một $3$-hàm chắn. Hàm này thỏa mãn $\phi(s \cdot) = \phi - 3 \log s$, và tập là phần trong của một nón chính thường, nên @prop:scbr-homogeneous cho $\lambda = \sqrt3$ và tham số $3$.
:::

::: solution exr:scbr-ball
Dọc theo một đường thẳng, cho $f(t)$ là hàm bậc hai lõm, $u = f'/f$ và $w = -f''/f \ge 0$. Với $\phi = -\log f$ ta được $\phi' = -u$, $\phi'' = u^2 + w$ và $\phi''' = -2u^3 - 3uw$, vì $f''' = 0$. Với $s = u^2$,
$$ s (2s + 3w)^2 = 4s^3 + 12 s^2 w + 9 s w^2 \le 4 (s + w)^3 , $$
nên $\lvert \phi''' \rvert \le 2 (\phi'')^{3/2}$. Ngoài ra $\phi'^2 = u^2 \le \phi''$, nên $\nu = 1$. Khi $x$ tiến tới biên, $f \to 0$ và $\phi \to \infty$, nên $\phi$ đóng. Với quả cầu, lấy $f = 1 - \lVert x \rVert^2$. Theo @prop:scbr-lower-bound, tham số đúng bằng $1$.
:::

::: solution exr:scbr-kernel
1. Đặt $x_t = x + t(y - x)$ và $g(t) = \lVert v \rVert_{x_t}^2$ trên $[0, 1]$. Theo @eq:scbr-three, $\lvert g'(t) \rvert = \lvert D^3 \phi(x_t)[y - x, v, v] \rvert \le 2 \lVert y - x \rVert_{x_t} g(t) \le 2 M g(t)$, trong đó $M$ là một cận của hàm liên tục $t \mapsto \lVert y - x \rVert_{x_t}$. Vậy $(g e^{-2Mt})' \le 0$, và $0 \le g(t) \le g(0) e^{2Mt} = 0$. Do đó $\langle \phi''(y) v, v \rangle = 0$, và $\phi''(y) v = 0$ vì $\phi''(y) \succeq 0$.
2. Đạo hàm cấp hai của $t \mapsto \phi(y + tv)$ là $\lVert v \rVert_{y + tv}^2 = 0$ theo phần 1. Nếu khoảng các $t$ có $y + tv \in Q$ có một đầu mút hữu hạn, thì $\phi$ vẫn bị chặn gần điểm biên đó, điều mà tính đóng không cho phép.
3. $\phi''(x) = \operatorname{diag}(1/x_1^2, 0)$, nên $v = e_2$ nằm trong hạt nhân, và $\phi(x + t e_2) = \phi(x) + t$.
:::

::: solution exr:scbr-symmetric
1. Mỗi hàm $-\log(1 - \langle a_i, x \rangle) - \log(1 + \langle a_i, x \rangle)$ là một $2$-hàm chắn theo các phần 1 và 2 của @prop:scbr-barrier-rules, nên $\phi$ là một $2m$-hàm chắn. Vì $\phi(-x) = \phi(x)$ và $\phi$ lồi, $\phi'(0) = 0$. Ma trận $\phi''(0) = 2 \sum_i a_i a_i^{\mathsf T}$ xác định dương, vì các $a_i$ sinh ra $\mathbb{R}^n$, nên $0$ là điểm cực tiểu duy nhất.
2. Với $x \in Q$, $\lVert x \rVert_0^2 = 2 \sum_i \langle a_i, x \rangle^2 < 2m$. Với khối lập phương $(-1, 1)^n$, các điểm $\tau(1, \dots, 1)$ với $\tau \to 1$ có $\lVert x \rVert_0^2 = 2n\tau^2 \to 2m$.
3. Đặt $r = 1/(1 - t^2) \ge 1$. Khi đó $\psi' = 2t(r + 100)$ và $\psi'' = 2(1 + t^2) r^2 + 200$. Vì $t^2 < 1$,
$$ \psi'^2 < 4(r + 100)^2 = 4r^2 + 800 r + 40000 \le 404 r^2 + 40400 \le 202 \psi'' , $$
vì $400 r^2 - 800 r + 400 = 400 (r - 1)^2 \ge 0$. Thương $\psi'^2/\psi''$ liên tục và tiến tới $1$ ở cả hai đầu, nên giá trị lớn nhất $\nu$ của nó nhỏ hơn $202$. Chương trình tìm được $\nu \approx 126.94$ (`TestSymmetricRadius`). Khi đó $\lVert t \rVert_0 = t\sqrt{202} > \sqrt\nu$ với $t$ gần $1$, nên $(-1, 1) \not\subseteq W(0, \sqrt\nu)$.
:::

::: solution exr:scbr-products
1. $(K_1 \times K_2)^* = K_1^* \times K_2^*$, và $e^{-\langle x_1, y_1 \rangle - \langle x_2, y_2 \rangle}$ là một tích. Định lý Tonelli (@thm:fub-tonelli) cho $F_{K_1 \times K_2} = F_{K_1} F_{K_2}$.
2. $\langle A z, s \rangle \ge 0$ với mọi $z \in K$ nghĩa là $A^{\mathsf T} s \in K^*$, nên $(AK)^* = A^{-\mathsf T} K^*$. Với $y = A^{-\mathsf T} w$ (@thm:cvar-change-of-variables), $\langle A x, y \rangle = \langle x, w \rangle$ và $dy = \lvert \det A \rvert^{-1} dw$. Vậy $F_{AK}(Ax) = \lvert \det A \rvert^{-1} F_K(x)$.
3. $\phi_{\mathbb{R}_+}(x) = -\log x$, và phần 1 cho $-\sum_i \log x_i$. Nếu $AK = K$, phần 2 trở thành $\phi_K(Ax) = \phi_K(x) - \log \lvert \det A \rvert$.
:::

::: solution exr:scbr-homogeneous-cone
Cho $AK = K$. Theo @exr:scbr-products, $\phi_K(A x) = \phi_K(x) - \log \lvert \det A \rvert$. Lấy đạo hàm hai lần: $A^{\mathsf T} \phi_K''(A x) A = \phi_K''(x)$, nên $\frac12 \log \det \phi_K''(A x) = \frac12 \log \det \phi_K''(x) - \log \lvert \det A \rvert$. Do đó $D(x) = \phi_K(x) - \frac12 \log \det \phi_K''(x)$ có $D(Ax) = D(x)$. Vì các ánh xạ như vậy biến mỗi điểm trong thành mọi điểm trong khác, $D$ là hằng. Với $\mathbb{R}^n_+$, $\phi'' = \operatorname{diag}(x_i^{-2})$ và $\frac12 \log \det \phi'' = -\sum_i \log x_i = \phi$.
:::

::: solution exr:scbr-lean-hessian
Hàm $u = (\sqrt\psi)^{-1}$ có đạo hàm $-\frac{\psi'}{2\sqrt\psi} / \psi$ theo quy tắc dây chuyền, và giá trị tuyệt đối của đạo hàm này không lớn hơn $1$ theo giả thiết. Bất đẳng thức giá trị trung bình trên $[0, t]$ cho $\lvert u(t) - u(0) \rvert \le t$.

```lean
import Mathlib

theorem scbr_hessian_compare (ψ ψ' : ℝ → ℝ) (hpos : ∀ t, 0 < ψ t)
    (hd : ∀ t, HasDerivAt ψ (ψ' t) t)
    (hb : ∀ t, |ψ' t| ≤ 2 * ψ t * Real.sqrt (ψ t)) (t : ℝ) (ht : 0 ≤ t) :
    1 / Real.sqrt (ψ t) ≤ 1 / Real.sqrt (ψ 0) + t ∧
      1 / Real.sqrt (ψ 0) - t ≤ 1 / Real.sqrt (ψ t) := by
  let u : ℝ → ℝ := fun s => (Real.sqrt (ψ s))⁻¹
  let u' : ℝ → ℝ := fun s => -(ψ' s / (2 * Real.sqrt (ψ s))) / Real.sqrt (ψ s) ^ 2
  have hderiv : ∀ s, HasDerivAt u (u' s) s := fun s =>
    ((hd s).sqrt (hpos s).ne').inv (Real.sqrt_pos.mpr (hpos s)).ne'
  have hbound : ∀ s, ‖u' s‖ ≤ 1 := by
    intro s
    have hp := hpos s
    have hq : 0 < Real.sqrt (ψ s) := Real.sqrt_pos.mpr hp
    have h1 : u' s = -(ψ' s / (2 * Real.sqrt (ψ s) * ψ s)) := by
      show -(ψ' s / (2 * Real.sqrt (ψ s))) / Real.sqrt (ψ s) ^ 2 = _
      rw [Real.sq_sqrt hp.le, neg_div, div_div]
    have h2 : (0 : ℝ) < 2 * Real.sqrt (ψ s) * ψ s := by positivity
    rw [h1, Real.norm_eq_abs, abs_neg, abs_div, abs_of_pos h2, div_le_one h2]
    calc |ψ' s| ≤ 2 * ψ s * Real.sqrt (ψ s) := hb s
      _ = 2 * Real.sqrt (ψ s) * ψ s := by ring
  have key := norm_image_sub_le_of_norm_deriv_le_segment' (a := 0) (b := t) (f := u)
    (f' := u') (C := 1) (fun x _ => (hderiv x).hasDerivWithinAt) (fun x _ => hbound x) t
    ⟨ht, le_rfl⟩
  rw [Real.norm_eq_abs, one_mul, sub_zero, abs_le] at key
  simp only [u, one_div] at key ⊢
  constructor <;> linarith [key.1, key.2]
```
:::
