---
title: "Lời giải"
source: content/G26-convex-geometry/08-isoperimetric/solutions.md
source_hash: "d95ec921"
translator: agent
reviewed_by: ""
---

::: solution exr:isym-boxes
Xét một hình chữ nhật có các cạnh $a, b > 0$ và $2a + 2b = L$. Nó thỏa $ab \le (\frac{a + b}{2})^2 = \frac{L^2}{16}$, vì $(a + b)^2 - 4ab = (a - b)^2 \ge 0$. Dấu bằng chỉ xảy ra khi $a = b$. Một hộp có các cạnh $a, b, c > 0$ thỏa $S = 2(ab + bc + ca)$ và $V^2 = (ab)(bc)(ca)$. Bất đẳng thức giữa trung bình cộng và trung bình nhân cho ba số $ab$, $bc$, $ca$ cho $V^{2/3} \le \frac{S}{6}$, nên $V \le (S/6)^{3/2}$. Dấu bằng cần $ab = bc = ca$, tức là $a = b = c$.
:::

::: solution exr:isym-cylinder
Đặt $h = sr$ với $s > 0$. Khi đó $S = 2\pi r^2 (1 + s)$ và $V = \pi r^3 s$, nên
$$ q(s) = \frac{S^3}{36\pi V^2} = \frac{8\pi^3 r^6 (1 + s)^3}{36\pi^3 r^6 s^2} = \frac{2(1 + s)^3}{9 s^2} . $$
Thương này không phụ thuộc vào $r$, và $q(s) \to \infty$ khi $s \to 0$ và khi $s \to \infty$. Đạo hàm của $\log q$ là $\frac{3}{1 + s} - \frac{2}{s}$, và nó chỉ bằng $0$ khi $s = 2$. Vậy giá trị nhỏ nhất là $q(2) = \frac{2 \cdot 27}{36} = 1.5$, đạt tại $h = 2r$.
:::

::: solution exr:isym-corner
Vì $f$ lõm và không tăng, hàm $g(x) = f(|x|)$ lõm trên $[-a, a]$, nên $M = \{(x, y) : |x| \le a, \ |y| \le g(x)\}$ là một vật thể lồi. Biên của $M$ gồm bốn ảnh đối xứng của sợi dây, và chúng gặp nhau tại hữu hạn điểm. Theo phần 3 của @prop:isym-surface-area với $c_1 = 1$, ta có $S(M) = 4\ell$, và $M$ có diện tích $4A$. @thm:isym-isoperimetric cho $16\ell^2 \ge 16\pi A$, nên $A \le \ell^2/\pi$. Dấu bằng chỉ xảy ra nếu $M$ là một hình tròn. Tâm của hình tròn này là $0$, vì $M$ đối xứng qua cả hai trục, nên $K$ là một phần tư hình tròn. Một phần tư hình tròn bán kính $\varrho$ có $\ell = \frac{\pi \varrho}{2}$ và $A = \frac{\pi \varrho^2}{4} = \frac{\ell^2}{\pi}$.
:::

::: solution exr:isym-parallel
Hàm tựa của $K + tB$ là $h_K + t$, nên $w(K + tB) = w(K) + 2t$. Theo @eq:cbod-perimeter, chu vi là $\pi w(K) + 2\pi t = L + 2\pi t$. Theo @thm:mixv-steiner với $n = 2$, diện tích là $A + 2V(K, B) t + \pi t^2$, và $2V(K, B) = S(K) = L$. Khi đó
$$ (L + 2\pi t)^2 - 4\pi (A + Lt + \pi t^2) = L^2 + 4\pi L t + 4\pi^2 t^2 - 4\pi A - 4\pi L t - 4\pi^2 t^2 = L^2 - 4\pi A . $$
:::

::: solution exr:isym-two-ropes
Gọi $a > 0$ và $b > 0$ là độ dài của hai đoạn, với $a + b = \ell$. Theo @thm:isym-isoperimetric, diện tích của hai mảnh đất lồi lần lượt không vượt quá $\frac{a^2}{4\pi}$ và $\frac{b^2}{4\pi}$. Tổng của chúng không vượt quá $\frac{a^2 + b^2}{4\pi} = \frac{\ell^2 - 2ab}{4\pi} < \frac{\ell^2}{4\pi}$.
:::

::: solution exr:isym-polygons
Xét đa giác đều $m$ cạnh có bán kính ngoại tiếp $1$. Nó gồm $m$ tam giác cân có góc ở đỉnh bằng $\frac{2\pi}{m}$. Vậy $L = 2m \sin\frac{\pi}{m}$ và $A = \frac{m}{2} \sin\frac{2\pi}{m} = m \sin\frac{\pi}{m} \cos\frac{\pi}{m}$, và
$$ \frac{L^2}{4\pi A} = \frac{4m^2 \sin^2(\pi/m)}{4\pi m \sin(\pi/m) \cos(\pi/m)} = \frac{m \tan(\pi/m)}{\pi} . $$
Hàm `PolygonQuotient` của chương trình trong @sec:isym-steiner cho $1.6540$, $1.2732$, $1.1563$, $1.1027$, $1.0730$ và $1.0548$ với $m = 3, \dots, 8$. Đặt $g(x) = \frac{\tan x}{x}$ trên $(0, \frac{\pi}{2})$. Khi đó $x^2 g'(x) = \frac{x}{\cos^2 x} - \tan x = \frac{2x - \sin 2x}{2\cos^2 x} > 0$, nên $g$ tăng. Thương bằng $g(\frac{\pi}{m})$, và $\frac{\pi}{m}$ giảm theo $m$, nên thương giảm. Giới hạn của nó là $\lim_{x \downarrow 0} g(x) = 1$.
:::

::: solution exr:isym-ellipse
Một ánh xạ trực giao $g$ biến các đường thẳng song song với $u$ thành các đường thẳng song song với $gu$, giữ nguyên độ dài và biến $u^\perp$ lên $(gu)^\perp$. Vậy $\operatorname{St}_{gu}(gK) = g \operatorname{St}_u K$. Nhờ phần 6 của @prop:isym-steiner, ta có thể lấy $u = e_2$ và lấy hình elip là $E = \{(x, y) : \alpha x^2 + 2\beta xy + \gamma y^2 \le 1\}$, trong đó $\alpha, \gamma > 0$ và $D = \alpha\gamma - \beta^2 > 0$. Với một $x$ cố định, dây cung là tập các $y$ thỏa $\gamma y^2 + 2\beta x y + \alpha x^2 - 1 \le 0$. Các đầu mút của nó là $y = (-\beta x \pm \sqrt{\gamma - D x^2})/\gamma$, nên độ dài của nó là $\frac{2}{\gamma} \sqrt{\gamma - D x^2}$ khi $D x^2 \le \gamma$. Do đó $(x, y) \in \operatorname{St}_{e_2} E$ khi và chỉ khi $\gamma^2 y^2 \le \gamma - D x^2$, tức là
$$ \frac{D}{\gamma} x^2 + \gamma y^2 \le 1 . $$
Đây là một hình elip. Ma trận của nó có định thức $D$, giống như ma trận của $E$. Theo @thm:cvar-linear, tập $\{v : v^{\mathsf T} M v \le 1\}$ có diện tích $\pi/\sqrt{\det M}$, nên hai diện tích bằng nhau.
:::

::: solution exr:isym-cauchy
Theo @eq:mixv-mean-shadow, $S(K) = \frac{1}{\kappa_{n-1}} \int_{S^{n-1}} |K | u^\perp|_{n-1} \, d\sigma(u)$. Nếu $K \subseteq L$, thì $K | u^\perp \subseteq L | u^\perp$ với mọi $u$, nên hàm dưới dấu tích phân của $K$ không vượt quá hàm dưới dấu tích phân của $L$. Do đó $S(K) \le S(L)$.
:::

::: solution exr:isym-lean-rectangle
Mathlib có `four_mul_le_sq_add : 4 * a * b ≤ (a + b) ^ 2` cho các vành giao hoán có thứ tự. Nhân với $4$ và dùng $(2a + 2b)^2 = 4(a + b)^2$:

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

theorem rect_isoperimetric (a b : ℝ) : 16 * (a * b) ≤ (2 * a + 2 * b) ^ 2 := by
  have h := four_mul_le_sq_add a b
  calc 16 * (a * b) = 4 * (4 * a * b) := by ring
    _ ≤ 4 * (a + b) ^ 2 := by linarith
    _ = (2 * a + 2 * b) ^ 2 := by ring
```

Chúng tôi đã kiểm tra chứng minh này bằng Lean và bản Mathlib đã cố định trên máy kiểm tra của chúng tôi. Lean chấp nhận nó, không có lỗi và không có cảnh báo.
:::

::: solution exr:isym-triangle
Gọi $a, b, c$ là các cạnh và đặt $s = \frac{L}{2}$. Công thức Heron là $A^2 = s(s - a)(s - b)(s - c)$. Ba số $s - a$, $s - b$, $s - c$ dương và có tổng bằng $s$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, tích của chúng không vượt quá $(s/3)^3$, và dấu bằng chỉ xảy ra nếu $a = b = c$. Vậy $A^2 \le \frac{s^4}{27}$ và $A \le \frac{s^2}{3\sqrt3} = \frac{L^2}{12\sqrt3}$.
:::

::: solution exr:isym-nonconvex
Với $\theta \in [0, \pi)$, đặt $p_\theta(x) = \langle x, (\cos\theta, \sin\theta) \rangle$. Một đoạn thẳng có độ dài $a$ theo hướng $\varphi$ có hình chiếu với độ dài $a |\cos(\theta - \varphi)|$, và $\int_0^\pi |\cos(\theta - \varphi)| \, d\theta = 2$. Vậy
$$ 2 \sum_j |e_j| = \int_0^\pi \sum_j |p_\theta(e_j)| \, d\theta . $$
Cố định $\theta$. Trên tập compact $A$, hàm tuyến tính $p_\theta$ đạt giá trị lớn nhất tại một điểm của $\partial A$, vì tại một điểm trong, giá trị của nó vẫn có thể tăng. Điều tương tự đúng với giá trị nhỏ nhất. Hai giá trị này là $h(\theta)$ và $-h(\theta + \pi)$, trong đó $h$ là hàm tựa của $\operatorname{conv} A$. Đường đóng đi từ một điểm có giá trị nhỏ nhất tới một điểm có giá trị lớn nhất rồi quay lại. Mỗi phần trong hai phần đó có hình chiếu với tổng độ dài ít nhất là $h(\theta) + h(\theta + \pi)$. Vậy $\sum_j |p_\theta(e_j)| \ge 2(h(\theta) + h(\theta + \pi))$, và
$$ \sum_j |e_j| \ge \int_0^\pi \big( h(\theta) + h(\theta + \pi) \big) \, d\theta = \int_0^{2\pi} h(\theta) \, d\theta = \operatorname{per}(\operatorname{conv} A) $$
theo @eq:cbod-perimeter.
:::

::: solution exr:isym-urysohn-flat
Nếu $K$ không có điểm trong, thì $\operatorname{vol}(K) = 0$, và dấu bằng có nghĩa là $w(K) = 0$. Bề rộng $w_K(u)$ liên tục và lớn hơn hoặc bằng $0$, nên trung bình của nó chỉ bằng $0$ nếu $w_K = 0$ trên mặt cầu. Với hai điểm $x \ne y$ của $K$ và $u = (x - y)/|x - y|$, ta có $w_K(u) \ge \langle x - y, u \rangle = |x - y| > 0$. Vậy $w(K) = 0$ khi và chỉ khi $K$ là một điểm.
:::

::: solution exr:isym-shadow
Đặt $K' = K | u^\perp$. Đường thẳng phía trên $x' \in K'$ cắt $K$ theo khoảng từ $a(x')$ tới $b(x')$, và cắt $K + s[-u, u]$ theo khoảng từ $a(x') - s$ tới $b(x') + s$. Theo @prop:cvar-rotation và @thm:fub-tonelli, $\operatorname{vol}(K + s[-u, u]) = \operatorname{vol}(K) + 2s |K'|_{n-1}$. Vì $K + s[-u, u] \subseteq K + sB$, phần 2 của @prop:isym-surface-area cho
$$ S(K) = \lim_{s \downarrow 0} \frac{\operatorname{vol}(K + sB) - \operatorname{vol}(K)}{s} \ge 2 |K'|_{n-1} . $$
:::

::: solution exr:isym-quadrilateral
Gọi $\alpha$ là góc giữa hai cạnh $a$ và $b$, và $\gamma$ là góc giữa hai cạnh $c$ và $d$. Đường chéo $p$ chia tứ giác thành hai tam giác, và nó thỏa $p^2 = a^2 + b^2 - 2ab \cos\alpha = c^2 + d^2 - 2cd \cos\gamma$. Vậy
$$ ab \cos\alpha - cd \cos\gamma = k , \qquad k = \tfrac12 (a^2 + b^2 - c^2 - d^2) , $$
và $2A = ab \sin\alpha + cd \sin\gamma$. Bình phương cả hai đẳng thức rồi cộng lại:
$$ 4A^2 + k^2 = a^2 b^2 + c^2 d^2 - 2abcd \cos(\alpha + \gamma) \le (ab + cd)^2 , $$
và dấu bằng xảy ra khi và chỉ khi $\alpha + \gamma = \pi$. Khi đó
$$ 16A^2 \le 4(ab + cd)^2 - 4k^2 = \big( (c + d)^2 - (a - b)^2 \big) \big( (a + b)^2 - (c - d)^2 \big) , $$
và vế phải là tích của bốn thừa số. Hai góc đối nhau có tổng bằng $\pi$ khi và chỉ khi các đỉnh nằm trên một đường tròn.
:::

::: solution exr:isym-hurwitz
(a) Với các hàm liên tục $f$ và $g$ có chu kỳ $2\pi$, đặt $\langle f, g \rangle = \frac{1}{2\pi} \int_0^{2\pi} f \bar g \, ds$ và $\lVert f \rVert^2 = \langle f, f \rangle$. Các hàm $e^{ins}$ lập thành một hệ trực chuẩn, và $\hat f_n = \langle f, e^{ins} \rangle$. Đặt $f_N(s) = \sum_{|n| \le N} \hat f_n e^{ins}$. Khi đó $f - f_N$ trực giao với $e^{ins}$ khi $|n| \le N$. Vậy với mọi đa thức lượng giác $P$ có bậc không quá $N$, ta có
$$ \lVert f - P \rVert^2 = \lVert f - f_N \rVert^2 + \lVert f_N - P \rVert^2 \ge \lVert f - f_N \rVert^2 = \lVert f \rVert^2 - \sum_{|n| \le N} |\hat f_n|^2 . $$
Cho $\varepsilon > 0$. Theo @cor:sw-trigonometric, có một đa thức lượng giác $P$ thỏa $|f - P| < \varepsilon$ tại mọi điểm. Nếu $N$ lớn hơn hoặc bằng bậc của nó, thì vế phải nhỏ hơn $\varepsilon^2$, và vế phải lớn hơn hoặc bằng $0$. Điều này chứng minh đẳng thức.

Từ đó suy ra hai hệ quả. Nếu mọi $\hat f_n$ đều bằng $0$, thì $\lVert f \rVert = 0$, và $f = 0$ vì $f$ liên tục. Ngoài ra $\langle f, g \rangle = \frac14 \sum_{k=0}^{3} i^k \lVert f + i^k g \rVert^2$, và cũng vậy, $a \bar b = \frac14 \sum_{k=0}^{3} i^k |a + i^k b|^2$ với các số phức. Vậy đẳng thức cho bốn hàm $f + i^k g$ cho $\langle f, g \rangle = \sum_n \hat f_n \overline{\hat g_n}$.

(b) Tích phân từng phần trên một chu kỳ cho thấy $z'$ có các hệ số $in \hat z_n$. Theo (a),
$$ 1 = \frac{1}{2\pi} \int_0^{2\pi} |z'|^2 \, ds = \sum_n n^2 |\hat z_n|^2 . $$
Tiếp theo, $z' \bar z = (x x' + y y') + i(x y' - y x')$, và tích phân từng phần cho $\int_0^{2\pi} y x' \, ds = -\int_0^{2\pi} x y' \, ds$. Vậy phần ảo của $\langle z', z \rangle$ là $\frac{F}{\pi}$. Theo (a), $\langle z', z \rangle = i \sum_n n |\hat z_n|^2$. Vậy $F = \pi \sum_n n |\hat z_n|^2$, và
$$ \pi - F = \pi \sum_n (n^2 - n) |\hat z_n|^2 \ge 0 , $$
vì $n^2 - n \ge 0$ với mọi số nguyên $n$, và dấu bằng chỉ xảy ra khi $n = 0$ và khi $n = 1$. Nếu $F = \pi$, thì $\hat z_n = 0$ khi $n \ne 0, 1$. Mọi hệ số của hàm $z(s) - \hat z_0 - \hat z_1 e^{is}$ đều bằng $0$, nên hàm này bằng $0$ theo (a). Ngoài ra $|\hat z_1|^2 = 1$, nên $\hat z_1 = e^{i s_0}$. Ngược lại, hàm $z(s) = c + e^{i(s + s_0)}$ có $\hat z_1 = e^{i s_0}$ và $\hat z_n = 0$ khi $n \ne 0, 1$, nên $F = \pi$.

(c) Vật thể $K$ nằm giữa đồ thị của một hàm lồi $g_1$ và đồ thị của một hàm lõm $g_2$ trên một đoạn $[a, b]$ của trục $x$. Các hàm này liên tục trên $(a, b)$, cũng như mọi hàm lồi và mọi hàm lõm. Tại đầu mút $a$, tính lồi cho $g_1(x) \le g_1(a) + \frac{x - a}{b - a} (g_1(b) - g_1(a))$, nên $\limsup_{x \downarrow a} g_1(x) \le g_1(a)$. Nếu $x_k \downarrow a$ và $g_1(x_k) \to c$, thì $(a, c) \in K$ vì $K$ đóng, nên $g_1(a) \le c$. Vậy $g_1$ liên tục tại $a$. Đầu mút kia và hàm $g_2$ được xét tương tự. Điều tương tự đúng với trục $y$, và $\partial K$ là đường cong đóng $\gamma$ thuộc lớp $C^1$, nên $K$ là một miền sơ cấp (@def:elementary-region). Nếu cần, thay $\gamma(t)$ bằng $\gamma(-t)$ để $\gamma$ chạy ngược chiều kim đồng hồ.

Trước hết, $\ell \le L$. Chọn $0 = t_0 < t_1 < \dots < t_m = \ell$ và đặt $C_i = \gamma([t_{i-1}, t_i])$. Ta khẳng định rằng $\mathcal{H}^1(C_i) \ge |\gamma(t_i) - \gamma(t_{i-1})|$. Nếu hai điểm này trùng nhau thì điều đó là hiển nhiên. Nếu không, phép chiếu vuông góc lên đường thẳng qua hai điểm có hằng số Lipschitz $1$. Nó biến tập liên thông $C_i$ thành một tập con liên thông của đường thẳng chứa hai điểm này, nên tập con đó chứa đoạn thẳng nối chúng. Bây giờ @prop:haus-lipschitz và @lem:isym-hyperplane với $c_1 = 1$ cho điều khẳng định. Các tập $C_i$ compact, hợp của chúng là $\partial K$, và hai tập bất kỳ trong chúng chỉ có chung hữu hạn điểm, vì $\gamma$ là đơn ánh trên $[0, \ell)$. Mỗi điểm có độ đo $0$, và $\mathcal{H}^1$ là một độ đo trên các tập Borel (@thm:haus-properties). Vậy phần 3 của @prop:isym-surface-area cho
$$ \sum_{i=1}^m |\gamma(t_i) - \gamma(t_{i-1})| \le \sum_{i=1}^m \mathcal{H}^1(C_i) = \mathcal{H}^1(\partial K) = S(K) = L . $$
Theo @def:arc-length và @thm:arc-length-integral, cận trên đúng của vế trái theo mọi phân hoạch là $\int_0^\ell |\gamma'| \, dt = \ell$. Vậy $\ell \le L$.

Viết $\gamma = (x, y)$. Vì $\gamma$ chạy đúng một vòng quanh $\partial K$, @thm:green-elementary cho trường vectơ $(0, x)$ cho ta $A = \int_0^\ell x y' \, dt$. Hàm $z(s) = \frac{2\pi}{\ell} \gamma(\frac{\ell s}{2\pi})$, nhận giá trị trong $\mathbb{C} = \mathbb{R}^2$, có chu kỳ $2\pi$ và thỏa $|z'| = 1$, và số $F$ của nó là $(\frac{2\pi}{\ell})^2 A$. Theo (b), $(\frac{2\pi}{\ell})^2 A \le \pi$, tức là $4\pi A \le \ell^2 \le L^2$. Chứng minh bằng chuỗi Fourier này là của Hurwitz [@hurwitz1902, pp. 392-394].
:::

::: solution exr:isym-bonnesen-r
Theo @eq:isym-bonnesen-quadratic, $\pi r^2 - L r + A \le 0$. Nhân với $4\pi$, ta được $4\pi A \le 4\pi L r - 4\pi^2 r^2$, nên $L^2 - 4\pi A \ge L^2 - 4\pi L r + 4\pi^2 r^2 = (L - 2\pi r)^2$. Cùng bước đó với $R$ cho cận thứ hai. Chứng minh của @thm:isym-bonnesen cho tam thức bậc hai với các đa giác, và giới hạn trong bước 5 của chứng minh đó cho tam thức bậc hai với mọi vật thể lồi có điểm trong. Một đoạn thẳng có độ dài $a$ có $r = 0$, $R = \frac{a}{2}$, $L = 2a$ và $A = 0$, nên tam thức bậc hai là $t(\pi t - 2a)$, và nó nhỏ hơn hoặc bằng $0$ khi $t = r$ và khi $t = R$. Với một điểm, mọi số hạng đều bằng $0$. Bây giờ $(L - 2\pi r) + (2\pi R - L) = 2\pi (R - r)$, nên một trong hai số đó có giá trị tuyệt đối ít nhất là $\pi(R - r)$. Bình phương của số đó không vượt quá $L^2 - 4\pi A$, và đây là @eq:isym-bonnesen. Với hình vuông đơn vị, ta có $(4 - \pi)^2 = 0.7369$, $(\pi\sqrt2 - 4)^2 = 0.1961$ và $\pi^2 (R - r)^2 = 0.4233$. Cận thứ nhất là tốt nhất.
:::

::: solution exr:isym-tetrahedra
(a) Theo phần 1 của @thm:pltp-facets, viết $P = \{x : \langle x, u_i \rangle \le h_i, \ i = 1, \dots, 4\}$. Nón $\{z : \langle z, u_i \rangle \le 0 \text{ với mọi } i\}$ là $\{0\}$, vì một vectơ $z \ne 0$ trong nón này sẽ cho $P + sz \subseteq P$ với mọi $s \ge 0$. Theo @prop:mixv-closed, $\sum_i \lambda_i u_i = 0$, trong đó $\lambda_i = |F(P, u_i)|_2 > 0$. Nếu ba trong các $u_i$, chẳng hạn $u_1, u_2, u_3$, phụ thuộc tuyến tính, thì có một vectơ $d \ne 0$ trực giao với chúng, và khi đó vectơ này cũng trực giao với $u_4$ do đẳng thức cân bằng. Như vậy $d$ nằm trong nón, và điều này sai. Vậy các quan hệ phụ thuộc tuyến tính của $u_1, \dots, u_4$ là các bội của $\lambda$. Ta tìm $c$ và $\varrho$ sao cho $\langle c, u_i \rangle + \varrho = h_i$ với mọi $i$. Đây là một hệ tuyến tính gồm bốn phương trình với các hàng $(u_i, 1)$. Một quan hệ phụ thuộc $\sum_i \mu_i (u_i, 1) = 0$ cho $\mu = t\lambda$ và $t \sum_i \lambda_i = 0$, nên $t = 0$. Vậy hệ có nghiệm. Khi đó $P = \{x : \langle x - c, u_i \rangle \le \varrho\}$. Nếu $\varrho \le 0$, thì với mọi $x \in P$, vectơ $x - c$ nằm trong nón, nên $P = \{c\}$, và điều này sai. Vậy $P = c + \varrho Q$, trong đó $Q$ là tập của @thm:isym-lindelof, và tập này chỉ phụ thuộc vào các pháp tuyến. Mọi tứ diện như vậy là ảnh vị tự của nhau, và theo phần 5 của @prop:isym-surface-area, chúng có cùng giá trị $S^3/V^2$. Tứ diện đều có cạnh $a$ thỏa $S = \sqrt3 a^2$ và $V = a^3/(6\sqrt2)$, nên $S^3/V^2 = 3\sqrt3 \cdot 72 = 216\sqrt3$.

(b) Một hình hộp là một tập $P = \{x : \alpha_i \le \langle x, u_i \rangle \le \beta_i, \ i = 1, 2, 3\}$, trong đó $u_i$ là các vectơ đơn vị độc lập tuyến tính, và các pháp tuyến của mặt tối đa của nó là $\pm u_1, \pm u_2, \pm u_3$. Gọi $U$ là ma trận có các hàng $u_i$. Khi đó $Q = U^{-1}[-1, 1]^3$ có thể tích $8/|\det U|$ theo @thm:cvar-linear. Ngoài ra $|\det U| = |\langle u_1, u_2 \times u_3 \rangle| \le |u_2 \times u_3| \le 1$. Theo @eq:isym-lindelof, $S^3 \ge 27 \operatorname{vol}(Q) V^2 \ge 216 V^2$. Dấu bằng cần $|\det U| = 1$, nên $u_2 \perp u_3$, vectơ $u_1$ song song với $u_2 \times u_3$, và $Q$ là một hình lập phương. Dấu bằng cũng cần $P = \lambda Q + x$, nên $P$ là một hình lập phương.
:::

::: solution exr:isym-honeycomb
(a) Theo @exr:isym-polygons, khi $A = 1$, ta có $L^2 = 4\pi A \cdot \frac{m \tan(\pi/m)}{\pi} = 4m \tan(\pi/m)$. Vậy $L = 2\sqrt{m \tan(\pi/m)}$, và theo bài tập đó, nó giảm theo $m$.

(b) Mỗi cạnh thuộc hai ô, nên độ dài tính cho mỗi ô là $\frac{L}{2} = \sqrt{m \tan(\pi/m)}$. Điều này cho $\sqrt{3\sqrt3} = 2.2795$ với các tam giác, $2$ với các hình vuông và $\sqrt{2\sqrt3} = 12^{1/4} = 1.8612$ với các lục giác.

(c) Cho $P$ là một đa giác lồi $m$ cạnh có diện tích $1$, với các pháp tuyến ngoài $u_1, \dots, u_m$ theo thứ tự quanh đường tròn. Đặt $u_{m+1} = u_1$, và gọi $\theta_i$ là góc từ $u_i$ tới $u_{i+1}$. Khi đó $\sum_i \theta_i = 2\pi$, và $0 < \theta_i < \pi$. Thật vậy, nếu không thì mọi pháp tuyến nằm trong một nửa mặt phẳng đóng, và có một vectơ $d \ne 0$ thỏa $\langle d, u_i \rangle \le 0$ với mọi $i$, nên $P$ không bị chặn. Đa giác $Q$ của @thm:isym-lindelof tiếp xúc với đường tròn đơn vị tại các điểm $u_i$. Đỉnh của $Q$ giữa cạnh $i$ và cạnh $i + 1$, điểm $0$, và hai điểm $u_i$ và $u_{i+1}$ tạo thành một hình cánh diều có diện tích $\tan(\theta_i/2)$. Vậy $\operatorname{area}(Q) = \sum_i \tan(\theta_i/2)$. Hàm $\tan$ lồi ngặt trên $[0, \frac{\pi}{2})$, vì trên khoảng đó $\tan'' = 2\tan \cdot (1 + \tan^2) > 0$. Theo bất đẳng thức Jensen, $\operatorname{area}(Q) \ge m \tan(\pi/m)$, và dấu bằng chỉ xảy ra nếu mọi $\theta_i = \frac{2\pi}{m}$. Khi $n = 2$, bất đẳng thức @eq:isym-lindelof cho $L^2 \ge 4 \operatorname{area}(Q) \ge 4m \tan(\pi/m)$, và đây là bình phương của chu vi trong (a). Dấu bằng cần các góc bằng nhau và $P = \lambda Q + x$, nên $P$ là đa giác đều.

(d) Theorem 1-A của [@hales2001] nói về các thành phần liên thông bị chặn của phần bù của một đồ thị hữu hạn địa phương gồm các đường cong trơn, trong đó mọi thành phần đều có diện tích bằng đơn vị. Các ô này không nhất thiết lồi, các cạnh của chúng có thể cong, và số cạnh của chúng thay đổi. Định lý đó so sánh chu vi với diện tích bên trong các hình tròn lớn qua một giới hạn trên. Các phần (a) đến (c) xét từng đa giác lồi một, và không nói gì về các ô cong hay không lồi. Hales viết rằng L. Fejes Tóth đã chứng minh giả thuyết tổ ong vào năm 1943 cho các ô lồi. Hales chứng minh trường hợp tổng quát qua một bất đẳng thức đẳng chu lục giác cho các đường cong đóng, là Theorem 4 của ông.
:::

::: answer chk:isym-opening

1. Diện tích $a(\frac12 - a)$ lớn nhất tại $a = \frac14$, và tại đó nó bằng $\frac{1}{16} = 0.0625$.
2. Hình lập phương có cạnh $1$ có hình cầu nội tiếp bán kính $\frac12$, nên thương là $1 / (\frac{4\pi}{3} \cdot \frac18) = \frac{6}{\pi} = 1.9099$.
3. Cạnh $1$ và chiều cao $\frac{\sqrt3}{2}$ cho $A = \frac{\sqrt3}{4}$ và $L = 3$, nên $\frac{L^2}{4\pi A} = \frac{9}{\pi\sqrt3} = \frac{3\sqrt3}{\pi} = 1.6540$.
:::

::: answer chk:isym-surface

1. Trong $\mathbb{R}^2$, đoạn thẳng có số chiều $n - 1 = 1$, nên $S = 2 \cdot 1 = 2$. Trong $\mathbb{R}^3$, số chiều của nó không quá $n - 2$, nên $S = 0$.
2. Phân loại các điểm của $K + sB$ theo điểm gần nhất của chúng trong $K$. Phần trong của hình vuông cho tấm $1 \times 2s$, bốn cạnh cho bốn nửa hình trụ bán kính $s$ và độ dài $1$, và bốn đỉnh cho bốn phần tư của $sB$. Vậy $\operatorname{vol}(K + sB) = 2s + 2\pi s^2 + \frac{4\pi}{3} s^3$, và $S(K) = 2$.
3. Một đa diện lồi không có điểm trong thì nằm trong một siêu phẳng, và mọi điểm của nó là điểm biên. Khi đó $\mathcal{H}^{n-1}(\partial P) = c_{n-1} |P|_{n-1}$, còn $S(P) = 2|P|_{n-1}$ tính cả hai mặt.
:::

::: answer chk:isym-theorem

1. Khi $n = 2$, ta có $S(K) = L$ và $\kappa_2 = \pi$, nên @eq:isym-isoperimetric trở thành $L^2 \ge 4\pi A$. Hình chữ nhật cho $36 \ge 8\pi = 25.13$.
2. Ta có $\delta = 3.3080^{1/3} - 1 = 0.4900$.
3. Một đoạn thẳng có độ dài $a > 0$ thỏa $S = 2a > 0$ và $\operatorname{vol} = 0$, nên nó không cho dấu bằng. Chỉ các điểm cho dấu bằng.
:::

::: answer chk:isym-steiner

1. Mọi dây cung thẳng đứng của $Q$ đều có độ dài $1$, nên $\operatorname{St}_{e_2} Q = [0, 1] \times [-\frac12, \frac12]$.
2. Ta cần nó cho khẳng định rằng dây cung phía trên $x'$ nằm trong khoảng từ $-\tau$ tới $\tau$. Không có nó, một dây cung dài có thể nằm xa phần giữa, và $x$ không nhất thiết thuộc $A$.
3. Hình vuông $[-1, 1]^2$ với $u = e_2$. Mọi vật thể đối xứng qua $u^\perp$ đều thỏa $\operatorname{St}_u K = K$.
:::

::: answer chk:isym-width

1. Hình lục giác gồm sáu tam giác đều cạnh $\frac12$, nên diện tích của nó là $6 \cdot \frac{\sqrt3}{4} \cdot \frac14 = \frac{3\sqrt3}{8}$.
2. Tam giác Reuleaux có bề rộng $1$ theo mọi hướng, nên $w = 1 = \operatorname{diam}$, và cả hai cận đều là $\frac{\pi}{4} = 0.7854 \ge 0.7048$.
3. Chỉ trong trường hợp dấu bằng xảy ra, qua $\frac12 K + \frac12 K = K$ và @thm:brmk-equality. Cận $\operatorname{vol}(K) \le \operatorname{vol}(M)$ đúng với mọi tập compact.
:::

::: answer chk:isym-bonnesen

1. Ta có $L^2 - 4\pi A = 9 - \pi\sqrt3 = 3.5586$ và $R - r = \frac{1}{2\sqrt3}$, nên $\pi^2 (R - r)^2 = \frac{\pi^2}{12} = 0.8225$.
2. Nó làm cho $N_{\partial P}(x)$ hữu hạn, đặt mỗi giao điểm vào phần trong tương đối của một cạnh, và làm cho đường tròn cắt ngang đường thẳng chứa cạnh tại điểm đó. Không có điều này, một đường tròn có thể tiếp xúc với $\partial P$ tại một điểm và vẫn nằm trong $P$.
3. Khi $R = r$. Chứng minh trường hợp dấu bằng xảy ra ở trên cho thấy khi đó $K$ là một hình tròn hoặc một điểm.
:::

::: answer chk:isym-lindelof

1. Tập $Q$ là tứ diện đều có bán kính nội tiếp $1$. Cạnh của nó là $2\sqrt6$ và thể tích của nó là $8\sqrt3$. Với cạnh $1$, ta có $S^3 = 3\sqrt3$ và $27 \cdot 8\sqrt3 \cdot (\frac{\sqrt2}{12})^2 = 3\sqrt3$.
2. Chứng minh dùng phần 1 của @thm:pltp-facets và @lem:mixv-first-variation, và hai kết quả này cần $\dim P = n$. Với một đa diện lồi dẹt, vế phải của @eq:isym-lindelof bằng $0$, nên cận này không nói gì về nó.
3. Tam giác nào cũng có một đường tròn nội tiếp, và đường tròn này tiếp xúc với ba cạnh của tam giác. Tâm của nó là giao điểm của các đường phân giác của các góc. Vậy mỗi tam giác có dạng $c + \varrho Q$.
:::

::: answer chk:isym-stability

1. Ta có $L = 6$ và $A = 2$, nên $S(B_K) = 2\sqrt{2\pi} = 5.0133$ và $\delta = 0.1968$.
2. Ta có $|E \,\Delta\, (x + B_E)| \le |E| + |B_E| = 2|B_E|$.
3. Ta có $S(B_K) = 2\pi$, nên $L = 2\pi(1 + \delta)$ và $L^2 - 4\pi A = 4\pi^2 (2\delta + \delta^2)$. Bây giờ hãy dùng $R - r \le \frac1\pi \sqrt{L^2 - 4\pi A}$.
:::
