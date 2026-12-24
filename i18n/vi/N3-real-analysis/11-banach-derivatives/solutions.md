---
title: Lời giải
source: content/N3-real-analysis/11-banach-derivatives/solutions.md
source_hash: "78097674"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bder-frechet
1. Khai triển: $\lVert a + h \rVert^2 - \lVert a \rVert^2 - 2 a \cdot h = \lVert h \rVert^2$, là $o(\lVert h \rVert)$. Ánh xạ $h \mapsto 2 a \cdot h$ là tuyến tính, nên nó là $Df(a)$.
2. Ánh xạ $\delta$ là tuyến tính, và $|\delta(f)| \le \lVert f \rVert_\infty$, nên nó bị chặn. Theo phần 2 của @ex:bder-linear-bilinear, $D\delta(f) = \delta$ với mỗi $f$.
3. Theo @eq:bder-inverse-derivative với $A = I$, đạo hàm là $H \mapsto -H$. Chuỗi Neumann $(I + H)^{-1} = I - H + H^2 - \cdots$ có cùng số hạng tuyến tính, và phần còn lại của chuỗi có chuẩn nhiều nhất là $\lVert H \rVert^2 / (1 - \lVert H \rVert)$.
:::

::: answer chk:bder-examples
1. Khai triển $(f + h)^3 = f^3 + 3 f^2 h + 3 f h^2 + h^3$. Vậy $DF(f) h = 3 \int_0^1 f^2 h$, và phần dư nhiều nhất là $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$.
2. Theo @prop:bder-superposition với $g = \exp$, $DN(0) h = e^0 h = h$. Vậy $DN(0)$ là ánh xạ đồng nhất của $C[0, 1]$.
3. Cho $q(\gamma, \eta) = \frac12 \int_0^1 \gamma' \cdot \eta' \, dt$. Nó là song tuyến tính, và $|q(\gamma, \eta)| \le \frac12 \lVert \gamma' \rVert_\infty \lVert \eta' \rVert_\infty \le \frac12 \lVert \gamma \rVert_{C^1} \lVert \eta \rVert_{C^1}$. Theo @eq:bder-bilinear và quy tắc dây chuyền, $DE(\gamma) h = q(h, \gamma) + q(\gamma, h) = \int_0^1 \gamma' \cdot h'$.
:::

::: answer chk:bder-gateaux
1. Với $t \ne 0$, $f(tu, tw)/t = u w^2 / (u^2 + w^2)$, nên $\partial_v f(0) = u w^2 / (u^2 + w^2)$. Nó không tuyến tính: các hướng $(1, 0)$ và $(0, 1)$ cho $0$, nhưng tổng của chúng $(1, 1)$ cho $\frac12$.
2. Với $v \ne 0$, thương $\lVert t v \rVert / t = (|t|/t) \lVert v \rVert$ bằng $\lVert v \rVert$ khi $t > 0$ và bằng $-\lVert v \rVert$ khi $t < 0$. Vậy giới hạn không tồn tại, và chuẩn không có đạo hàm theo hướng tại $0$ theo bất kỳ hướng $v \ne 0$ nào.
3. Thương bằng $\big( (f(0) + t h(0))^2 - f(0)^2 \big)/t = 2 f(0) h(0) + t h(0)^2$, nên $\partial_h \delta(f) = 2 f(0) h(0)$.
:::

::: answer chk:bder-rules
1. Cho $b(x, y) = x \cdot y$ trên $\mathbb{R}^n$. Theo @cor:bder-product-rule, hàm $\gamma \cdot \gamma$ có đạo hàm $2 \gamma \cdot \gamma'$. Nó là hằng số $1$, nên đạo hàm của nó bằng $0$.
2. Dùng quy tắc tích hai lần, $Df(A) H = H A^2 + A H A + A^2 H$.
3. Đoạn thẳng từ $0$ đến $x$ nằm trong hình cầu, là tập lồi. Theo @thm:bder-mean-value, $\lVert f(x) - f(0) \rVert \le 2 \lVert x \rVert < 2$.
:::

::: answer chk:bder-c1
1. Với $x \ne 0$, $f'(x) = 2|x|$, và tại $0$ thương $f(h)/h = |h|$ tiến tới $0$. Vậy $f' = 2|x|$ liên tục, và $f$ thuộc lớp $C^1$. Theo @prop:bder-c1-strict, đạo hàm ngặt tại $0$ là $f'(0) = 0$.
2. Ta có $(DF(f) - DF(g)) h = 2 \int_0^1 (f - g) h$, có giá trị tuyệt đối nhiều nhất là $2 \lVert f - g \rVert_1 \lVert h \rVert_\infty$. Với bất đẳng thức ngược lại, cho $h_n = \max(-1, \min(1, n(f - g)))$. Khi đó $\lVert h_n \rVert_\infty \le 1$ và $|(f - g) h_n - |f - g|| \le 1/n$, nên $2 \int (f - g) h_n \to 2 \lVert f - g \rVert_1$.
3. Theo @eq:bder-strict với $A = 0$, với mỗi $\varepsilon > 0$ có $\delta > 0$ sao cho $\lVert f(x) - f(x') \rVert \le \varepsilon \lVert x - x' \rVert$ với $x, x' \in B(a, \delta)$, $x \ne x'$.
:::

::: answer chk:bder-inverse
1. Theo @eq:bder-inverse-derivative-g, $g'(2) = 1/f'(g(2)) = 1/f'(1) = \frac14$.
2. Với $a \ne 0$, đạo hàm $2a$ khả nghịch, và nghịch đảo địa phương là $\sqrt{y}$ khi $a > 0$ và $-\sqrt{y}$ khi $a < 0$. Tại $0$ không có nghịch đảo địa phương, vì $f(x) = f(-x)$ và $f$ không đơn ánh trên bất kỳ khoảng nào quanh $0$.
3. Vì $F(0) = 0$, nghịch đảo địa phương có $G(0) = 0$, và $DG(0) = DF(0)^{-1}$. Vậy $DG(0) c = \int_0^x c(s) \, ds$.
:::

::: answer chk:bder-implicit
1. Với mỗi $x$, ánh xạ $y \mapsto y^3 + y$ là tăng và toàn ánh lên $\mathbb{R}$, nên có đúng một $y = g(x)$. Vì $D_2 F = 3 y^2 + 1 > 0$, @thm:bder-implicit-function tại mỗi điểm cho thấy $g$ thuộc lớp $C^1$, với $g'(x) = 1/(3 g(x)^2 + 1)$. Vậy $g'(0) = 1$.
2. Ở đây $D_2 F(0, 0) = 2y = 0$, không khả nghịch. Tập nghiệm là $y = \pm x^{3/2}$ với $x \ge 0$. Nó có hai điểm trên mỗi $x > 0$, nên nó không là một đồ thị trên trục $x$ gần $(0, 0)$.
3. Với $x = 0.3473$ ta có $3 x^2 - 3 = -2.638$, nên $dx/dc = -1/(3x^2 - 3) = 0.379$.
:::

::: answer chk:bder-newton
1. Ở đây $Df(A) S = AS + SA$. Bước $S$ là nghiệm của phương trình Sylvester $AS + SA = C - A^2$, và bước lặp tiếp theo là $A + S$.
2. Ở đây $r = \min(\rho, \frac18)$, và $0.1 < \frac18$. Với $2\beta L = 4$ ta có $\lVert x_1 - p \rVert \le 0.04$, $\lVert x_2 - p \rVert \le 0.0064$ và $\lVert x_3 - p \rVert \le 1.7 \cdot 10^{-4}$.
3. Với $\lambda = 0$, ánh xạ $F(u) = Tu$ là tuyến tính với $DF(u) = T$. Bước là nghiệm của $T s = -T u$, nên $s = -u$ và $u + s = 0$.
:::

## Bài tập

::: solution exr:bder-linear-bilinear-maps
1. Ánh xạ $L$ là tuyến tính, và $|L(f)| \le \lVert f \rVert_\infty \int_0^1 x \, dx = \frac12 \lVert f \rVert_\infty$. Vậy $DL(f) = L$ với phần dư bằng $0$.
2. Khai triển: $Q(f + h) - Q(f) = f(0) h(1) + h(0) f(1) + h(0) h(1)$. Vậy $DQ(f) h = f(0) h(1) + h(0) f(1)$, và phần dư $h(0) h(1)$ nhiều nhất là $\lVert h \rVert_\infty^2$.
3. Ánh xạ $P$ là song tuyến tính với $|P(f, g)| \le \lVert f \rVert_\infty \lVert g \rVert_\infty$. Theo @eq:bder-bilinear, $DP(f, g)(h, k) = \int_0^1 (h g + f k)$, và phần dư $\int_0^1 h k$ nhiều nhất là $\lVert (h, k) \rVert^2$.
:::

::: solution exr:bder-cube-integral
1. Từ $(f + h)^3 - f^3 - 3 f^2 h = 3 f h^2 + h^3$, phần dư nhiều nhất là $(3 \lVert f \rVert_\infty + \lVert h \rVert_\infty) \lVert h \rVert_\infty^2$. Ánh xạ $h \mapsto 3 \int f^2 h$ là tuyến tính với chuẩn nhiều nhất là $3 \lVert f \rVert_\infty^2$.
2. Ta có $(DF(f) - DF(g)) h = 3 \int_0^1 (f^2 - g^2) h$, và $|f^2 - g^2| = |f + g| \, |f - g| \le (\lVert f \rVert_\infty + \lVert g \rVert_\infty) \lVert f - g \rVert_\infty$.
3. Nếu $\int_0^1 f^2 h = 0$ với mọi $h$, thì $h = f^2$ cho $\int_0^1 f^4 = 0$, nên $f = 0$. Ngược lại $DF(0) = 0$. Vậy $f = 0$ là điểm tới hạn duy nhất.
:::

::: solution exr:bder-gateaux-examples
1. Với $w \ne 0$, $f(tu, tw)/t = u^2 w / (t^2 u^4 + w^2) \to u^2 / w$. Với $w = 0$, $f(tu, 0) = 0$. Ánh xạ $v \mapsto \partial_v f(0)$ không tuyến tính: $(1, 1)$ cho $1$, nhưng $(1, 0)$ và $(0, 1)$ cho $0$. Trên parabol $y = x^2$ với $x \ne 0$ ta có $f = x^4 / (2 x^4) = \frac12$, nên $f$ không liên tục tại $0$.
2. Gần $a = (1, 0)$, với $t$ nhỏ ta có $|1 + t v_1| > |t v_2|$ và $1 + t v_1 > 0$, nên $f(a + t v) = 1 + t v_1$, và thương bằng $v_1$. Ánh xạ $v \mapsto v_1$ là tuyến tính và bị chặn. Tại $a = (1, 1)$ và với $t$ nhỏ, $f(a + tv) = \max(1 + t v_1, 1 + t v_2)$. Nó bằng $1 + t \max(v_1, v_2)$ khi $t > 0$ và $1 + t \min(v_1, v_2)$ khi $t < 0$. Vậy $\partial_v f(1, 1)$ chỉ tồn tại khi $v_1 = v_2$, và $f$ không có đạo hàm Gâteaux tại $(1, 1)$.
:::

::: solution exr:bder-chain-examples
1. Ánh xạ là $\sin \circ F$ với $F(f) = \int_0^1 f^2$. Theo quy tắc dây chuyền và @ex:bder-square-integral, đạo hàm của nó là $h \mapsto 2 \cos\big( \int_0^1 f^2 \big) \int_0^1 f h$.
2. Ánh xạ là $s \mapsto s^2$ sau ánh xạ tuyến tính $f \mapsto \int_0^1 f$. Đạo hàm của nó là $h \mapsto 2 \big( \int_0^1 f \big) \big( \int_0^1 h \big)$.
3. Ánh xạ là tích phân sau $N(f) = e^f$. Theo @prop:bder-superposition, $DN(f) h = e^f h$, nên đạo hàm là $h \mapsto \int_0^1 e^{f(x)} h(x) \, dx$.
:::

::: solution exr:bder-square-inverse
1. $(A + H)^2 - A^2 - (AH + HA) = H^2$, và $\lVert H^2 \rVert \le \lVert H \rVert^2$. Đạo hàm bằng $2AH$ với các hướng $H$ giao hoán với $A$. Nó bằng $2AH$ với mọi $H$ khi $A$ giao hoán với mọi toán tử, chẳng hạn khi $A = cI$.
2. Quy nạp. Trường hợp $n = 1$ là $H \mapsto H$. Với $n \ge 2$ viết $A^n = A \cdot A^{n-1}$, và dùng quy tắc tích cho phép hợp thành: đạo hàm là $H A^{n-1} + A \sum_{k = 0}^{n - 2} A^k H A^{n - 2 - k}$, chính là tổng cần chứng minh.
3. Nếu $\operatorname{inv}$ khả vi, quy tắc tích áp dụng cho $A \operatorname{inv}(A) = I$ cho $H A^{-1} + A \, D\operatorname{inv}(A) H = 0$, nên $D\operatorname{inv}(A) H = -A^{-1} H A^{-1}$. Phép tính này giả thiết rằng đạo hàm tồn tại. Nó tìm ra ứng viên duy nhất, nhưng sự tồn tại cần cận phần dư của @prop:bder-inverse-operators.
:::

::: solution exr:bder-gateaux-discontinuous
1. Một đường thẳng qua gốc tọa độ là $x = 0$ hoặc $y = mx$. Đường thẳng $x = 0$ cắt parabol chỉ tại gốc tọa độ. Đường thẳng $y = m x$ cắt nó tại những điểm có $x^2 = m x$, tức tại $x = 0$ và $x = m$.
2. Cho $v \ne 0$. Theo phần 1, các điểm $t v$ với $f(t v) = 1$ ứng với nhiều nhất một giá trị $t_1 \ne 0$. Với $0 < |t| < |t_1|$, $f(tv) = 0$, nên $f(tv)/t \to 0$. Ánh xạ không là tuyến tính và bị chặn.
3. Các điểm $(1/n, 1/n^2)$ tiến tới gốc tọa độ, và tại đó $f = 1$, trong khi $f(0) = 0$.
:::

::: solution exr:bder-mean-value-bound
1. Cho $c = \cos(x + y)$ và $s = \sin(x - y)$. Khi đó $Df(x, y) h = \frac12 \big( c (h_1 + h_2), \, -s (h_1 - h_2) \big)$, và
$$ |Df(x, y) h|^2 = \tfrac14 \big( c^2 (h_1 + h_2)^2 + s^2 (h_1 - h_2)^2 \big) \le \tfrac14 \big( (h_1 + h_2)^2 + (h_1 - h_2)^2 \big) = \tfrac12 |h|^2 . $$
Vậy $\lVert Df \rVert \le 1/\sqrt2$. Mặt phẳng là lồi, nên @thm:bder-mean-value cho $|f(p) - f(q)| \le |p - q|/\sqrt2$.
2. Ta có $f(1) - f(0) = (1, 1)$ và $f'(\xi) = (2\xi, 3\xi^2)$. Tọa độ thứ nhất buộc $\xi = \frac12$, và khi đó $3\xi^2 = \frac34 \ne 1$. Bất đẳng thức đúng: $|(1, 1)| = \sqrt2 \le \max_{[0, 1]} |f'| = \sqrt{13}$.
3. Theo @eq:bder-mean-value với $T = I$, $\lVert f(x) - f(x') - (x - x') \rVert \le \frac12 \lVert x - x' \rVert$. Bất đẳng thức tam giác cho cả hai cận.
:::

::: solution exr:bder-superposition-l1
1. Nếu $N$ khả vi tại $0$, thì $DN(0) h = \partial_h N(0)$ theo @prop:bder-frechet-gateaux. Vì $|\sin s - s| \le |s|^3/6$, ta có $\lVert \sin(th)/t - h \rVert_1 \le t^2 \lVert h \rVert_\infty^3 / 6 \to 0$. Vậy $\partial_h N(0) = h$.
2. Hàm lều có đáy $2/n$ và chiều cao $\pi$, nên $\lVert h_n \rVert_1 = \pi/n$. Vì $s \ge \sin s$ với $s \ge 0$, hàm dưới dấu tích phân $|\sin h_n - h_n|$ bằng $h_n - \sin h_n$. Trên mỗi nửa của hàm lều, đổi biến $s = h_n(x)$, với $|dx| = ds/(n\pi)$:
$$ \lVert \sin \circ h_n - h_n \rVert_1 = \frac{2}{n\pi} \int_0^\pi (s - \sin s) \, ds = \frac{2}{n\pi} \Big( \frac{\pi^2}{2} - 2 \Big) = \frac{\pi^2 - 4}{n\pi} . $$
3. Phần dư của $N$ tại $0$ theo hướng $h_n$ là $\sin \circ h_n - h_n$. Tỉ số của nó với $\lVert h_n \rVert_1$ bằng $(\pi^2 - 4)/\pi^2 \approx 0.59$ với mọi $n$, trong khi $\lVert h_n \rVert_1 \to 0$. Vậy @eq:bder-frechet không thỏa mãn.
:::

::: solution exr:bder-strict-needed
1. $|f(x) - x| \le 2 x^2$, nên $(f(x) - f(0))/x \to 1$.
2. Với $x \ne 0$, $f'(x) = 1 + 4x \sin(1/x) - 2 \cos(1/x)$. Tại $x = 1/(2\pi n)$ giá trị này bằng $-1$, và tại $x = 1/(2\pi n + \pi)$ nó bằng $3$. Một hàm khả vi đơn ánh trên một khoảng là đơn điệu, nên đạo hàm của nó có một dấu. Mỗi khoảng quanh $0$ chứa các điểm của cả hai loại, nên $f$ không đơn ánh trên đó.
3. Nếu $f$ có đạo hàm ngặt $1$ tại $0$, thì $|f(x) - f(x') - (x - x')| \le \frac12 |x - x'|$ gần $0$, nên $|f(x) - f(x')| \ge \frac12 |x - x'|$, và $f$ sẽ đơn ánh gần $0$. Điều này mâu thuẫn với phần 2. Giả thiết không thỏa mãn là $C^1$: $f'$ không liên tục tại $0$, vì nó nhận các giá trị $-1$ và $3$ gần $0$ tùy ý.
:::

::: solution exr:bder-newton-compute
Chương trình `newtonbvp` cho các giá trị sau; một chương trình khác với cùng lưới cho cùng các chữ số.

1. Các bước là $0.1395$, $1.045 \cdot 10^{-3}$, $6.02 \cdot 10^{-8}$ và khoảng $10^{-16}$. Các tỉ số $\lVert s_{k+1} \rVert / \lVert s_k \rVert^2$ là $0.054$ và $0.055$. Tỉ số tiếp theo không có ý nghĩa, vì bước đã ở mức sai số làm tròn.
2. Các giá trị của $u(\tfrac12)$ là $0.1405449$ với $n = 49$, $0.1405406$ với $n = 99$ và $0.1405396$ với $n = 199$. Các sai số lớn nhất tại các điểm lưới là $5.69 \cdot 10^{-6}$, $1.42 \cdot 10^{-6}$ và $3.56 \cdot 10^{-7}$. Chia đôi $h$ thì sai số chia cho $4$, nên sai số có cấp $h^2$.
3. Trên lưới với $n = 99$, nghiệm trên có $u(\tfrac12) = 4.0914$ với $\lambda = 1$, $2.8954$ với $\lambda = 2$ và $1.9751$ với $\lambda = 3$. Với $\lambda = 1$, các điểm xuất phát $c x(1 - x)$ với $c \le 10$ dẫn tới nghiệm dưới, và các điểm với $12 \le c \le 26$ dẫn tới nghiệm trên. Với $c$ lớn hơn, phương pháp đôi khi thất bại, chẳng hạn tại $c = 28$. Với $\lambda = 3$ sự thay đổi xảy ra giữa $c = 4$ và $c = 6$. Khi $\lambda$ tăng, hai nghiệm tiến lại gần nhau, và các điểm xuất phát dẫn tới nghiệm trên dịch xuống.
4. Với $\lambda = 4$ các bước lặp không ổn định, và một số trong chúng trở nên lớn. Từ $u = 0$ phương pháp hội tụ với $\lambda = 3.513$, với $u(\tfrac12) = 1.164$, và thất bại với $\lambda = 3.514$. Hai nghiệm gặp nhau gần $\lambda = 3.5138$, nơi $DF$ không khả nghịch. Với phương trình vi phân, giá trị đó thu được bằng cách lấy nghiệm của $\frac{\theta}{4} \tanh \frac{\theta}{4} = 1$ thế vào $\lambda = \theta^2 / (2 \cosh^2(\theta/4))$, cho $\lambda = 3.5138$.
:::

::: solution exr:bder-lean
Bổ đề `IsBoundedBilinearMap.hasFDerivAt` cho đạo hàm, và `IsBoundedBilinearMap.deriv_apply` nói rằng `h.deriv p q = b (p.1, q.2) + b (q.1, p.2)`, chính là @eq:bder-bilinear.

```lean
import Mathlib

theorem bilinear_hasFDerivAt {𝕜 E F G : Type*} [NontriviallyNormedField 𝕜]
    [NormedAddCommGroup E] [NormedSpace 𝕜 E] [NormedAddCommGroup F] [NormedSpace 𝕜 F]
    [NormedAddCommGroup G] [NormedSpace 𝕜 G] {b : E × F → G}
    (h : IsBoundedBilinearMap 𝕜 b) (p : E × F) :
    HasFDerivAt b (h.deriv p) p :=
  h.hasFDerivAt p

example (p : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => q.1 * q.2)
      ((isBoundedBilinearMap_mul (𝕜 := ℝ) (A := ℝ)).deriv p) p :=
  bilinear_hasFDerivAt isBoundedBilinearMap_mul p
```
:::

::: solution exr:bder-global-inverse
1. Như ở Bước 2 của chứng minh @thm:bder-inverse-function, $\lVert D\varphi_y(x) \rVert = \lVert A^{-1}(A - Df(x)) \rVert \le \frac12$ với mọi $x$. Không gian $X$ là lồi, nên theo @thm:bder-mean-value, $\varphi_y$ là một ánh xạ co với hằng số $\frac12$.
2. Không gian $X$ là đầy đủ, nên theo @thm:cmap-banach mỗi $\varphi_y$ có đúng một điểm bất động, tức là $f(x) = y$ có đúng một nghiệm. Vậy $f$ là một song ánh. Bước 3 của chứng minh cho $\lVert x - x' \rVert \le 2\beta \lVert f(x) - f(x') \rVert$ với mọi $x, x'$, nên $g$ là Lipschitz với hằng số $2\beta$.
3. Bước 5 và Bước 6 của chứng minh áp dụng được tại mỗi điểm, vì $Df(x)$ khả nghịch với $\lVert Df(x)^{-1} \rVert \le 2\beta$ theo @prop:bder-inverse-operators.
4. Với $f(x) = 2x + \sin x$ lấy $A = 2$, khi đó $\beta = \frac12$ và $|f'(x) - 2| = |\cos x| \le 1 = 1/(2\beta)$. Vậy $f$ là một song ánh của $\mathbb{R}$. Với $F(u) = u' + \frac14 \sin u$ lấy $A u = u'$, với $\beta \le 2$ như trong @ex:bder-riccati. Theo @prop:bder-superposition, $DF(u) h - A h = \frac14 \cos(u) h$, và $\lVert \frac14 \cos(u) h \rVert_\infty \le \frac14 \lVert h \rVert_{C^1}$. Vậy $\lVert DF(u) - A \rVert \le \frac14 \le 1/(2\beta)$. Do đó $u' + \frac14 \sin u = c$, $u(0) = 0$ có đúng một nghiệm với mỗi $c \in C[0, 1]$.
:::

::: solution exr:bder-inverse-from-implicit
Cho $F(y, x) = f(x) - y$ trên tập mở $Y \times U$. Nó thuộc lớp $C^1$, $F(f(a), a) = 0$, và $D_2 F(f(a), a) = Df(a)$ khả nghịch. @thm:bder-implicit-function, với vai trò của $X$ và $Y$ đổi chỗ cho nhau, cho các tập mở $V_0 \ni f(a)$ và $W_0 \ni (f(a), a)$ và một ánh xạ $g \colon V_0 \to X$ thuộc lớp $C^1$ với $g(f(a)) = a$. Với $(y, x) \in W_0$, đẳng thức $f(x) = y$ đúng khi và chỉ khi $y \in V_0$ và $x = g(y)$.

Chọn các tập mở $V_1 \ni f(a)$ và $U_1 \ni a$ với $V_1 \times U_1 \subseteq W_0$. Cho $V_2 = V_1 \cap V_0 \cap g^{-1}(U_1)$ và $U_2 = U_1 \cap f^{-1}(V_2)$. Cả hai đều mở, vì $f$ và $g$ liên tục, và chúng chứa $f(a)$ và $a$. Với $y \in V_2$, cặp $(y, g(y))$ nằm trong $W_0$, nên $f(g(y)) = y$, và $g(y) \in U_2$. Với $x \in U_2$, cặp $(f(x), x)$ nằm trong $W_0$, nên $x = g(f(x))$. Do đó $f$ biến $U_2$ song ánh lên $V_2$, với nghịch đảo $g$. Ở đây $D_1 F = -I$ và $D_2 F = Df$, nên @eq:bder-implicit-derivative cho $Dg(y) = Df(g(y))^{-1}$.
:::

::: solution exr:bder-newton-schulz
1. Theo @eq:bder-inverse-derivative, $Df(B) S = -B^{-1} S B^{-1}$. Phương trình $Df(B) S = -f(B)$ trở thành $B^{-1} S B^{-1} = B^{-1} - A$, nên $S = B - BAB$ và $N(B) = B + S = 2B - BAB$.
2. $I - A(2 B_k - B_k A B_k) = I - 2 A B_k + (A B_k)^2 = (I - A B_k)^2$.
3. Cho $q = \lVert I - A B_0 \rVert < 1$. Theo phần 2, $\lVert I - A B_k \rVert \le q^{2^k}$. Khi đó $B_k - A^{-1} = -A^{-1}(I - A B_k)$ có chuẩn nhiều nhất là $\lVert A^{-1} \rVert q^{2^k} \to 0$. Mỗi bước chỉ dùng tích và tổng của các toán tử, và không dùng phép nghịch đảo nào.
:::

::: solution exr:bder-bratu-contraction
1. Cho $v = e^u$, là hàm liên tục. Hàm $K v$ thuộc lớp $C^2$ với $-(Kv)'' = v$ và các giá trị biên bằng không, như ta kiểm tra được bằng cách viết $Kv(x) = (1 - x) \int_0^x s v(s) \, ds + x \int_x^1 (1 - s) v(s) \, ds$ và lấy đạo hàm hai lần.
2. Với $u \in E$, $\lVert T u \rVert_\infty \le \frac18 \lVert e^u \rVert_\infty \le e^{0.15}/8 = 0.1452 \le 0.15$. Với $u, v \in E$, định lý giá trị trung bình cho $|e^{u(x)} - e^{v(x)}| \le e^{0.15} |u(x) - v(x)|$, nên $\lVert T u - T v \rVert_\infty \le \frac{e^{0.15}}{8} \lVert u - v \rVert_\infty$.
3. Tập $E$ đóng trong không gian Banach $C[0, 1]$, nên @thm:cmap-banach cho đúng một điểm bất động trong $E$. Nghiệm trên lưới với $u(\tfrac12) = 0.1405$ phù hợp với điều này, và nghiệm đúng có $u(\tfrac12) = 0.140539$.
4. Nhân $G$ không âm, và $e^u \ge 1$ khi $u \ge 0$. Vậy $u = K(e^u) \ge K(1) = x(1 - x)/2$.
:::

::: solution exr:bder-operator-exp
1. $\sum \lVert A^k \rVert / k! \le \sum \lVert A \rVert^k / k! = e^{\lVert A \rVert}$, và $L(X)$ đầy đủ (@thm:nsp-bounded-continuous), nên chuỗi hội tụ theo @thm:nsp-absolute-series.
2. Lũy thừa $(A + H)^k$ là tổng của $2^k$ tích gồm $k$ thừa số, mỗi thừa số là $A$ hoặc $H$. Các tích không có $H$ cho $A^k$, các tích có một $H$ cho $P_k(A) H$, và các tích còn lại có chuẩn nhiều nhất bằng số hạng tương ứng của $(a + t)^k$. Lấy tổng theo $k$ với các trọng số $1/k!$ cho một phần dư có chuẩn nhiều nhất là $e^{a + t} - e^a - t e^a$, là $o(t)$. Chuỗi $\sum P_k(A)/k!$ hội tụ trong $L(L(X))$, vì $\lVert P_k(A) \rVert \le k a^{k - 1}$.
3. Mỗi số hạng $A^j H A^m - B^j H B^m$ với $j + m = k - 1$ là một tổng rút gọn gồm $j + m$ số hạng, mỗi số hạng có một thừa số $A - B$, nên chuẩn của nó nhiều nhất là $(k - 1) R^{k - 2} \lVert A - B \rVert \lVert H \rVert$. Có $k$ số hạng như vậy. Khi đó $\lVert D\exp(A) - D\exp(B) \rVert \le \sum_k \frac{k(k - 1)}{k!} R^{k - 2} \lVert A - B \rVert = e^R \lVert A - B \rVert$.
4. Theo phần 2, $D\exp(0) = P_1(0) = I$, là khả nghịch. Áp dụng @thm:bder-inverse-function tại $0$.
5. Nếu $AH = HA$, thì $P_k(A) H = k A^{k - 1} H$, và $\sum_{k \ge 1} k A^{k - 1} H / k! = \exp(A) H$. Cho $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $H = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Vì $A^2 = 0$, chỉ $P_1$, $P_2$ và $P_3$ đóng góp, và $D\exp(A) H = H + \frac12 (AH + HA) + \frac16 AHA$. Ở đây $AH + HA = I$ và $AHA = A$, nên
$$ D\exp(A) H = \begin{pmatrix} \frac12 & \frac16 \\ 1 & \frac12 \end{pmatrix} \ne \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix} = (I + A) H = \exp(A) H . $$
:::

::: solution exr:bder-lyusternik-graves
1. Một $r$ như vậy tồn tại vì $Df$ liên tục tại $a$. Chú ý rằng $\lVert R \rVert > 0$.
2. Theo định nghĩa của phép lặp, $Df(a)(x_{k+1} - x_k) = Df(a) R (y - f(x_k)) = y - f(x_k)$. Vậy
$$ y - f(x_{k+1}) = y - f(x_k) - (f(x_{k+1}) - f(x_k)) = -\big( f(x_{k+1}) - f(x_k) - Df(a)(x_{k+1} - x_k) \big) . $$
Nếu $x_k$ và $x_{k+1}$ nằm trong $\bar B(a, r)$, thì @eq:bder-mean-value với $T = Df(a)$ cho $\lVert y - f(x_{k+1}) \rVert \le \frac{1}{2 \lVert R \rVert} \lVert x_{k+1} - x_k \rVert \le \frac12 \lVert y - f(x_k) \rVert$.
3. Cho $d = \lVert y - f(a) \rVert$. Bằng quy nạp, $\lVert y - f(x_k) \rVert \le 2^{-k} d$ và $\lVert x_{k+1} - x_k \rVert \le \lVert R \rVert 2^{-k} d$. Vậy $\lVert x_k - a \rVert \le 2 \lVert R \rVert d < r$, và mọi $x_k$ nằm trong hình cầu, điều này biện minh cho phép quy nạp. Dãy là dãy Cauchy, giới hạn $x$ của nó nằm trong $\bar B(a, r)$, và $f(x) = \lim f(x_k) = y$ theo tính liên tục.
4. $Df(0) h = -h_3$, với nghịch đảo phải $R s = (0, 0, -s)$. Vậy ảnh của mỗi hình cầu quanh $0$ chứa một khoảng quanh $0$, như $f(0, 0, -s) = s$ cũng cho thấy. Ánh xạ không đơn ánh gần $0$: $f$ bằng $0$ trên toàn bộ mặt $x_3 = x_1^2 + x_2^2$.
:::

::: solution exr:bder-kantorovich
1. Ở đây $q'(t) = \gamma t - 1 < 0$ với $t < 1/\gamma$, $q(0) = \eta \ge 0$, và $t^* \le 1/\gamma$. Cho $0 \le t_k \le t^*$, với $t_k < 1/\gamma$. Khi đó $q(t_k) \ge 0$, nên $t_{k+1} \ge t_k$. Theo tính lồi, $0 = q(t^*) \ge q(t_k) + q'(t_k)(t^* - t_k)$, và chia cho $q'(t_k) < 0$ cho $t_{k+1} \le t^*$. Vậy $(t_k)$ tăng và bị chặn bởi $t^*$. Giới hạn $s$ của nó thỏa mãn $q(s) = 0$ theo tính liên tục và $s \le t^*$, nên $s = t^*$. (Với $h = \frac12$, cận $t_k < 1/\gamma$ đúng vì $t_k < t^*$, theo phần 4.)
2. Với $k = 0$ cả hai cận đều đúng, vì $\lVert x_1 - x_0 \rVert = \eta = t_1$. Giả sử chúng đúng tới $k$. Khi đó $\lVert x_{k+1} - x_0 \rVert \le t_{k+1} < t^*$ và $\lVert Df(x_{k+1}) - Df(x_0) \rVert \le L t_{k+1}$, nên theo @prop:bder-inverse-operators, $\lVert Df(x_{k+1})^{-1} \rVert \le \beta/(1 - \gamma t_{k+1})$. Vì $f(x_k) + Df(x_k)(x_{k+1} - x_k) = 0$, cận giá trị trung bình mạnh hơn cho $\lVert f(x_{k+1}) \rVert \le \frac12 L (t_{k+1} - t_k)^2$. Với đa thức bậc hai $q$, cùng bước Taylor đó là chính xác: $q(t_{k+1}) = \frac12 \gamma (t_{k+1} - t_k)^2$. Vậy
$$ \lVert x_{k+2} - x_{k+1} \rVert \le \frac{\beta}{1 - \gamma t_{k+1}} \cdot \frac{L}{2} (t_{k+1} - t_k)^2 = \frac{q(t_{k+1})}{-q'(t_{k+1})} = t_{k+2} - t_{k+1} . $$
Để có cận giá trị trung bình mạnh hơn, áp dụng lập luận của @lem:bder-mean-value-curve cho tập các $t$ với $\lVert \varphi(s) - \varphi(0) \rVert \le \psi(s) - \psi(0) + \varepsilon s + \varepsilon$ với $s \le t$, trong đó $\varphi(t) = f(x + t d) - t Df(x) d$ và $\psi(t) = \frac12 L t^2 \lVert d \rVert^2$.
3. Cận $\lVert x_{k+1} - x_k \rVert \le t_{k+1} - t_k$ làm cho $(x_k)$ là một dãy Cauchy, vì $(t_k)$ hội tụ. Giới hạn $p$ của nó thỏa mãn $\lVert p - x_0 \rVert \le t^*$, và $\lVert f(x_{k+1}) \rVert \le \frac12 L (t_{k+1} - t_k)^2 \to 0$ cho $f(p) = 0$.
4. Với $h = \frac12$, $q(t) = \frac{\gamma}{2} (t - 1/\gamma)^2$, với nghiệm kép $t^* = 1/\gamma$. Bước Newton cho một bình phương là $t_{k+1} - t^* = \frac12 (t_k - t^*)$, nên $t^* - t_k = 2^{-k} t^*$.
:::
