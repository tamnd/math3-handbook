---
title: "Lời giải"
source: content/C4-optimization/12-nonconvex/solutions.md
source_hash: "3322867e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ncvx-stationary
Ở đây $f'(x) = 1/(1 + x^2)$ và $f''(x) = -2x/(1 + x^2)^2$. Đạo hàm của $2x/(1 + x^2)^2$ là $2(1 - 3x^2)/(1 + x^2)^3$, nên $\lvert f'' \rvert$ lớn nhất tại $x = \pm 1/\sqrt3$, với giá trị $(2/\sqrt3)(\frac34)^2 = 3\sqrt3/8 \approx 0.650$. Vậy $L = 3\sqrt3/8$, và $t = 1 < 2/L \approx 3.08$. Các bước là $x_{k+1} = x_k - 1/(1 + x_k^2) < x_k$, nên các điểm lặp giảm: $0$, $-1$, $-1.5$, $-1.808$, $-2.042$, và cứ thế. Một dãy giảm và bị chặn dưới thì hội tụ, và giới hạn của nó sẽ là một điểm tới hạn theo @prop:ncvx-limit-points. Không có điểm tới hạn nào, nên $x_k \to -\infty$ và không có điểm giới hạn. Với $f(x_0) - f_{\inf} = \pi/2$ và $t(1 - Lt/2) = 1 - 3\sqrt3/16 \approx 0.675$, @eq:ncvx-gd-stationary cho $\min_{j < k} f'(x_j)^2 \le 2.33/k$, nên có một $\lvert f'(x_j) \rvert \le 1.53/\sqrt{k}$. Gradient quả thực trở nên nhỏ, trong khi các điểm lặp chạy ra xa.
:::

::: answer chk:ncvx-pl
Các điểm cực tiểu là các điểm của đường thẳng $x_1 + x_2 = 2$, nơi $f = 0$. Ma trận Hesse có các hàng $(1, 1)$ và $(1, 1)$, với các trị riêng $2$ và $0$, và $f$ là hằng dọc theo hướng $(1, -1)$, nên $f$ không lồi mạnh. Ở đây $f(x) = \frac12 \lVert Ax - b \rVert^2$ với $A = (1 \;\; 1)$ và $b = 2$. Giá trị kỳ dị duy nhất là $\sigma_1 = \sqrt2$, nên $L = \mu = 2$ theo @prop:ncvx-least-squares-pl. Gradient tại $(3, 0)$ là $(x_1 + x_2 - 2)(1, 1) = (1, 1)$, và bước $\frac12$ cho $x_1 = (2.5, -0.5)$, nằm trên đường thẳng. Điểm của đường thẳng gần $(3, 0)$ nhất là $(3, 0) - \frac{3 + 0 - 2}{2} (1, 1) = (2.5, -0.5)$, cũng chính là điểm đó. Hệ số $1 - \mu/L$ bằng $0$, nên chỉ một bước là đạt tới cực tiểu.
:::

::: answer chk:ncvx-saddles
Gradient là $(2x, 3y^2)$ và ma trận Hesse là $\operatorname{diag}(2, 6y)$. Tại $0$ gradient triệt tiêu và ma trận Hesse $\operatorname{diag}(2, 0)$ nửa xác định dương, nên $0$ là điểm dừng bậc hai. Vì $f(0, y) = y^3 < 0$ với $y < 0$, nó không phải điểm cực tiểu địa phương. Trên dải, các trị riêng của ma trận Hesse nằm trong $[-1, 2]$, nên $L = 2$ và $t = \frac14 < 1/L$. Một bước biến $(x, y)$ thành $(\frac12 x, y - \frac34 y^2)$. Với $0 < y \le \frac16$, $y^+ = y(1 - \frac34 y)$ nằm trong $(0, y)$, nên $y_k$ giảm về điểm bất động duy nhất $0$, và các điểm lặp hội tụ về $0$. Vậy mọi điểm xuất phát với $0 \le y_0 \le \frac16$ đều hội tụ về $0$, một tập có diện tích dương. (Một điểm xuất phát với $y_0 < 0$ có $y^+ < y$, và các điểm lặp rời khỏi dải về phía dưới.) Giả thiết không được thỏa mãn là $\lambda_{\min}(\nabla^2 f(0)) < 0$. Trị riêng nhỏ nhất bằng $0$, nên $0$ không phải một yên ngựa ngặt, và @thm:ncvx-saddle-measure-zero không áp dụng được.
:::

::: answer chk:ncvx-escape
Ánh xạ là $g(x, y) = (x - \frac18 x, y - \frac18 (y^3 - y))$, với $Dg = I - \frac18 \nabla^2 f = \operatorname{diag}(\frac78, 1 - \frac18 (3y^2 - 1))$. Tại điểm yên ngựa $Dg = \operatorname{diag}(\frac78, \frac98)$, với một trị riêng lớn hơn $1$. Tại $(0, 1)$, $Dg = \operatorname{diag}(\frac78, \frac34)$, với cả hai trị riêng nằm trong $(0, 1)$, nên điểm cực tiểu hút các điểm lặp. Phương pháp Newton từ $(1, 0.1)$ cho $x = 0$ sau một bước và $y^+ = 2y^3/(3y^2 - 1)$: đầu tiên $y_1 = 0.002/(-0.97) = -0.0020618557$, sau đó $y_2 = 1.7531 \times 10^{-8}$. Các điểm lặp lao nhanh về điểm yên ngựa, sai số được lũy thừa ba sau mỗi bước. Phương pháp cải biên lấy $y^+ = y + (y - y^3)/(1 - 3y^2)$: đầu tiên $y_1 = 0.1 + 0.099/0.97 = 0.2020618557$, sau đó $y_2 = 0.4229268106$. Nó đi ra xa điểm yên ngựa, về phía điểm cực tiểu $(0, 1)$.
:::

::: answer chk:ncvx-hard
Ma trận thứ nhất cho $x^{\mathsf T} D x = (x_1 - x_2)^2 \ge 0$ với mọi $x$, nên nó nửa xác định dương và đồng dương. Ma trận thứ hai cho $x_1^2 - 6x_1x_2 + x_2^2$, bằng $-4$ tại $x = (1, 1)$, nên nó không đồng dương. Với thuật toán Piyavskii, $f(0) = f(1) = \frac12$, và răng cưa sau hai lần tính giá trị là $\ell_2(x) = \max(\frac12 - 2x, \frac12 - 2(1 - x))$. Theo @eq:ncvx-sawtooth-min điểm thấp nhất của nó là $x = \frac12$, với $\ell_2 = \frac12 - 1 = -\frac12$. Điểm thứ ba là $\frac12$, tại đó $f = 0$. Bây giờ cả hai khoảng có giá trị nhỏ nhất $\frac14 - \frac12 = -\frac14$ theo @eq:ncvx-sawtooth-min, và hiệu $0 - (-\frac14)$ lớn hơn $\varepsilon$ với mọi $\varepsilon$ nhỏ. Phương pháp tiếp tục chạy, dù nó đã tìm được điểm cực tiểu: với $L = 2$, gấp đôi độ dốc của $f$, các hình nón nằm hẳn dưới đồ thị.
:::

::: answer chk:ncvx-benign
Các trị riêng $3$, $2$ và $1$ phân biệt, nên theo @thm:ncvx-rayleigh-landscape các điểm tới hạn là $\pm e_1$, $\pm e_2$ và $\pm e_3$, với $R = 3$, $2$ và $1$. Dọc theo đường tròn lớn $\cos \theta \, e_2 + \sin \theta \, e_1$, $R = 2 + \sin^2 \theta$, với đạo hàm bậc hai bằng $2$ tại $0$. Theo hướng về $e_3$, $R = 2 - \sin^2 \theta$, với đạo hàm bậc hai bằng $-2$. Vậy $e_2$ là một điểm yên ngựa: $R$ tăng khi đi về phía $e_1$ và giảm khi đi về phía $e_3$. Một bước của phương pháp lũy thừa cho $Ax_0 = (3, 2, 1)/\sqrt3$, và sau khi chuẩn hóa $x_1 = (3, 2, 1)/\sqrt{14}$. Tỉ số giữa phần theo $e_2$ và phần theo $e_1$ đi từ $1$ xuống $\frac23$: hệ số là $\lambda_2/\lambda_1 = \frac23$.
:::

## Bài tập

::: solution exr:ncvx-quartic-critical
Ở đây $f'(x) = 4x^3 - 4x = 4x(x^2 - 1)$, với các không điểm $0$ và $\pm 1$, và $f''(x) = 12x^2 - 4$. Tại $0$, $f = 0$ và $f'' = -4$, một cực đại địa phương. Tại $\pm 1$, $f = -1$ và $f'' = 8$. Vì $f(x) = (x^2 - 1)^2 - 1 \ge -1$, các điểm $\pm 1$ là các điểm cực tiểu toàn cục. Với $g$, $g'(x) = 12x^3 - 12x^2 = 12x^2(x - 1)$, với các không điểm $0$ và $1$, và $g''(x) = 36x^2 - 24x$. Tại $1$, $g = -1$ và $g'' = 12$. Dấu của $g'$ là âm với $x < 1$ và $x \ne 0$, và dương với $x > 1$, nên $g$ giảm trên $(-\infty, 1]$ và tăng trên $[1, \infty)$, và $1$ là điểm cực tiểu toàn cục. Tại $0$, $g'' = 0$, và $g$ giảm khi đi qua $0$: $g(x) = x^3(3x - 4)$ dương với $x < 0$ nhỏ và âm với $x > 0$ nhỏ. Vậy $0$ là một điểm dừng bậc hai mà không phải cực tiểu cũng không phải cực đại.
:::

::: solution exr:ncvx-saddle-critical
1. Gradient $(x, y^3 - y)$ triệt tiêu tại $(0, 0)$ và $(0, \pm 1)$. Ma trận Hesse $\operatorname{diag}(1, 3y^2 - 1)$ bằng $\operatorname{diag}(1, -1)$ tại gốc tọa độ và bằng $\operatorname{diag}(1, 2)$ tại $(0, \pm 1)$. Vì $f = \frac12 x^2 + \frac14 (y^2 - 1)^2 - \frac14$, ta có $f \ge -\frac14$, với dấu bằng tại $(0, \pm 1)$.
2. Ma trận Hesse không nửa xác định dương ở những nơi $3y^2 - 1 < 0$, tức là trên dải $\lvert y \rvert < 1/\sqrt3$.
3. Trung điểm của $(0, 1)$ và $(0, -1)$ là gốc tọa độ, với $f = 0$. Nếu $f$ lồi thì $f(0) \le \frac12 (-\frac14) + \frac12 (-\frac14) = -\frac14$. Vậy $f$ không lồi, và tập các điểm cực tiểu của nó, gồm hai điểm, cũng không lồi.
:::

::: solution exr:ncvx-pl-not-convex
1. $f''(x) = 2 + 6 \cos 2x < 0$ khi và chỉ khi $\cos 2x < -\frac13$. Với $\alpha = \arccos(-\frac13) \approx 1.9106$, điều này có nghĩa là $2x \in (\alpha, 2\pi - \alpha)$, sai khác các bội của $2\pi$. Vậy $f'' < 0$ trên các khoảng $(0.9553 + k\pi, 2.1863 + k\pi)$, $k \in \mathbb{Z}$, mỗi khoảng bao quanh một điểm $\pi/2 + k\pi$.
2. Với $x \ne 0$, $f(x) \ge x^2 > 0 = f(0)$.
3. Nếu $\nabla f(x) = 0$, bất đẳng thức PL cho $0 \ge \mu (f(x) - f_{\inf})$, nên $f(x) = f_{\inf}$. Hàm $x^4 - 2x^2$ có điểm tới hạn $0$ với giá trị $0$, trong khi cận dưới đúng của nó là $-1$. Vậy nó không thỏa mãn bất đẳng thức PL với bất kỳ $\mu > 0$ nào.
:::

::: solution exr:ncvx-strongly-convex-pl
Cố định $x$ và đặt $g = \nabla f(x)$. Vế phải của @eq:cvxf-strong-lower, $q(y) = f(x) + \langle g, y - x \rangle + \frac{\mu}{2} \lVert y - x \rVert^2$, có gradient $g + \mu (y - x)$, triệt tiêu tại $y = x - g/\mu$. Tại đó $q = f(x) - \lVert g \rVert^2/\mu + \lVert g \rVert^2/(2\mu) = f(x) - \lVert g \rVert^2/(2\mu)$. Vậy $f(y) \ge q(y) \ge f(x) - \lVert g \rVert^2/(2\mu)$ với mọi $y$, và lấy infimum theo $y$ ta được $f_{\inf} \ge f(x) - \lVert g \rVert^2/(2\mu)$, chính là @eq:ncvx-pl. Với cận cho $\mu$, @eq:cvxf-sufficient-decrease cho $f_{\inf} \le f(x - \nabla f(x)/L) \le f(x) - \lVert \nabla f(x) \rVert^2/(2L)$. Kết hợp với bất đẳng thức PL,
$$ \frac{1}{2L} \lVert \nabla f(x) \rVert^2 \le f(x) - f_{\inf} \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 . $$
Một hàm không là hằng có một điểm với $\nabla f(x) \ne 0$, và tại điểm đó $\mu \le L$. Hai ví dụ không lồi mạnh: $x^2 + 3 \sin^2 x$, hàm này không lồi (@prop:ncvx-pl-example), và $\frac12 (x_1 + x_2 - 2)^2$, hàm này phẳng dọc theo đường thẳng gồm các điểm cực tiểu của nó (@prop:ncvx-least-squares-pl).
:::

::: solution exr:ncvx-pl-example
Vì $\lvert \sin x \rvert \le \lvert x \rvert$, ta có $f(x) \le x^2 + 3x^2 = 4x^2$. Đạo hàm $f'(x) = 2x + 3 \sin 2x$ là hàm lẻ, nên có thể giả sử $x \ge 0$.

1. Với $0 \le x \le \pi/2$, $\sin 2x \ge 0$, nên $f'(x) \ge 2x \ge x/2$.
2. Với $\pi/2 \le x \le 2$, đặt $u = 2x - \pi \in [0, 4 - \pi]$. Khi đó $\sin 2x = -\sin u \ge -u$, nên $f'(x) \ge 2x - 3(2x - \pi) = 3\pi - 4x$. Và $3\pi - 4x \ge x/2$ đúng với $x \le 2\pi/3 \approx 2.094$, nên đúng trên cả khoảng này.
3. Với $x \ge 2$, $f'(x) \ge 2x - 3 \ge x/2$, vì $\frac32 x \ge 3$.

Vậy $\frac12 f'(x)^2 \ge \frac12 (x/2)^2 = x^2/8 \ge f(x)/32$, và $f_{\inf} = f(0) = 0$. Đây là bất đẳng thức PL với $\mu = \frac{1}{32}$.
:::

::: solution exr:ncvx-rayleigh-critical
1. Đạo hàm của $R$ theo một vectơ tiếp tuyến $d$ là $\langle 2Ax, d \rangle$, và các vectơ tiếp tuyến tại $x$ là mọi $d$ với $\langle d, x \rangle = 0$. Đạo hàm triệt tiêu với mọi vectơ tiếp tuyến khi và chỉ khi $2Ax$ trực giao với mặt phẳng $x^\perp$, tức là khi $Ax = \lambda x$ với một số $\lambda$ nào đó. Khi đó $R(x) = x^{\mathsf T} A x = \lambda x^{\mathsf T} x = \lambda$. Ràng buộc $h(x) = x^{\mathsf T} x - 1 = 0$ có gradient $2x \ne 0$, nên @thm:kkt-licq áp dụng được tại một điểm cực tiểu và cho $2Ax + \nu \cdot 2x = 0$ với một nhân tử $\nu$. Đây là cùng điều kiện đó với $\lambda = -\nu$. Điều kiện trong bài bao quát mọi điểm tới hạn, không chỉ các điểm cực tiểu.
2. $R = 2\cos^2 \theta + 2 \sin \theta \cos \theta + 2 \sin^2 \theta = 2 + \sin 2\theta$. Đạo hàm $2\cos 2\theta$ của nó triệt tiêu tại $\theta = \pi/4 + k\pi/2$. Tại $\theta = \pi/4$ và $5\pi/4$, $R = 3$, là các điểm cực đại, nằm tại $\pm (1, 1)/\sqrt2$. Tại $\theta = 3\pi/4$ và $7\pi/4$, $R = 1$, là các điểm cực tiểu, nằm tại $\pm (1, -1)/\sqrt2$. Đây là các vectơ riêng đơn vị: $A(1, 1) = 3(1, 1)$ và $A(1, -1) = (1, -1)$. Trong hai biến không có chỗ cho một điểm yên ngựa.
:::

::: solution exr:ncvx-factorization
1. $\nabla f = 2(uv - 1)(v, u)$. Gradient triệt tiêu khi $uv = 1$, hoặc khi $u = v = 0$. Các điểm của hypebol có $f = 0$ và là các điểm cực tiểu toàn cục. Tại gốc tọa độ $f = 1$, trong khi $f(s, s) = (s^2 - 1)^2 < 1$ với $s \ne 0$ nhỏ, nên gốc tọa độ không phải điểm cực tiểu địa phương. Vậy mọi điểm cực tiểu địa phương đều là toàn cục.
2. Các đạo hàm bậc hai là $f_{uu} = 2v^2$, $f_{vv} = 2u^2$ và $f_{uv} = 4uv - 2$. Trên $uv = 1$ ma trận Hesse có các hàng $(2v^2, 2)$ và $(2, 2u^2)$, tức là $2 (v, u)(v, u)^{\mathsf T}$, có hạng $1$. Nó suy biến vì $f$ là hằng dọc theo hypebol: đường cong $(u e^s, v e^{-s})$ có tiếp tuyến $(u, -v)$, và ma trận Hesse biến vectơ này thành $2(v, u)(vu - uv) = 0$. Tại gốc tọa độ ma trận Hesse có các hàng $(0, -2)$ và $(-2, 0)$, như trong bài.
3. Tại $(s, -s)$, $uv - 1 = -(s^2 + 1)$ và $\nabla f = 2(s^2 + 1)(s, -s)$. Vậy bước cho $(s, -s)(1 - 2t(1 + s^2))$, vẫn nằm trên đường thẳng, với $s^+ = s (1 - 2t(1 + s^2))$. Nếu $0 < t < 1/(1 + s_0^2)$, hệ số nằm trong $(-1, 1)$ tại $s_0$. Khi đó $\lvert s_1 \rvert \le \lvert s_0 \rvert$, điều kiện lại đúng tại $s_1$, và độ lớn của hệ số luôn không vượt quá $c = \max(\lvert 1 - 2t(1 + s_0^2) \rvert, \lvert 1 - 2t \rvert) < 1$. Vậy $s_k \to 0$ theo cấp số nhân. Nếu $s_0 \ne 0$ và $t = 1/(1 + s_0^2)$, hệ số bằng $-1$, và các điểm lặp luân phiên giữa $(s_0, -s_0)$ và $(-s_0, s_0)$. Nếu $s_0 \ne 0$ và $t > 1/(1 + s_0^2)$, hệ số nhỏ hơn $-1$, $\lvert s \rvert$ tăng, hệ số càng rời xa $0$, và các điểm lặp phân kỳ. Nếu $s_0 = 0$, các điểm lặp ở nguyên tại gốc tọa độ với mọi $t$.
4. $(cu)(v/c) = uv$. Với $r = 1$ ma trận $G$ là số $c$, và $V G^{-\mathsf T} = v/c$.
:::

::: solution exr:ncvx-piyavskii-hand
1. $f(0) = 0.3$ và $f(1) = 0.7$. Theo @eq:ncvx-sawtooth-min khoảng $[0, 1]$ có điểm thấp nhất $0.5 + (0.3 - 0.7)/2 = 0.3$ và giá trị $0.5 - 0.5 = 0$. Giá trị tốt nhất $0.3$ cao hơn $0$ quá $\varepsilon$, nên phương pháp tính $f(0.3) = 0$. Bây giờ các khoảng $[0, 0.3]$ và $[0.3, 1]$ có các giá trị $0.15 - 0.15 = 0$ và $0.35 - 0.35 = 0$. Giá trị tốt nhất là $0$, nên phương pháp dừng sau ba lần tính giá trị với điểm cực tiểu chính xác (`TestPiyavskiiAbs`). Với $L$ bằng độ dốc của $f$, các hình nón khớp với đồ thị.
2. Với $L = 2$, khoảng đầu tiên cho $0.5 + (0.3 - 0.7)/4 = 0.4$ ở mức $0.5 - 1 = -0.5$, và $f(0.4) = 0.1$. Các khoảng $[0, 0.4]$ và $[0.4, 1]$ có các giá trị $0.2 - 0.4 = -0.2$ và $0.4 - 0.6 = -0.2$. Khoảng bên trái cho $0.2 + (0.3 - 0.1)/4 = 0.25$, với $f(0.25) = 0.05$. Sau bốn lần tính giá trị tại $0$, $1$, $0.4$ và $0.25$, giá trị tốt nhất là $0.05$ tại $0.25$. Các khoảng $[0, 0.25]$ và $[0.25, 0.4]$ có các giá trị $0.175 - 0.25 = -0.075$ và $0.075 - 0.15 = -0.075$, còn $[0.4, 1]$ vẫn có $-0.2$. Vậy giá trị nhỏ nhất của răng cưa là $-0.2$, và điểm tiếp theo là $0.7 + (0.1 - 0.7)/4 = 0.55$.
:::

::: solution exr:ncvx-branch-bound-hand
Bài toán nới lỏng ở gốc có các đỉnh $(0, 0)$, $(3, 0)$, $(\frac94, \frac94)$ và $(0, \frac92)$, với các giá trị $0$, $9$, $\frac{45}{4}$ và $9$. Vậy nó có nghiệm $(\frac94, \frac94)$ với giá trị $\frac{45}{4}$, và phương pháp phân nhánh theo $x_1$. Cây có bảy nút:

1. $x_1 \le 2$: nghiệm $(2, \frac52)$ với giá trị $11$; phân nhánh theo $x_2$.
2. $x_1 \le 2$, $x_2 \le 2$: điểm nguyên $(2, 2)$ với giá trị $10$, nên $v^* = 10$.
3. $x_1 \le 2$, $x_2 \ge 3$: nghiệm $(\frac32, 3)$ với giá trị $\frac{21}{2} > 10$; phân nhánh theo $x_1$.
4. $x_1 \le 1$, $x_2 \ge 3$: nghiệm $(1, \frac72)$ với giá trị $10 \le v^*$; bị loại bởi cận.
5. $x_1 \ge 2$, $x_1 \le 2$, $x_2 \ge 3$: khi đó $2x_1 + 2x_2 \ge 10 > 9$, vô nghiệm.
6. $x_1 \ge 3$: điểm chấp nhận được duy nhất là $(3, 0)$, với giá trị $9 \le v^*$; bị loại bởi cận.

Trên cạnh $2x_1 + 2x_2 = 9$ hàm mục tiêu bằng $9 + x_1$, điều này giải thích nghiệm của các nút 3 và 4. Nghiệm tối ưu là $(2, 2)$ với giá trị $10$. Ở đây nghiệm làm tròn $(2, 2)$ của bài toán nới lỏng ở gốc chính là nghiệm tối ưu, khác với @eq:ncvx-integer-program, nhưng chỉ có cây mới chứng minh được điều đó. Hàm `BranchBound` cho cùng bảy nút này.
:::

::: solution exr:ncvx-gd-stationary-proof
Đặt $c = t(1 - Lt/2)$, số này dương với $0 < t < 2/L$. Theo @eq:gdes-one-step tại $x_j$, $f(x_{j+1}) \le f(x_j) - c \lVert \nabla f(x_j) \rVert^2$. Cộng các bất đẳng thức này với $j = 0, \dots, k - 1$. Các giá trị triệt tiêu lẫn nhau theo kiểu ống lồng:
$$ c \sum_{j < k} \lVert \nabla f(x_j) \rVert^2 \le f(x_0) - f(x_k) \le f(x_0) - f_{\inf} . $$
Số nhỏ nhất trong $k$ số hạng không vượt quá trung bình của chúng, điều này cho @eq:ncvx-gd-stationary. Với $t = 1/L$, $c = 1/(2L)$. Nếu $\lVert \nabla f(x_j) \rVert > \varepsilon$ với mọi $j < k$, tổng lớn hơn $k \varepsilon^2$, nên $k < 2L(f(x_0) - f_{\inf})/\varepsilon^2$. Lấy $k$ là số nguyên nhỏ nhất lớn hơn cận này. Khi đó có một $j < k$, do đó có một $j \le 2L(f(x_0) - f_{\inf})/\varepsilon^2$, thỏa mãn $\lVert \nabla f(x_j) \rVert \le \varepsilon$. Các tổng riêng của $\sum_j \lVert \nabla f(x_j) \rVert^2$ bị chặn bởi $(f(x_0) - f_{\inf})/c$ với mọi $k$, nên chuỗi hội tụ, và các số hạng của nó dần tới $0$.
:::

::: solution exr:ncvx-pl-linear-proof
Đặt $\Delta_k = f(x_k) - f_{\inf}$. Theo @eq:cvxf-sufficient-decrease và bất đẳng thức PL,
$$ \Delta_{k+1} \le \Delta_k - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2 \le \Delta_k - \frac{\mu}{L} \Delta_k . $$
Theo @exr:ncvx-strongly-convex-pl, $\mu \le L$, nên $1 - \mu/L = q^2 \in [0, 1)$, và $\Delta_k \le q^{2k} \Delta_0$. Đây là @eq:ncvx-pl-linear. Tiếp theo, $f_{\inf} \le f(x_{k+1}) \le f(x_k) - \lVert \nabla f(x_k) \rVert^2/(2L)$ cho $\lVert \nabla f(x_k) \rVert^2 \le 2L \Delta_k$. Vậy bước có độ dài
$$ \lVert x_{k+1} - x_k \rVert = \frac{\lVert \nabla f(x_k) \rVert}{L} \le \sqrt{\frac{2 \Delta_k}{L}} \le \sqrt{\frac{2 \Delta_0}{L}} \, q^k . $$
Với $m > k$ bất đẳng thức tam giác cho $\lVert x_m - x_k \rVert \le \sqrt{2\Delta_0/L} \sum_{j \ge k} q^j = C q^k$ với $C = \sqrt{2\Delta_0/L}/(1 - q)$. Vậy $(x_k)$ là một dãy Cauchy, có giới hạn $\bar x$. Vì $f$ liên tục, $f(\bar x) = \lim f(x_k) = f_{\inf}$, nên $\bar x$ là một điểm cực tiểu toàn cục. Cho $m \to \infty$: $\lVert x_k - \bar x \rVert \le C q^k$.
:::

::: solution exr:ncvx-rayleigh-landscape-proof
1. Theo @exr:ncvx-rayleigh-critical, các điểm tới hạn là các vectơ riêng đơn vị. Các trị riêng phân biệt, nên mỗi không gian riêng là một đường thẳng $\mathbb{R} v_i$, cắt mặt cầu tại $\pm v_i$. Ta được $2n$ điểm.
2. Theo @thm:rayleigh, $\lambda_n \le R(x) \le \lambda_1$ trên mặt cầu, với dấu bằng tại $v_n$ và $v_1$. Vì $R(-x) = R(x)$, các điểm $-v_1$ và $-v_n$ cũng đạt các cận này. Không điểm nào khác đạt chúng: một điểm cực đại là điểm tới hạn, nên nó là một $\pm v_i$ nào đó, với $R = \lambda_i < \lambda_1$ khi $i > 1$.
3. Cho $u$ là một vectơ đơn vị trực giao với $v_i$. Khi đó $\lVert \gamma(\theta) \rVert^2 = \cos^2 \theta + \sin^2 \theta = 1$, nên $\gamma$ nằm trên mặt cầu, và $\gamma(0) = v_i$. Vì $v_i^{\mathsf T} A u = (A v_i)^{\mathsf T} u = \lambda_i v_i^{\mathsf T} u = 0$, số hạng chéo triệt tiêu, và $R(\gamma(\theta)) = \lambda_i + (u^{\mathsf T} A u - \lambda_i) \sin^2 \theta$. Đạo hàm bậc hai của $\sin^2 \theta$ tại $0$ bằng $2$. Với $u = v_1$ và $i > 1$, $R(\gamma(\theta)) = \lambda_i + (\lambda_1 - \lambda_i) \sin^2 \theta > R(v_i)$ với $\theta \ne 0$ nhỏ. Vậy $v_i$ không phải điểm cực đại địa phương, và điều tương tự đúng với $-v_i$ khi dùng đường tròn đi qua $-v_i$ và $-v_1$.

Với khẳng định cuối, $\pm v_1$ là các điểm cực đại toàn cục, nên cũng là điểm cực đại địa phương, và phần 3 loại trừ $i > 1$. Với $u = v_n$ và $i < n$, $R(\gamma(\theta)) = \lambda_i - (\lambda_i - \lambda_n) \sin^2 \theta < R(v_i)$ với $\theta \ne 0$ nhỏ. Vậy $\pm v_i$ không phải điểm cực tiểu địa phương khi $i < n$, trong khi $\pm v_n$ là các điểm cực tiểu toàn cục.
:::

::: solution exr:ncvx-piyavskii-count-proof
Trước hết là công thức @eq:ncvx-sawtooth-min. Cho $x_i < x_{i+1}$ là hai điểm kề nhau với các giá trị $f_i$ và $f_{i+1}$. Với một điểm $x_j < x_i$ và $x \ge x_i$, điều kiện Lipschitz cho $f_j \le f_i + L(x_i - x_j)$, nên $f_j - L(x - x_j) \le f_i - L(x - x_i)$. Các điểm bên phải cũng tương tự, nên trên khoảng này $\ell_k$ là hình nón lớn hơn trong hai hình nón của $x_i$ và $x_{i+1}$. Nhánh giảm của hình nón tại $x_i$ và nhánh tăng của hình nón tại $x_{i+1}$ cắt nhau ở nơi $f_i - L(x - x_i) = f_{i+1} - L(x_{i+1} - x)$, đó chính là điểm của @eq:ncvx-sawtooth-min. Điểm này nằm trong khoảng vì $\lvert f_i - f_{i+1} \rvert \le L(x_{i+1} - x_i)$. Vậy giá trị nhỏ nhất của $\ell_k$ là giá trị nhỏ nhất trong các giá trị của các khoảng, và nó không vượt quá $\min f$ vì mỗi hình nón nằm dưới $f$.

1. Giả sử phương pháp chia khoảng $[x_i, x_{i+1}]$ tại điểm $x$ với mức $\ell$. Phương pháp chưa dừng, nên $\ell < f_{\mathrm{best}} - \varepsilon \le f_i - \varepsilon$. Tại $x$ hình nón của $x_i$ có giá trị $\ell$, nên $L(x - x_i) = f_i - \ell > \varepsilon$, và tương tự $L(x_{i+1} - x) > \varepsilon$. Bằng quy nạp, sau mỗi điểm mới, mọi cặp điểm kề nhau cách nhau hơn $\varepsilon/L$. Nếu phương pháp dùng $m \ge 3$ điểm, $m - 1$ khoảng cho $(m - 1) \varepsilon/L < b - a$, nên $m < L(b - a)/\varepsilon + 1$. Nếu $m = 2$, cận này đúng vì $\varepsilon < L(b - a)$. Số điểm là hữu hạn, nên phương pháp dừng, và khi đó $f_{\mathrm{best}} - \varepsilon \le \ell \le \min f \le f_{\mathrm{best}}$.
2. Chạy phương pháp trên $f = 0$, và cho $z_1 < \dots < z_m$ là các điểm của nó. Giả sử $z_{i+1} - z_i > 2\varepsilon/L$. Đặt $c = (z_i + z_{i+1})/2$, $h = (z_{i+1} - z_i)/2 > \varepsilon/L$, và
$$ g(x) = \min \big( 0, L \lvert x - c \rvert - Lh \big) . $$
Hàm $L \lvert x - c \rvert - Lh$ là L-Lipschitz, và giá trị nhỏ hơn giữa nó và $0$ cũng là một hàm L-Lipschitz. Hàm này triệt tiêu bên ngoài $(z_i, z_{i+1})$, nên triệt tiêu tại mọi $z_j$. Phương pháp chọn các điểm của nó từ các giá trị đã thấy, nên trên $g$ nó dùng cùng các điểm đó, thấy cùng các giá trị bằng không, và trả về $0$. Nhưng $\min g = -Lh < -\varepsilon$. Vậy mọi khoảng bên trong đều có độ dài không vượt quá $2\varepsilon/L$. Với khoảng ở đầu mút, nếu $z_1 - a > \varepsilon/L$, hàm $\min(0, L(x - z_1))$ triệt tiêu tại mọi $z_j$ và có giá trị nhỏ nhất $-L(z_1 - a) < -\varepsilon$, nên $z_1 - a \le \varepsilon/L$, và tương tự $b - z_m \le \varepsilon/L$. Cộng lại, $b - a \le 2\varepsilon/L + (m - 1) \cdot 2\varepsilon/L = 2m\varepsilon/L$.
:::

::: solution exr:ncvx-lojasiewicz
1. Viết $p(x) = x^m q(x)$ với một đa thức $q$ và $q(0) = a \ne 0$. Khi đó $p'(x) = x^{m-1}(m q(x) + x q'(x))$. Với $\lvert x \rvert \le \delta$, trong đó $\delta$ nhỏ, ta có $\lvert q(x) \rvert \le 2\lvert a \rvert$ và $\lvert m q(x) + x q'(x) \rvert \ge m \lvert a \rvert/2$. Với $\theta = 1 - 1/m$,
$$ \lvert p(x) \rvert^\theta \le (2 \lvert a \rvert)^\theta \lvert x \rvert^{m-1} \le (2\lvert a \rvert)^\theta \frac{2}{m \lvert a \rvert} \lvert p'(x) \rvert . $$
Vì $m \ge 2$, $\theta \in [\frac12, 1)$. Một không điểm cấp cao hơn cần một số mũ gần $1$ hơn.
2. Với $x \ne 0$, $f'(x) = 2x^{-3} e^{-1/x^2}$. Vậy
$$ \frac{\lvert f(x) \rvert^\theta}{\lvert f'(x) \rvert} = \frac{\lvert x \rvert^3}{2} e^{(1 - \theta)/x^2} , $$
đại lượng này dần tới $\infty$ khi $x \to 0$ với mọi $\theta < 1$. Không có hằng số $C$ nào dùng được trên bất kỳ lân cận nào của $0$. Hàm này tại $0$ phẳng hơn mọi lũy thừa, điều mà một hàm giải tích không thể có.
3. Bước là $x^+ = x(1 - s)$ với $s = 4t x^2$. Nếu $8t x_0^2 \le 1$ thì $s \le \frac12$, và các điểm lặp vẫn dương và giảm, nên điều kiện này đúng ở mọi bước. Trên $[0, \frac12]$, $1 + 2s \le (1 - s)^{-2} \le 1 + 6s$: vế trái là tiếp tuyến tại $0$ của một hàm lồi, và vế phải là dây cung từ $0$ đến $\frac12$. Nhân với $x^{-2}$: $x^{-2} + 8t \le (x^+)^{-2} \le x^{-2} + 24t$. Vậy $x_0^{-2} + 8tk \le x_k^{-2} \le x_0^{-2} + 24tk$, và $x_k$ có bậc $k^{-1/2}$. Các giá trị $x_k^4$ giảm như $k^{-2}$, chậm hơn mọi tốc độ cấp số nhân. Số mũ $\theta = \frac12$ của bất đẳng thức PL cho tốc độ tuyến tính. Với một số mũ $\theta \in (\frac12, 1)$ có thể chứng minh rằng các giá trị giảm như $k^{-1/(2\theta - 1)}$, tức là $k^{-2}$ khi $\theta = \frac34$.
:::

::: solution exr:ncvx-murty-kabadi
1. Cho $x \ge 0$ với $x \ne 0$, và $s = x_1 + \dots + x_n > 0$. Khi đó $x/s$ nằm trong đơn hình và $x^{\mathsf T} D x = s^2 (x/s)^{\mathsf T} D (x/s)$, hai vế cùng dấu. Tại $x = 0$ dạng toàn phương bằng $0$. Đơn hình là compact, nên giá trị nhỏ nhất tồn tại, và $D$ đồng dương khi và chỉ khi giá trị này ít nhất là $0$.
2. Các vectơ $(1, 0)$ và $(0, 1)$ cho $a \ge 0$ và $c \ge 0$. Nếu $b \ge 0$, mọi số hạng của $a x_1^2 + 2b x_1 x_2 + c x_2^2$ đều không âm với $x \ge 0$. Nếu $-\sqrt{ac} \le b < 0$, dạng toàn phương bằng $(\sqrt a \, x_1 - \sqrt c \, x_2)^2 + 2(b + \sqrt{ac}) x_1 x_2 \ge 0$. Ngược lại, cho $b < -\sqrt{ac}$. Nếu $a, c > 0$, điểm $x = (\sqrt c, \sqrt a)$ cho $2\sqrt{ac}(\sqrt{ac} + b) < 0$. Nếu $a = 0$, điểm $(s, 1)$ cho $2bs + c < 0$ với $s$ lớn, và trường hợp $c = 0$ cũng tương tự.
3. Dạng toàn phương là liên tục. Nếu $x^{\mathsf T} D x < 0$ với $x \ge 0$, mọi $y \ge 0$ đủ gần $x$ đều có $y^{\mathsf T} D y < 0$, và có một $y$ như vậy với các thành phần hữu tỉ. Với một $y$ hữu tỉ, số $y^{\mathsf T} D y$ được tính chính xác bằng số học hữu tỉ, trong thời gian đa thức theo kích thước của $D$ và $y$. Vậy chỉ một vectơ là đủ để chứng minh $D$ không đồng dương. Murty và Kabadi chứng minh rằng việc quyết định xem một vectơ như vậy có tồn tại hay không là NP-khó. Từ một trường hợp của bài toán tổng tập con, họ xây dựng một ma trận nguyên không đồng dương khi và chỉ khi trường hợp đó có nghiệm. Chứng chỉ thì dễ kiểm tra, nhưng khó tìm.
:::

::: solution exr:ncvx-random-starts-compute
Với $t = \frac14$, $504$ điểm xuất phát kết thúc tại $(0, 1)$, $496$ tại $(0, -1)$, và không điểm nào đổi phía. Với $t = \frac12$, $518$ điểm kết thúc tại $(0, 1)$, $482$ tại $(0, -1)$, và $122$ điểm đổi phía (`TestRandomStartsSteps`). Số điểm lặp nằm trong khoảng cách $\frac12$ tới điểm yên ngựa trung bình là $0.70$ và nhiều nhất là $27$ với $t = \frac14$, và là $0.88$ và $19$ với $t = \frac12$. Gần điểm yên ngựa, một bước nhân $y$ với khoảng $1 + t$, nên một bước dài hơn rời khỏi nó sớm hơn. Tọa độ thứ nhất được nhân với $1 - t$, và tọa độ thứ hai biến đổi theo $\varphi(y) = y(1 + t - t y^2)$. Với $t = \frac14$, $\varphi(y) = y(5 - y^2)/4$, cùng dấu với $y$ khi $\lvert y \rvert < \sqrt5$, và $\varphi(2) = \frac12$. Vậy dấu của $y$ không bao giờ đổi. Với $t = \frac12$, $\varphi(y) = y(3 - y^2)/2$, ánh xạ này biến $(\sqrt3, 2]$ lên $[-1, 0)$, với $\varphi(2) = -1$. Vậy đúng những điểm xuất phát với $\lvert y_0 \rvert > \sqrt3$ đổi phía, với tỉ lệ kỳ vọng $(2 - \sqrt3)/2 \approx 0.134$, so với $0.122$ trong mẫu. Trên hình vuông, ma trận Hesse có trị riêng $3y^2 - 1$ lên tới $11$, nên $L = 11$, và cả hai bước đều vượt quá $1/L$. Giả thiết của @thm:ncvx-saddle-measure-zero không được thỏa mãn, nhưng kết luận của nó vẫn đúng ở đây. Với $t = \frac12$ các điểm xuất phát đi tới điểm yên ngựa là các đường thẳng $y = 0$ và $y = \pm\sqrt3$, vẫn là một tập có độ đo không. Điều kiện $t < 1/L$ là đủ, không phải cần. Cũng lưu ý rằng $\varphi'(1) = 0$ với $t = \frac12$, nên sự hội tụ tại điểm cực tiểu là hội tụ bậc hai.
:::

::: solution exr:ncvx-piyavskii-compute
Với $L = 65$ phương pháp dùng $483$ lần tính giá trị, và với $L = 130$ nó dùng $963$ lần (`TestPiyavskiiDoubleL`). Cận $L(b - a)/\varepsilon + 1$ của @prop:ncvx-piyavskii-count là $650001$ và $1300001$, lớn gấp hơn một nghìn lần. Theo @eq:ncvx-sawtooth-min, răng trên một khoảng có độ dài $h$ nằm thấp hơn khoảng $Lh/2$ so với các giá trị tại hai đầu của khoảng. Phương pháp chỉ thôi chia một khoảng khi độ sâu này không vượt quá xấp xỉ $\varepsilon$ cộng với phần vượt của $f$ so với giá trị tốt nhất. Với hằng số gấp đôi, mỗi khoảng gần các cực tiểu thấp phải ngắn đi một nửa, nên số lần tính giá trị gần như tăng gấp đôi. Một hằng số lớn hơn vẫn hợp lệ và câu trả lời vẫn được chứng nhận, nhưng cận cho $f$ kém chặt hơn, và phương pháp phải trả giá bằng các lần tính giá trị.
:::

::: solution exr:ncvx-lean-cubic
Đạo hàm của $x^3$ tại $0$ là $3 \cdot 0^2 = 0$, và `simp` chứng minh điều này. Với phần thứ hai, giả sử $0$ là một điểm cực tiểu địa phương. `Metric.eventually_nhds_iff` cho một $\varepsilon > 0$ sao cho $0^3 \le y^3$ với mọi $y$ thỏa mãn $\lvert y \rvert < \varepsilon$. Điểm $y = -\varepsilon/2$ có $y^3 = -(\varepsilon/2)^3 < 0$, và `linarith` tìm ra mâu thuẫn.

```lean
import Mathlib

theorem ncvx_cube_critical :
    deriv (fun x : ℝ => x ^ 3) 0 = 0 ∧ ¬ IsLocalMin (fun x : ℝ => x ^ 3) 0 := by
  refine ⟨by simp, ?_⟩
  intro h
  obtain ⟨ε, hε, hball⟩ := Metric.eventually_nhds_iff.mp h
  have hy : dist (-(ε / 2)) (0 : ℝ) < ε := by
    rw [Real.dist_eq, sub_zero, abs_neg, abs_of_pos (half_pos hε)]
    linarith
  have h1 : (0 : ℝ) ^ 3 ≤ (-(ε / 2)) ^ 3 := hball hy
  have h2 : (-(ε / 2)) ^ 3 = -((ε / 2) ^ 3) := by ring
  have h3 : 0 < (ε / 2) ^ 3 := pow_pos (half_pos hε) 3
  rw [h2] at h1
  linarith
```
:::
