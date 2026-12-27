---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/solutions.md
source_hash: "027cf40b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chba-opening
1. Sai số là một hàm lồi có các giá trị $d$, $-d$, $d$ tại $-1$, $t$, $1$. Vậy sai số bằng nhau ở hai đầu mút, và trên $[-1, 1]$ đường thẳng tăng một lượng bằng lượng tăng của $e^x$.
2. Các dấu xen kẽ tại ba điểm. Nếu có một đường thẳng có sai số nhỏ hơn $0.25$ tại cả ba điểm, thì hiệu của đường này và $q$ sẽ có dấu của các sai số của $q$ tại đó, tức là có dấu xen kẽ tại ba điểm. Vậy $E_1(e^x) \ge 0.25$. Không có cận trên nào, vì ta không biết sai số của $q$ tại các điểm khác.
:::

::: answer chk:chba-haar
1. Trên $[0, 1]$ thì “không”, vì $x^2 - \frac12 x$ có hai không điểm $0$ và $\frac12$. Trên $[1, 2]$ thì “có”: hàm $\alpha x + \beta x^2 = x (\alpha + \beta x)$ có nhiều nhất một không điểm trên đoạn này.
2. Không gian $C(K)$ có số chiều $n$, nên $V = C(K)$. Đây là một không gian Haar, vì một hàm có $n$ không điểm là hàm 0. Khoảng cách bằng 0.
3. Trung bình cộng $\frac12(p + q)$ và hàm $m + tv$ phải thuộc $V$.
:::

::: answer chk:chba-alternation
1. Câu trả lời là “không”. Một đa thức tốt nhất bậc 3 cần năm điểm với dấu xen kẽ. Ở đây chỉ có $+$, $-$, $+$, $-$ xen kẽ, nếu đó là tất cả các điểm cực trị.
2. Xấp xỉ tốt nhất là 0. Sai số $\cos 3\theta$ nhận các giá trị $\pm 1$ với dấu xen kẽ tại $6 = 2 \cdot 2 + 2$ điểm $\frac{k\pi}{3}$, $0 \le k \le 5$.
3. Đó là điểm $x_1 = 0$ với $\lambda_1 = 1$. Tại điểm này sai số là 1, và mỗi hàm của $V$ bằng 0. Vậy $k = 1 < n + 1$, và $V$ không phải là không gian Haar.
:::

::: answer chk:chba-strong
1. Theo bất đẳng thức tam giác, $\lVert f - q \rVert \le \lVert f - p \rVert + \lVert p - q \rVert$. Ta lấy một $q \ne p$.
2. Câu trả lời là “không”. Với $q = \frac x2 \ne p$, hai sai số bằng nhau, nên $\gamma \lVert p - q \rVert \le 0$.
:::

::: answer chk:chba-exchange
1. Sai số tại $x_0$ có dấu khác với dấu tại $t$, nên $x_2$ bị lấy ra. Các điểm mới là $t < x_0 < x_1$ với các dấu $-$, $+$, $-$.
2. Ta có $0.10 \le d \le 0.16$. Theo @eq:chba-new-level, mức tiếp theo lớn hơn $0.10$, nên thậm chí $d > 0.10$.
3. Câu trả lời là “có”, nếu các giá trị của $f$ tại các điểm là các giá trị của một $p \in V$ nào đó. Khi đó mức tiếp theo là $\theta_0 M_0 > 0$, dù chọn lấy điểm nào ra, vì $f - p$ bằng 0 tại mọi điểm trừ $t$.
:::

::: answer chk:chba-growth
1. Với $x = 1 + s$, đoạn $[0, 2]$ trở thành $-1 \le s \le 1$, và $2.5$ trở thành $s = 1.5$. Vậy $|p(2.5)| \le 0.01 \cdot T_5(1.5) = 0.615$.
2. Công thức cho $\frac{1}{a^2 - 1}$. Hàm này đơn điệu trên $[-1, 1]$, nên hằng số tốt nhất có sai số $\frac12 \big( \frac{1}{a - 1} - \frac{1}{a + 1} \big) = \frac{1}{a^2 - 1}$.
3. Câu trả lời là “không”. Đa thức $T_n$ có các không điểm trong $(-1, 1)$, còn hằng số 1 khác 0 tại đó.
:::

::: answer chk:chba-duality
1. Các điều kiện là $\sum c_i = 0$ và $\sum |c_i| = 1$ với nhiều nhất hai điểm. Vậy $c_1 = \frac12$, $c_2 = -\frac12$, và $E_0(f) = \frac12 \max (f(x_1) - f(x_2)) = \frac12 (\max f - \min f)$.
2. Tập $\{ f = p \}$ có nhiều nhất một điểm. Vậy điều kiện là $\int \operatorname{sgn}(f - p) \, dx = 0$: sai số dương trên một nửa của đoạn. Hằng số tốt nhất là $f(0)$.
3. Các không điểm của $U_3$ là $0$ và $\pm \frac{1}{\sqrt2}$, và $f''' = 6$. Đa thức nội suy là $\frac x2$.
:::

::: answer chk:chba-rational
1. Hàm thứ nhất là $\frac1x$, có kiểu $(0, 1)$. Hàm thứ hai ở dạng tối giản, có kiểu $(1, 2)$. Số khuyết của hàm này trong kiểu $(3, 3)$ là $\min(3 - 1, 3 - 2) = 1$.
2. Ta có $p(-\xi^k) = 0$, nên $r(\xi^k) = \xi^k \frac{p(\xi^k)}{p(\xi^k)} = \xi^k$, và $r$ là hàm chẵn.
3. Ta cần $\sqrt n \ge \ln (3 \cdot 10^6) = 14.914$, nên $n \ge 223$.
:::

::: answer chk:chba-computing
1. Thừa số này giản ước được. Theo @prop:dual-lagrange cho hằng số 1, tổng đó là $\frac{1}{\ell(t)}$.
2. Đa thức tốt nhất tốt hơn nhiều nhất $\frac{3}{1.4} < 2.2$ lần.
3. Khi đó số $M$ quá nhỏ, và $M \le (1 + \tau) |h|$ có thể đúng mặc dù giá trị lớn nhất thật sự lớn hơn.
:::

::: answer chk:chba-link-numerical-approximation
1. Ta có $a_{n+1} = c_{n+1} = 1$ và mọi hệ số khác bằng 0. Vậy các số là $1$, $\frac\pi4$, $E_n(f) = 1$ và $1$. Ở đây cận dưới với $\frac\pi4$ không chặt. Đối với các hàm có thêm những hệ số khác $a_{3(n+1)}, a_{5(n+1)}, \dots$, số $|a_{n+1}|$ có thể lớn hơn $E_n(f)$, nên cần một thừa số nào đó nhỏ hơn 1.
2. Ta có $E_n(f) \le \sum_{k > n} 2 \rho^{-k} = \frac{2 \rho^{-n}}{\rho - 1} = 4 \cdot 1.5^{-n}$. Số này không vượt quá $10^{-6}$ khi $n \ge 38$.
:::

## Bài tập

::: solution exr:chba-constant
1. Đạo hàm $f' = 3x^2 - 1$ bằng 0 tại $\pm \frac{1}{\sqrt3}$. Các giá trị là $f(-1) = 0$, $f \big( -\frac{1}{\sqrt3} \big) = 0.384900$, $f \big( \frac{1}{\sqrt3} \big) = -0.384900$ và $f(2) = 6$. Vậy hằng số tốt nhất là $\frac12 (6 - 0.384900) = 2.807550$, với sai số $3.192450$ và các điểm luân phiên $\frac{1}{\sqrt3}$ và $2$.
2. Đó là hai điểm này với $\lambda_1 = \lambda_2 = \frac12$. Sai số có các dấu $-$ và $+$, nên tổng trong @eq:chba-certificate là $\frac12 (-v + v) = 0$ với mỗi hằng số $v$.
:::

::: solution exr:chba-cubic-line
Dây cung là $x$, và $x^3 - x$ bằng 0 tại 0 và 1 và có giá trị nhỏ nhất $-\frac{2}{3\sqrt3}$ tại $\frac{1}{\sqrt3}$. Với $p(x) = x - \frac{1}{3\sqrt3} = x - 0.192450$, sai số là $\frac{1}{3\sqrt3}$ tại 0 và 1 và là $-\frac{1}{3\sqrt3}$ tại $\frac{1}{\sqrt3}$, và luôn ở giữa hai giá trị này. Vậy $p$ là tốt nhất, với sai số $0.192450$.
:::

::: solution exr:chba-next-degree
1. Đa thức $T_{n+1}$ nhận các giá trị $\pm 1$ với dấu xen kẽ tại $n + 2$ điểm $\cos \frac{i\pi}{n+1}$, và $\lVert T_{n+1} \rVert = 1$. Theo @thm:chba-alternation, 0 là đa thức tốt nhất.
2. Với $n \ge m$, số này bằng 0. Với $n < m$, số này bằng 1, vì $m + 1 \ge n + 2$ điểm luân phiên là đủ.
:::

::: solution exr:chba-even-span
1. Hàm $\alpha + \beta x^2$ với $(\alpha, \beta) \ne 0$ có nhiều nhất một không điểm trong $[0, 1]$. Sai số $x - x^2 - \frac18$ có các giá trị $-\frac18$, $\frac18$, $-\frac18$ tại $0$, $\frac12$, $1$ và luôn ở giữa chúng. Vậy $x^2 + \frac18$ là tốt nhất, với khoảng cách $\frac18$.
2. Hàm $x^2 - \frac14$ có hai không điểm. Mỗi $u \in V$ là hàm chẵn, nên $(f - u)(1) - (f - u)(-1) = 2$, và $\lVert f - u \rVert \ge 1 = \lVert f - 0 \rVert$. Vậy khoảng cách là 1. Nếu $u$ là tốt nhất, thì $1 - u(1) \le 1$ và $-1 - u(1) \ge -1$, nên $u(1) = 0$ và $u = \alpha (1 - x^2)$. Sai số $e = x - \alpha (1 - x^2)$ có $e(\pm 1) = \pm 1$ và $e' = 1 + 2 \alpha x$. Với $|\alpha| \le \frac12$, sai số tăng, nên $|e| \le 1$. Với $|\alpha| > \frac12$, ta có $e' < 0$ tại $1$ hoặc tại $-1$, nên $e$ lớn hơn 1 ở gần $1$ hoặc nhỏ hơn $-1$ ở gần $-1$. Vậy các xấp xỉ tốt nhất là các hàm $\alpha (1 - x^2)$ với $|\alpha| \le \frac12$.
:::

::: solution exr:chba-trigonometric
1. Đặt $z = e^{i\theta}$. Khi đó $z^m t(\theta)$ là một đa thức $Q(z)$ bậc nhiều nhất là $2m$, với hệ số $a_0$ của $z^m$ và hệ số $\frac12 (a_k \mp i b_k)$ của $z^{m \pm k}$. Nếu hàm $t$ đồng nhất bằng 0, thì $Q$ có vô số không điểm, nên $Q = 0$ và mọi $a_k$, $b_k$ bằng 0. Vậy số chiều là $2m + 1$. Nếu $t \ne 0$, thì $Q \ne 0$ có nhiều nhất $2m$ không điểm, và các $\theta$ khác nhau trên đường tròn cho các $z$ khác nhau.
2. Hàm $a \cos \theta + b \sin \theta = \rho \cos(\theta - \theta_0)$ có hai không điểm trên đường tròn, cách nhau $\pi$. Vậy không gian sinh bởi hai hàm này không phải là không gian Haar trên đường tròn. Trên $[0, 3]$ có nhiều nhất một không điểm, vì $3 < \pi$. Vậy trên đoạn này, đó là một không gian Haar.
:::

::: solution exr:chba-exponentials
1. Ta dùng quy nạp theo số $n$ các số hạng. Với $n = 1$ không có không điểm nào. Cho $n \ge 2$ và $g = \sum a_i e^{\lambda_i x}$. Nếu có một $a_i = 0$, thì tổng có ít số hạng hơn. Nếu mọi $a_i \ne 0$, đặt $h = e^{-\lambda_n x} g$, hàm này có cùng các không điểm. Đạo hàm $h' = \sum_{i < n} a_i (\lambda_i - \lambda_n) e^{(\lambda_i - \lambda_n) x}$ có $n - 1$ số hạng với các hệ số khác 0 và các số mũ khác nhau. Vậy $h'$ có nhiều nhất $n - 2$ không điểm, và theo định lý Rolle, $h$ có nhiều nhất $n - 1$ không điểm.
2. Với $x = e^t$ ta có $x^{\lambda_i} = e^{\lambda_i t}$ trên $[\ln a, \ln b]$. Theo phần 1, một tổng có các hệ số không đồng thời bằng 0 thì có nhiều nhất $n - 1$ không điểm, nên các hàm này độc lập tuyến tính, và sinh ra một không gian Haar.
:::

::: solution exr:chba-symmetry
1. Cho $f \circ \varphi = \varepsilon f$ với $\varepsilon = \pm 1$, và đặt $q = \varepsilon \, (Pf \circ \varphi) \in V$. Khi đó $\lVert f - q \rVert = \lVert \varepsilon f - Pf \circ \varphi \rVert = \lVert (f - Pf) \circ \varphi \rVert = \lVert f - Pf \rVert$, vì $\varphi$ là toàn ánh từ $K$ lên $K$. Vậy $q$ là một xấp xỉ tốt nhất, và $q = Pf$ theo @thm:chba-haar.
2. Lấy $\varphi(x) = -x$ và $V = \mathcal{P}_{2m}$. Theo phần 1, đa thức tốt nhất là hàm lẻ, nên bậc của nó nhiều nhất là $2m - 1$.
3. Lấy $\varphi(\theta) = \theta + \pi$. Đối với đa thức tốt nhất $t$, ta được $t(\theta + \pi) = -t(\theta)$. Các số hạng chứa $\cos k\theta$ và $\sin k\theta$ được nhân với thừa số $(-1)^k$, nên chỉ có $k$ lẻ mới có thể xuất hiện.
:::

::: solution exr:chba-convex-line
1. Hàm $g(x) = f(x) - sx$ lồi nghiêm ngặt với $g(a) = g(b)$. Vậy hàm này có đúng một điểm cực tiểu $t$, $a < t < b$, và giá trị lớn nhất của nó là $g(a) = g(b)$. Đặt $c = \frac12 (g(a) + g(t))$ và $d = \frac12 (g(a) - g(t))$. Sai số $f - (sx + c) = g - c$ nhận các giá trị $d$, $-d$, $d$ tại $a$, $t$, $b$ và luôn ở giữa hai giá trị này. Theo @thm:chba-alternation, đường thẳng $sx + c$ là tốt nhất, với sai số $d$.
2. Hàm lồi nghiêm ngặt $g$ nhỏ hơn $g(a) = g(b)$ trong $(a, b)$ và chỉ có một điểm cực tiểu. Vậy $|g - c| = d$ chỉ tại $a$, $t$, $b$.
3. Ta có $s = -\frac12$ và $t = \sqrt2$. Với $g(1) = \frac32$ và $g(\sqrt2) = \sqrt2$, đường thẳng là $\frac34 + \frac{\sqrt2}{2} - \frac x2 = 1.457107 - 0.5 x$, và sai số là $\frac34 - \frac{\sqrt2}{2} = 0.0428932$. Với $x = \frac{y + 3}{2}$, $-1 \le y \le 1$, ta có $\frac1x = \frac{2}{y + 3}$. Mệnh đề với $a = 3$ cho $2 \cdot \frac{3 - 2\sqrt2}{8}$, đúng bằng số này.
:::

::: solution exr:chba-cosine-bound
1. Các điểm $\cos \frac{j\pi}{4}$ là $\pm 1$, $\pm \frac{1}{\sqrt2}$ và $0$. Với $n = 3$, cận @eq:chba-chebyshev-bound là $\frac14 \big| \frac12 \cos 1 - \cos \frac{1}{\sqrt2} + 1 - \cos \frac{1}{\sqrt2} + \frac12 \cos 1 \big|$.
2. Đặt $g(s) = \cos \sqrt s$. Với $v = \sqrt s$ ta có $g'' = \frac{\sin v - v \cos v}{4v^3} > 0$ khi $0 < v \le 1$, vì $\tan v > v$. Vậy $g$ lồi nghiêm ngặt, và đường thẳng tốt nhất $q$ của nó có ba điểm luân phiên $0$, $t$, $1$. Khi đó sai số của $q(x^2)$ đối với $\cos x$ có dấu xen kẽ tại năm điểm $-1$, $-\sqrt t$, $0$, $\sqrt t$, $1$. Vậy $q(x^2)$ là tốt nhất đối với bậc 3. Hệ số góc là $\cos 1 - 1 = -0.459698$. Phương trình $\frac{\sin v}{2v} = 0.459698$ cho $v = \sqrt t = 0.704112$ và $t = 0.495773$. Sai số là $\frac12 \big( 1 - \cos v - 0.459698 \, t \big) = 0.00495363$.
:::

::: solution exr:chba-leading
1. Với $k = n$ và $x = 1$, định lý nói rằng $n! \, |\alpha| \le T_n^{(n)}(1) = n! \, 2^{n-1}$, vì $T_n = 2^{n-1} x^n + \cdots$.
2. Gọi đoạn đó là $[c - 2, c + 2]$ và $M$ là giá trị lớn nhất của $|p|$ trên đoạn này. Khi đó $M > 0$, và $\frac1M p(c + 2y) = \frac{2^n}{M} y^n + \cdots$ thỏa mãn điều kiện của phần 1. Vậy $2^n \le 2^{n-1} M$ và $M \ge 2$.
:::

::: solution exr:chba-gamma-constants
1. Giả sử $f$ không phải là hằng số. Với $d = \frac12 (\max f - \min f)$ và $p = \frac12 (\max f + \min f)$, ta có $\lVert f - q \rVert = d + |q - p|$ với mỗi hằng số $q$. Nếu $f$ là hằng số thì điều này đúng với $d = 0$. Vậy $\gamma$ lớn nhất là 1.
2. Tại hai đầu mút, $|1 - \lambda x|$ là $|1 - \lambda|$ và $|1 - 2\lambda|$. Giá trị tốt nhất của $\lambda$ là $\frac23$, với các sai số $\frac13$ và $-\frac13$ tại 1 và 2. Với $\lambda = \frac23 + \mu$ và $\mu$ nhỏ, các sai số tại hai đầu mút là $\frac13 - \mu$ và $-\frac13 - 2\mu$. Vậy $\lVert f - \lambda x \rVert = \frac13 + 2\mu$ khi $\mu > 0$ và $\frac13 + |\mu|$ khi $\mu < 0$. Với $|\mu|$ lớn hơn, chuẩn này ít nhất cũng bằng các số đó. Chuẩn của $\mu x$ là $2|\mu|$. Vậy $\gamma$ lớn nhất là $\frac12$.
:::

::: solution exr:chba-mean-power
1. Ta có $U_{n+1} = 2^{n+1} x^{n+1} + \cdots$, vì $U_{k+1} = 2x U_k - U_{k-1}$. Vậy $p = x^{n+1} - 2^{-n-1} U_{n+1}$ có bậc nhiều nhất là $n$, và $x^{n+1} - p$ đổi dấu tại các không điểm của $U_{n+1}$ và chỉ tại các điểm đó. Theo @cor:chba-canonical, $p$ là tốt nhất. Sai số là
$$ 2^{-n-1} \int_{-1}^1 |U_{n+1}| \, dx = 2^{-n-1} \int_0^\pi |\sin (n+2) \theta| \, d\theta = 2^{-n-1} \cdot 2 = 2^{-n} . $$
2. Đa thức $x^m - p$ có bậc nhiều nhất là $m - 1$. Vậy phần 1 với $n = m - 1$ cho $\int |p| \, dx \ge 2^{-(m-1)}$.
:::

::: solution exr:chba-root
1. Ta nhân với $1 + 2u y^2$. Vế trái thứ nhất trở thành
$$ y (1 + 2u y^2) - d - (u + 2) y^2 - d (1 + 2u y^2) = 2u y^3 - (u + 2 + 2ud) y^2 + y - 2d . $$
Vế phải là $2u y^3 - 2u (2u - 1) y^2 + 2u (u^2 - 1) y - 2u (u - 1)^2$. Theo phương trình của $u$, $2u(u^2 - 1) = 1$. Vậy $\frac{1}{u + 1} = 2u (u - 1)$ và $d = u (u - 1)^2$. Điều này cho hệ số cuối cùng. Đối với hệ số thứ hai, ta cần $u + 2 + 2u^2 (u - 1)^2 = 4u^2 - 2u$. Ở đây $2u^2 (u - 1)^2 = \frac{u (u - 1)}{u + 1}$, và sau khi nhân với $u + 1$, khẳng định là $2u^2 + 2u + 2 = 4u^3 + 2u^2 - 2u$, tức là $4 (u^3 - u) = 2$.

   Tương tự, vế trái thứ hai trở thành $y \big( 2u y^2 - (u + 2 - 2ud) y + 1 \big)$. Vế phải là $y (2u y^2 - 2 \sqrt{2u} \, y + 1)$. Ta cần $(u + 2 - 2ud)^2 = 8u$. Ta có $u + 2 - 2ud = u + 2 - \frac{u(u - 1)}{u + 1} = \frac{2(2u + 1)}{u + 1}$, và đẳng thức $(2u + 1)^2 = 2u (u + 1)^2$ lại là $2u^3 - 2u = 1$.
2. Công thức thứ nhất cho thấy $\sqrt x - r \le d$ trên $[0, 1]$, với dấu bằng khi $y = u - 1$ và $y = 1$. Công thức thứ hai cho thấy $\sqrt x - r \ge -d$, với dấu bằng khi $y = 0$ và $y = y_2$. Vậy sai số là $-d$, $d$, $-d$, $d$ tại $x = 0$, $(u - 1)^2 = 0.036668$, $\frac{1}{2u} = 0.419643$ và $1$. Số điểm là $m + n + 2 = 4$. Tử số không phải là một bội của mẫu số, vì sai số không phải là sai số của một hằng số. Vậy số khuyết bằng 0, và $r$ là tốt nhất theo @exr:chba-rational-alternation.
3. Hàm $r(x^2)$ có kiểu $(2, 2)$, và sai số của hàm này đối với $|x| = \sqrt{x^2}$ có dấu xen kẽ tại 7 điểm $0$, $\pm (u - 1)$, $\pm y_2$, $\pm 1$. Sáu điểm là đủ, nên hàm này là tốt nhất, với sai số $0.0436890$. Đa thức tốt nhất bậc 4 cũng có năm hệ số, và sai số của nó lớn gấp $1.55$ lần.
:::

::: solution exr:chba-large-exponents
Đặt $L = b - a$ và $d = \lVert f - p \rVert$. Vì $p \in V$,
$$ \lVert f - p_s \rVert_s \le \lVert f - p \rVert_s \le L^{1/s} \, d . $$
Theo bất đẳng thức Hölder, $\lVert f - p_s \rVert_1 \le L^{1 - 1/s} \lVert f - p_s \rVert_s \le L d$. Vậy các $p_s$ bị chặn theo chuẩn $\lVert \cdot \rVert_1$, và cũng bị chặn theo chuẩn max, vì mọi chuẩn trên $V$ đều tương đương.

Giả sử $p_s$ không tiến tới $p$. Khi đó có $s_k \to \infty$ với $\lVert p_{s_k} - p \rVert \ge \varepsilon > 0$, và nhờ tính compact ta có thể giả sử $p_{s_k} \to q$ đều, với $q \in V$ và $q \ne p$. Xấp xỉ tốt nhất là duy nhất, nên $\lVert f - q \rVert > d$. Vậy có $\eta > 0$ và một đoạn $J \subseteq [a, b]$ có độ dài $l > 0$ sao cho $|f - q| \ge d + 2\eta$ trên $J$. Với $k$ lớn ta có $|f - p_{s_k}| \ge d + \eta$ trên $J$, và
$$ l^{1/s_k} (d + \eta) \le \lVert f - p_{s_k} \rVert_{s_k} \le L^{1/s_k} \, d . $$
Khi $k \to \infty$, điều này cho $d + \eta \le d$, mâu thuẫn.
:::

::: solution exr:chba-disc
1. Ta có $D(x, y) = 0$ khi và chỉ khi các phương trình tuyến tính $\alpha v_1(x) + \beta v_2(x) = 0$ và $\alpha v_1(y) + \beta v_2(y) = 0$ có một nghiệm $(\alpha, \beta) \ne 0$. Điều này nói rằng một hàm $v \ne 0$ trong $V$ có các không điểm $x$ và $y$.
2. Hàm $D$ liên tục, và $D(y, x) = -D(x, y)$. Giả sử hai điểm có thể di chuyển liên tục, theo $x(t)$ và $y(t)$ với $0 \le t \le 1$, sao cho $x(t) \ne y(t)$ với mọi $t$, $x(1) = y(0)$ và $y(1) = x(0)$. Khi đó $D(x(t), y(t))$ đổi dấu, nên bằng 0 với một $t$ nào đó, và $V$ không phải là không gian Haar. Trên một đường tròn có tâm $m$, và cả trong một đĩa có tâm $m$, ta lấy hai điểm đối nhau trên một đường tròn có tâm $m$ và quay chúng một góc $\pi t$.
3. Gọi các đoạn thẳng là $A$, $B$, $C$ và điểm chung là $o$. Cho $x$ bắt đầu trong $A$ và $y$ bắt đầu trong $B$, cả hai đều khác $o$. Trước hết $x$ đi qua $o$ đến một điểm của $C$, trong khi $y$ chờ trong $B$. Rồi $y$ đi qua $o$ đến chỗ cũ của $x$ trong $A$. Sau đó $x$ đi từ $C$ qua $o$ đến chỗ cũ của $y$ trong $B$. Hai điểm không bao giờ gặp nhau, và chúng đã đổi chỗ cho nhau. Vậy phần 2 áp dụng được.
:::

::: solution exr:chba-rational-alternation
Đặt $d = \lVert f - r \rVert$, và gọi $x_1 < \dots < x_N$ là các điểm, với $f(x_i) - r(x_i) = \sigma (-1)^i d$. Cho $r_1 = \frac{p_1}{q_1}$ có kiểu $(m, n)$, không có cực điểm trong $[a, b]$ và $\lVert f - r_1 \rVert \le d$. Ta chỉ ra rằng $r_1 = r$. Có thể giả sử $r_1$ ở dạng tối giản và $q, q_1 > 0$ trên $[a, b]$.

Tại $x_i$ ta có $r_1 - r = (f - r) - (f - r_1)$. Vì $|f - r_1| \le d$, điều này cho $\sigma (-1)^i (r_1 - r)(x_i) \ge 0$. Khi đó đa thức $g = p_1 q - p q_1 = (r_1 - r) \, q \, q_1$ thỏa mãn $\sigma (-1)^i g(x_i) \ge 0$ với mọi $i$.

*Bậc của $g$.* Nếu $r \ne 0$, thì $\deg p \le m - \delta$ và $\deg q \le n - \delta$, nên $\deg g \le m + n - \delta = N - 2$. Nếu $r = 0$, thì $\delta = n$, $p = 0$, $q$ là một hằng số, và $\deg g \le m = N - 2$.

*Kết thúc.* Không gian $\mathcal{P}_{N-2}$ là một không gian Haar có số chiều $N - 1$. Theo @lem:chba-weights, có các trọng số $c_1, \dots, c_N$ với dấu xen kẽ, đều khác 0, và $\sum_i c_i g(x_i) = 0$. Mọi số hạng của tổng này có cùng dấu hoặc bằng 0, nên $g(x_i) = 0$ với mọi $i$. Vậy $g$ có $N$ không điểm và có bậc nhiều nhất là $N - 2$. Do đó $g = 0$ và $r_1 = r$.
:::

::: solution exr:chba-absolute-compute
1. Đa thức tốt nhất $q$ bậc 5 cho $\sqrt t$ có sự luân phiên tại 7 điểm của $[0, 1]$. Chương trình của @sec:chba-computing, với một lưới dày hơn ở gần 0, cho các điểm này là $0$, $0.014202$, $0.131525$, $0.375967$, $0.671397$, $0.909262$, $1$ và cho sai số $0.0278451186$. Với $t = x^2$, sai số của $q(x^2)$ đối với $|x|$ có dấu xen kẽ tại 13 điểm $\pm \sqrt{t_i}$. Vì $13 \ge 12$, đa thức $q(x^2)$ là tốt nhất đối với bậc 10 và cũng đối với bậc 11.
2. Tập 12 điểm này đối xứng qua 0, và 0 không phải là một trong các điểm. Do phép đối xứng $x \to -x$ và sự đổi dấu, các trọng số thỏa mãn $c_{11-i} = -c_i$. Đối với một hàm $f$ chẵn, tổng $\sum c_i f(x_i)$ bằng 0. Khi đó đa thức đầu tiên là đa thức nội suy tại 12 điểm. Thuật toán dùng các dấu $(-1)^i$, đưa vào điểm có sai số lớn nhất và lấy ra một điểm bên cạnh. Các điểm tiếp theo không còn đối xứng, mức là dương, và phương pháp hội tụ đến cùng số đó.
:::

::: solution exr:chba-lean
Tại $x$ và $z$ đường thẳng sẽ dương, và tại $y$ sẽ âm. Các số hạng dạng tích trong bước cuối cùng nói rằng giá trị tại $y$ ở giữa các giá trị tại $x$ và $z$.

```lean
import Mathlib.Tactic

theorem three_points {f : ℝ → ℝ} {δ x y z : ℝ} (hxy : x < y) (hyz : y < z)
    (hx : δ ≤ f x) (hy : f y ≤ -δ) (hz : δ ≤ f z) (α β : ℝ) :
    ¬ (|f x - (α * x + β)| < δ ∧ |f y - (α * y + β)| < δ ∧
      |f z - (α * z + β)| < δ) := by
  rintro ⟨h1, h2, h3⟩
  rw [abs_lt] at h1 h2 h3
  have a : 0 < α * x + β := by linarith [h1.2]
  have b : α * y + β < 0 := by linarith [h2.1]
  have c : 0 < α * z + β := by linarith [h3.2]
  nlinarith [mul_pos (sub_pos.2 hyz) a, mul_pos (sub_pos.2 hxy) c,
    mul_pos (sub_pos.2 (hxy.trans hyz)) (neg_pos.2 b)]
```
:::
