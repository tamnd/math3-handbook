---
title: Lời giải
source: content/N2-multivariable-calculus/07-extrema/solutions.md
source_hash: "8d002ee8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ext-critical
1. $\nabla f = (2x + y, \ x + 2y - 3)$. Phương trình thứ nhất cho $y = -2x$, và phương trình thứ hai trở thành $x - 4x - 3 = 0$. Vậy $x = -1$ và $y = 2$, và $f(-1, 2) = 1 - 2 + 4 - 6 = -3$.
2. Hàm này khả vi trên tập mở $\mathbb{R}^2$, và gradient $(2, -1)$ của nó không bao giờ bằng không. Theo @thm:fermat-rn nó không có cực trị địa phương.
:::

::: answer chk:ext-quadratic
1. $D = 10 - 9 = 1 > 0$ và $a = 2 > 0$: xác định dương.
2. $D = 4 - 4 = 0$: nửa xác định dương và không xác định dương. Dạng toàn phương là $h^2 + 4hk + 4k^2 = (h + 2k)^2$, bằng 0 tại $(2, -1)$.
3. $D = -1 < 0$: không xác định dấu. Dạng toàn phương là $2hk$, bằng $2$ tại $(1, 1)$ và bằng $-2$ tại $(1, -1)$.
:::

::: answer chk:ext-second-test
1. Ma trận Hesse là $\begin{bmatrix} 2 & 4 \\ 4 & 2 \end{bmatrix}$, với $D = 4 - 16 = -12 < 0$. Gốc tọa độ là một điểm yên ngựa.
2. $\nabla f = (4x^3, 2y)$ bằng không tại gốc tọa độ, và $H_f(\mathbf{0}) = \operatorname{diag}(0, 2)$, nên $D = 0$. Tiêu chuẩn không kết luận được, nhưng $f \ge 0 = f(\mathbf{0})$, và dấu bằng chỉ xảy ra tại gốc tọa độ. Vậy $f$ có một cực tiểu ngặt tại đó.
:::

::: answer chk:ext-saddle
1. Gradient $(4x^3, -4y^3)$ bằng không tại gốc tọa độ. Trên trục $x$, $f = x^4 > 0$ với $x \ne 0$, và trên trục $y$, $f = -y^4 < 0$ với $y \ne 0$. Vậy mỗi hình cầu quanh gốc tọa độ chứa các giá trị lớn hơn và nhỏ hơn $f(\mathbf{0}) = 0$.
2. Gradient $(3x^2, 2y)$ bằng không tại gốc tọa độ. Trên trục $x$, $f = x^3$, hàm này nhận cả hai dấu gần 0. Vậy gốc tọa độ là một điểm yên ngựa. Ma trận Hesse tại đó là $\operatorname{diag}(0, 2)$, vì $f_{xx} = 6x$, $f_{xy} = 0$ và $f_{yy} = 2$.
:::

::: answer chk:ext-compact
1. Gradient $(1, 1)$ không bao giờ bằng không, nên cả hai cực trị nằm trên đường tròn. Ở đó $f = \cos\theta + \sin\theta = \sqrt2 \sin(\theta + \pi/4)$. Giá trị lớn nhất là $\sqrt2$, tại $(1/\sqrt2, 1/\sqrt2)$, và giá trị nhỏ nhất là $-\sqrt2$, tại $(-1/\sqrt2, -1/\sqrt2)$.
2. Không: $f(0, y) = -y^2$ dần tới $-\infty$. Có với hàm thứ hai: $x^2 + y^2 - 10x = \lVert (x, y) - (5, 0) \rVert^2 - 25$, và $\lVert (x, y) - (5, 0) \rVert \ge \lVert (x, y) \rVert - 5$, đại lượng này dần tới $\infty$.
:::

::: answer chk:ext-least-squares
$E'(c) = 2\sum_{i=1}^{m} (c - y_i)$ bằng không khi $c = \bar y = (y_1 + \dots + y_m)/m$, và $E'' = 2m > 0$. Vậy trung bình $\bar y$ làm cho $E$ nhỏ nhất. Ở đây $A$ là ma trận cỡ $m \times 1$ gồm toàn số một và $\mathbf{b} = (y_1, \dots, y_m)$. Phương trình chuẩn $A^{\mathsf T}A c = A^{\mathsf T}\mathbf{b}$ có dạng $mc = y_1 + \dots + y_m$.
:::

::: answer chk:ext-convex
1. Ma trận Hesse $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ là hằng và xác định dương, nên $f$ lồi ngặt theo @prop:ext-convex-hessian. Theo @thm:convex-critical-global, $(-1, 2)$ là điểm cực tiểu toàn cục, và là điểm duy nhất như vậy. Giá trị nhỏ nhất là $-3$.
2. Ở đây $A = \operatorname{diag}(1, 4)$, nên $\lambda_{\max} = 4$, và phương pháp hội tụ từ mọi điểm xuất phát đúng khi $0 < t < \tfrac12$.
:::

## Bài tập

::: solution exr:ext-critical-practice
1. Điểm tới hạn duy nhất là $(-1, 2)$, theo @chk:ext-critical. Ma trận Hesse $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ có $D = 3 > 0$ và $f_{xx} = 2 > 0$: một điểm cực tiểu địa phương ngặt, với giá trị $-3$.
2. $\nabla f = (3x^2 - 3y, \ 3y^2 - 3x)$. Vậy $y = x^2$, và khi đó $x = y^2 = x^4$, cho $x = 0$ hoặc $x = 1$. Các điểm tới hạn là $(0, 0)$ và $(1, 1)$. Ma trận Hesse là $\begin{bmatrix} 6x & -3 \\ -3 & 6y \end{bmatrix}$. Tại $(0, 0)$, $D = -9 < 0$: một điểm yên ngựa. Tại $(1, 1)$, $D = 36 - 9 = 27 > 0$ và $f_{xx} = 6 > 0$: một điểm cực tiểu địa phương ngặt, với giá trị $1 + 1 - 3 = -1$.
3. $\nabla f = (3x^2 - 12, \ 2y + 4)$, bằng không tại $(2, -2)$ và $(-2, -2)$. Ma trận Hesse là $\operatorname{diag}(6x, 2)$. Tại $(2, -2)$, $D = 24 > 0$ và $f_{xx} = 12 > 0$: một điểm cực tiểu địa phương ngặt, với giá trị $8 - 24 + 4 - 8 = -20$. Tại $(-2, -2)$, $D = -24 < 0$: một điểm yên ngựa, với giá trị 12.
:::

::: solution exr:ext-definiteness-practice
1. $D = 6 - 1 = 5 > 0$ và $a = 3 > 0$: xác định dương.
2. $D = 5 - 4 = 1 > 0$ và $a = -1 < 0$: xác định âm.
3. $D = 4 - 9 = -5 < 0$: không xác định dấu.
4. Các định thức con chính góc là $2$, $4 - 1 = 3$ và $2(4 - 1) - 1(2 - 1) + 1(1 - 2) = 4$, đều dương: xác định dương. Thật vậy, ma trận này là $I + J$, trong đó mọi phần tử của $J$ đều bằng 1, và các giá trị riêng của nó là $4, 1, 1$.
:::

::: solution exr:ext-compact-practice
1. Gradient $(2x - 2, 2y)$ bằng không tại $(1, 0)$, nằm trong hình tròn, tại đó $f = -1$. Trên đường tròn $x = 2\cos\theta$, $y = 2\sin\theta$ ta được $f = 4 - 4\cos\theta$, chạy từ 0 tại $(2, 0)$ đến 8 tại $(-2, 0)$. Vậy giá trị nhỏ nhất là $-1$ tại $(1, 0)$, và giá trị lớn nhất là 8 tại $(-2, 0)$.
2. Gradient $(1, 2)$ không bao giờ bằng không. Trên đường tròn, $f = (1, 2) \cdot (x, y) \le \sqrt5$ theo bất đẳng thức Cauchy-Schwarz, với dấu bằng tại $(1, 2)/\sqrt5$. Tương tự $f \ge -\sqrt5$, với dấu bằng tại $-(1, 2)/\sqrt5$. Đây là giá trị lớn nhất và giá trị nhỏ nhất.
:::

::: solution exr:ext-convex-practice
1. Ma trận Hesse $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ xác định dương: lồi ngặt.
2. Ma trận Hesse $e^{x + y} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ nửa xác định dương: lồi. Hàm này không lồi ngặt, vì nó không đổi trên mỗi đường thẳng $x + y = s$.
3. Không lồi: trên trục $y$ hàm này bằng $-y^2$, không phải hàm lồi.
4. Lồi, theo bất đẳng thức tam giác, như trong @sec:ext-convex. Hàm này không lồi ngặt: trên tia gồm các điểm $(s, 0)$ với $s \ge 0$ nó bằng $s$, nên dây cung từ $(0, 0)$ đến $(2, 0)$ gặp đồ thị tại $(1, 0)$. Hàm này không khả vi tại gốc tọa độ, nên tiêu chuẩn ma trận Hesse không áp dụng được ở đó.
:::

::: solution exr:ext-descent-practice
1. $\nabla f = (2x, 6y)$. Bước thứ nhất cho $(1 - 0.2, \ 1 - 0.6) = (0.8, 0.4)$, và bước thứ hai cho $(0.8 \cdot 0.8, \ 0.4 \cdot 0.4) = (0.64, 0.16)$.
2. Các tọa độ được nhân với $1 - 2t$ và $1 - 6t$. Cả hai hệ số nằm trong $(-1, 1)$ đúng khi $0 < t < \tfrac13$.
3. Ở đây $f = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ với $A = \operatorname{diag}(2, 6)$. Bước tốt nhất là $t = 2/(2 + 6) = \tfrac14$, và hệ số là $(6 - 2)/(6 + 2) = \tfrac12$.
:::

::: solution exr:ext-triangle
*Phần trong.* $f_x = y(4 - 2x - y)$ và $f_y = x(4 - x - 2y)$. Bên trong $T$ ta có $x, y > 0$, nên các điểm tới hạn thỏa mãn $2x + y = 4$ và $x + 2y = 4$. Điều này cho $x = y = \tfrac43$, với $f = \tfrac{16}{9} \cdot \tfrac43 = \tfrac{64}{27}$.

*Biên.* Trên các cạnh $x = 0$ và $y = 0$, $f = 0$. Trên cạnh $x + y = 6$, $f = xy(-2) = -2x(6 - x)$ với $0 \le x \le 6$. Biểu thức này bằng 0 tại hai đầu và nhỏ nhất tại $x = 3$, với giá trị $-18$.

*So sánh.* Các giá trị là $\tfrac{64}{27}$, $0$ và $-18$. Vậy giá trị lớn nhất là $\tfrac{64}{27}$, tại $(\tfrac43, \tfrac43)$, và giá trị nhỏ nhất là $-18$, tại $(3, 3)$.
:::

::: solution exr:ext-two-by-two-from-general
1. Các giá trị riêng là các nghiệm của $\det(H - \lambda I) = (a - \lambda)(c - \lambda) - b^2 = \lambda^2 - (a + c)\lambda + (ac - b^2)$. Vậy tích của chúng là $ac - b^2$ và tổng của chúng là $a + c$. Chúng là số thực theo định lý phổ (@thm:spectral-real).
2. Nếu $D > 0$ thì $ac > b^2 \ge 0$, nên $a$ và $c$ khác không và cùng dấu. Khi đó $\lambda_1 \lambda_2 = D > 0$, nên các giá trị riêng cùng dấu, và tổng $a + c$ của chúng có dấu của $a$. Vậy cả hai giá trị riêng đều có dấu của $a$.
3. Nếu $D > 0$ và $a > 0$, cả hai giá trị riêng đều dương, nên $H$ xác định dương, và @thm:second-derivative-test-rn cho một cực tiểu địa phương ngặt. Nếu $D > 0$ và $a < 0$, cả hai đều âm, và ta được một cực đại địa phương ngặt. Nếu $D < 0$ thì $\lambda_1 \lambda_2 < 0$, nên các giá trị riêng trái dấu, $H$ không xác định dấu, và không có cực trị.
:::

::: solution exr:ext-degenerate
1. $\nabla f = (2xy^2, 2x^2y)$ và $H_f(\mathbf{0}) = 0$. Vì $x^2y^2 \ge 0 = f(\mathbf{0})$, gốc tọa độ là một điểm cực tiểu địa phương. Nó không ngặt, vì $f = 0$ trên cả hai trục.
2. $\nabla f = (4x^3 - 8x, 4y^3)$ và $H_f(\mathbf{0}) = \operatorname{diag}(-8, 0)$. Trên trục $x$, $f = x^2(x^2 - 4) < 0$ với $0 < |x| < 2$, và trên trục $y$, $f = y^4 > 0$ với $y \ne 0$. Một điểm yên ngựa.
3. $H_f(\mathbf{0}) = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$. Hàm này $\ge 0$, và nó bằng 0 chỉ khi $y = 0$ và $x + y = 0$, tức là tại gốc tọa độ. Một điểm cực tiểu địa phương ngặt.
4. $\nabla f = (3x^2, 3y^2)$ và $H_f(\mathbf{0}) = 0$. Trên trục $x$, $f = x^3$, hàm này nhận cả hai dấu. Một điểm yên ngựa.
:::

::: solution exr:ext-descent-quadratic
1. Vì $A\mathbf{x}^* = \mathbf{b}$, $\nabla f(\mathbf{x}) = A\mathbf{x} - \mathbf{b} = A(\mathbf{x} - \mathbf{x}^*)$. Vậy $\mathbf{x}_{k+1} - \mathbf{x}^* = \mathbf{x}_k - \mathbf{x}^* - tA(\mathbf{x}_k - \mathbf{x}^*) = (I - tA)(\mathbf{x}_k - \mathbf{x}^*)$.
2. Viết $\mathbf{x}_k - \mathbf{x}^*$ trong một cơ sở trực chuẩn gồm các vectơ riêng của $A$. Ở mỗi bước, tọa độ theo một vectơ riêng ứng với giá trị riêng $\lambda$ được nhân với $1 - t\lambda$. Mọi tọa độ dần tới 0 từ mọi điểm xuất phát đúng khi $|1 - t\lambda| < 1$ với mỗi giá trị riêng. Vì $\lambda > 0$ và $t > 0$, luôn có $1 - t\lambda < 1$, và $1 - t\lambda > -1$ nghĩa là $t < 2/\lambda$. Điều kiện mạnh nhất là $t < 2/\lambda_{\max}$. Nếu $t \ge 2/\lambda_{\max}$, một điểm xuất phát $\mathbf{x}^* + \mathbf{q}$, với $\mathbf{q}$ là một vectơ riêng ứng với $\lambda_{\max}$, có hệ số $1 - t\lambda_{\max} \le -1$ ở mỗi bước, và sai số không dần tới 0.
3. Các giá trị riêng là 2 và 8, nên phương pháp hội tụ khi $0 < t < \tfrac14$. Bước tốt nhất là $t = 2/10 = \tfrac15$, và hệ số là $(8 - 2)/(8 + 2) = \tfrac35$. Sai số giảm đi $10^{6}$ lần khi $(3/5)^k \le 10^{-6}$, tức là $k \ge 6\ln 10 / \ln(5/3) \approx 27.05$, vậy cần 28 bước.
:::

::: solution exr:ext-hessian-necessary
1. Theo @thm:fermat-rn, $\nabla f(\mathbf{a}) = \mathbf{0}$. Cho $\mathbf{h} \in \mathbb{R}^n$, và đặt $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ với $|t|$ nhỏ. Khi đó $\varphi$ có một cực tiểu địa phương tại 0, với $\varphi'(0) = 0$ và $\varphi''(0) = \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$ theo @eq:hder-second-along-segment. Nếu $\varphi''(0) < 0$, tiêu chuẩn của N1 (@thm:second-derivative-test) cho một cực đại địa phương ngặt tại 0, nên $\varphi(t) < \varphi(0)$ với $t \ne 0$ nhỏ. Điều này mâu thuẫn với cực tiểu. Vậy $\mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h} \ge 0$ với mỗi $\mathbf{h}$.
2. Với $x^2 + y^3$, $\nabla f = (2x, 3y^2)$ bằng không tại gốc tọa độ, và $H_f(\mathbf{0}) = \operatorname{diag}(2, 0)$ nửa xác định dương. Nhưng $f(0, y) = y^3 < 0$ với $y < 0$, nên gốc tọa độ không phải là một điểm cực tiểu địa phương.
:::

::: solution exr:ext-distance-lines
1. Bình phương khoảng cách giữa $t(1, 1, 0)$ và $(1, s, s)$ là
$$ g(s, t) = (t - 1)^2 + (t - s)^2 + s^2 . $$
Khi đó $g_t = 2(t - 1) + 2(t - s)$ và $g_s = -2(t - s) + 2s$. Cho chúng bằng không ta được $2t - s = 1$ và $t = 2s$, nên $s = \tfrac13$ và $t = \tfrac23$. Bình phương khoảng cách nhỏ nhất là $g = \tfrac19 + \tfrac19 + \tfrac19 = \tfrac13$, và khoảng cách nhỏ nhất là $1/\sqrt3$.
2. Hai điểm gần nhau nhất là $P = (\tfrac23, \tfrac23, 0)$ và $Q = (1, \tfrac13, \tfrac13)$, và $Q - P = (\tfrac13, -\tfrac13, \tfrac13)$. Các tích vô hướng của nó với $(1, 1, 0)$ và $(0, 1, 1)$ đều bằng 0. Đây không phải là ngẫu nhiên: $g_t = -2(Q - P) \cdot (1, 1, 0)$ và $g_s = 2(Q - P) \cdot (0, 1, 1)$, nên các phương trình của điểm tới hạn nói chính xác rằng $Q - P$ trực giao với cả hai đường thẳng.
3. Hàm $g$ là một đa thức bậc hai với ma trận Hesse hằng $\begin{bmatrix} 4 & -2 \\ -2 & 4 \end{bmatrix}$, theo các biến $(s, t)$. Ma trận này xác định dương, nên $g$ lồi ngặt theo @prop:ext-convex-hessian, và điểm tới hạn của nó là cực tiểu toàn cục theo @thm:convex-critical-global.
:::

::: solution exr:ext-second-test-full
1. Theo bất đẳng thức Cauchy-Schwarz và @prop:operator-norm-bound, $|\mathbf{h}^{\mathsf T} B \mathbf{h}| = |\mathbf{h} \cdot B\mathbf{h}| \le \lVert \mathbf{h} \rVert \, \lVert B\mathbf{h} \rVert \le \lVert B \rVert_F \lVert \mathbf{h} \rVert^2$.
2. Các đạo hàm riêng cấp hai của $f$ liên tục tại $\mathbf{a}$, nên mỗi phần tử của $H_f(\mathbf{c}) - H$ dần tới 0 khi $\mathbf{c} \to \mathbf{a}$, và $\lVert H_f(\mathbf{c}) - H \rVert_F$ cũng vậy. Chọn $\delta > 0$ với $B(\mathbf{a}, \delta) \subseteq U$ và $\lVert H_f(\mathbf{c}) - H \rVert_F \le \tfrac{m}{2}$ với $\mathbf{c} \in B(\mathbf{a}, \delta)$. Theo phần 1,
$$ \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h} = \mathbf{h}^{\mathsf T} H \mathbf{h} + \mathbf{h}^{\mathsf T} \big(H_f(\mathbf{c}) - H\big) \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2 - \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 = \tfrac{m}{2} \lVert \mathbf{h} \rVert^2 . $$
3. Cho $\lVert \mathbf{h} \rVert < \delta$. Hình cầu là lồi, nên đoạn thẳng $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ nằm trong nó. Theo @eq:hder-taylor-lagrange và $\nabla f(\mathbf{a}) = \mathbf{0}$, $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) = \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$ với một điểm $\mathbf{c}$ của đoạn thẳng, và phần 2 cho giá trị này ít nhất là $\tfrac{m}{4} \lVert \mathbf{h} \rVert^2$.
4. Ta có thể lấy $\lVert \mathbf{u} \rVert = 1$. Đặt $q = \mathbf{u}^{\mathsf T} H \mathbf{u} > 0$, và chọn $\delta$ với $\lVert H_f(\mathbf{c}) - H \rVert_F \le q/2$ trên $B(\mathbf{a}, \delta)$. Với $0 < |t| < \delta$, dạng Lagrange cho một điểm $\mathbf{c}$ nằm giữa $\mathbf{a}$ và $\mathbf{a} + t\mathbf{u}$ với
$$ f(\mathbf{a} + t\mathbf{u}) - f(\mathbf{a}) = \tfrac12 t^2 \, \mathbf{u}^{\mathsf T} H_f(\mathbf{c}) \mathbf{u} \ge \tfrac12 t^2 \big(q - \tfrac{q}{2}\big) = \tfrac14 q t^2 > 0 . $$
5. Phần 2 nói rằng $H_f(\mathbf{c})$ xác định dương tại mỗi điểm $\mathbf{c}$ của hình cầu $B(\mathbf{a}, \delta)$. Hình cầu này mở và lồi, nên $f$ lồi ngặt trên nó theo @prop:ext-convex-hessian. Khi đó @thm:convex-critical-global lại cho thấy $\mathbf{a}$ là điểm cực tiểu duy nhất của $f$ trên hình cầu.
:::

::: solution exr:ext-least-squares-line
1. $\partial E/\partial c = 2\sum (c + dt_i - y_i)$ và $\partial E/\partial d = 2\sum t_i (c + dt_i - y_i)$. Cho chúng bằng không ta được
$$ 4c + 6d = 9, \qquad 6c + 14d = 18 , $$
vì $\sum t_i = 6$, $\sum t_i^2 = 14$, $\sum y_i = 9$ và $\sum t_i y_i = 0 + 2 + 4 + 12 = 18$. Với ma trận $A$ có các hàng $(1, t_i)$, $A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}$ và $A^{\mathsf T}\mathbf{y} = (9, 18)$. Đây là cùng các phương trình đó.
2. Từ phương trình thứ nhất $c = (9 - 6d)/4$. Phương trình thứ hai trở thành $13.5 - 9d + 14d = 18$, nên $d = 0.9$ và $c = 0.9$. Đường thẳng là $y = 0.9 + 0.9t$. Các sai số $y_i - (0.9 + 0.9t_i)$ là $0.1$, $0.2$, $-0.7$ và $0.4$, và giá trị nhỏ nhất là $E = 0.01 + 0.04 + 0.49 + 0.16 = 0.7$.
3. Ma trận Hesse của $E$ là $2A^{\mathsf T}A = \begin{bmatrix} 8 & 12 \\ 12 & 28 \end{bmatrix}$, với $D = 224 - 144 = 80 > 0$ và $E_{cc} = 8 > 0$. Vậy điểm đó là một điểm cực tiểu địa phương ngặt. Nó là cực tiểu toàn cục theo @prop:least-squares-minimum, hoặc vì $E$ lồi (@thm:convex-critical-global).
4. Ở đây $\bar t = 1.5$ và $\bar y = 2.25$. Khi đó $\sum (t_i - \bar t)(y_i - \bar y) = \sum t_i y_i - 4\bar t \bar y = 18 - 13.5 = 4.5$ và $\sum (t_i - \bar t)^2 = 14 - 9 = 5$. Các công thức của @prop:regression-line cho $\hat d = 4.5/5 = 0.9$ và $\hat c = 2.25 - 0.9 \cdot 1.5 = 0.9$, như trước.
:::

::: solution exr:ext-one-critical-point
1. $f_x = 2x + 3y^2(1 + x)^2$ và $f_y = 2y(1 + x)^3$. Đạo hàm thứ hai bằng không khi $y = 0$ hoặc $x = -1$. Nếu $y = 0$ thì $f_x = 2x = 0$ cho gốc tọa độ. Nếu $x = -1$ thì $f_x = -2 \ne 0$. Vậy gốc tọa độ là điểm tới hạn duy nhất. Tại đó $f_{xx} = 2 + 6y^2(1 + x) = 2$, $f_{xy} = 6y(1 + x)^2 = 0$ và $f_{yy} = 2(1 + x)^3 = 2$. Vậy $D = 4 > 0$ và $f_{xx} > 0$: một điểm cực tiểu địa phương ngặt, với giá trị 0.
2. $f(-2, 3) = 4 + 9 \cdot (-1) = -5 < 0 = f(0, 0)$.
3. Giả sử $g(b) \le g(c)$ với một $b > c$ nào đó. Vì $c$ là một điểm cực tiểu địa phương ngặt, có một $s \in (c, b)$ với $g(s) > g(c)$. Trên $[c, b]$, $g$ đạt một giá trị lớn nhất (@thm:extreme-value), giá trị này ít nhất bằng $g(s)$. Vậy nó lớn hơn $g(c)$ và lớn hơn $g(b)$, và nó đạt được tại một điểm của $(c, b)$. Tại đó $g$ có một cực đại địa phương, nên $g' = 0$ theo @thm:fermat-extremum. Đây là một điểm tới hạn thứ hai, mâu thuẫn. Trường hợp $b < c$ tương tự. Trong mặt phẳng lập luận này không còn đúng, vì một điểm có giá trị nhỏ hơn có thể được đi tới theo một đường đi vòng quanh ngọn đồi, và không có khoảng nào buộc phải vượt qua nó. Ở đây $f(-1, y) = 1$ với mọi $y$, nên $f$ không bức, và @exr:ext-mountain-pass không áp dụng được.
:::

::: solution exr:ext-strongly-convex
1. Đặt $\mathbf{h} = \mathbf{y} - \mathbf{x}$. Theo @eq:hder-taylor-lagrange có một điểm $\mathbf{c}$ của đoạn thẳng với $f(\mathbf{y}) = f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot \mathbf{h} + \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{c}) \mathbf{h}$, và số hạng cuối ít nhất là $\tfrac{m}{2} \lVert \mathbf{h} \rVert^2$.
2. Phần 1 với $\mathbf{x} = \mathbf{0}$ và bất đẳng thức Cauchy-Schwarz cho $f(\mathbf{y}) \ge f(\mathbf{0}) - \lVert \nabla f(\mathbf{0}) \rVert \, \lVert \mathbf{y} \rVert + \tfrac{m}{2} \lVert \mathbf{y} \rVert^2$, đại lượng này dần tới $\infty$. Vậy $f$ bức, và nó có một điểm cực tiểu theo @prop:ext-coercive-min. Ma trận Hesse xác định dương ở mọi nơi, nên $f$ lồi ngặt (@prop:ext-convex-hessian), và điểm cực tiểu là duy nhất theo @thm:convex-critical-global.
3. Đặt $d = \lVert \mathbf{x} - \mathbf{x}^* \rVert$. Phần 1 tại $\mathbf{x}^*$, nơi $\nabla f = \mathbf{0}$, cho $f(\mathbf{x}) \ge f(\mathbf{x}^*) + \tfrac{m}{2} d^2$. Phần 1 tại $\mathbf{x}$ cho $f(\mathbf{x}^*) \ge f(\mathbf{x}) + \nabla f(\mathbf{x}) \cdot (\mathbf{x}^* - \mathbf{x}) + \tfrac{m}{2} d^2$. Cộng hai bất đẳng thức: $0 \ge \nabla f(\mathbf{x}) \cdot (\mathbf{x}^* - \mathbf{x}) + m d^2 \ge -\lVert \nabla f(\mathbf{x}) \rVert d + m d^2$. Với $d > 0$, chia cho $d$.
4. Tại gốc tọa độ ma trận Hesse $\operatorname{diag}(12x^2, 12y^2)$ bằng không, nên $\mathbf{h}^{\mathsf T} H_f(\mathbf{0}) \mathbf{h} = 0 < m\lVert \mathbf{h} \rVert^2$ với mỗi $m > 0$ và $\mathbf{h} \ne \mathbf{0}$. Tại $\mathbf{x} = (s, 0)$ ta có $\nabla f = (4s^3, 0)$ và $\mathbf{x}^* = \mathbf{0}$. Cận $|s| \le 4|s|^3/m$ không đúng với $0 < |s| < \sqrt{m}/2$. Vậy gần gốc tọa độ, gradient nhỏ hơn nhiều so với khoảng cách đến điểm cực tiểu.
:::

::: solution exr:ext-mountain-pass
1. Một cực tiểu địa phương ngặt cho một $r_0 > 0$ với $f(\mathbf{x}) > f(\mathbf{p})$ khi $0 < \lVert \mathbf{x} - \mathbf{p} \rVert \le r_0$; lấy $r < \min(r_0, \lVert \mathbf{q} - \mathbf{p} \rVert)$. Với $\boldsymbol{\gamma} \in \Gamma$, hàm liên tục $s \mapsto \lVert \boldsymbol{\gamma}(s) - \mathbf{p} \rVert$ bằng 0 tại $s = 0$ và lớn hơn $r$ tại $s = 1$. Theo định lý giá trị trung gian nó bằng $r$ tại một điểm nào đó. Mặt cầu $S_r$ bán kính $r$ tâm $\mathbf{p}$ là compact, nên $f$ đạt một giá trị nhỏ nhất $\mu$ trên nó, và $\mu > f(\mathbf{p})$. Vậy $\max f \circ \boldsymbol{\gamma} \ge \mu$ với mỗi đường đi, và $c \ge \mu > f(\mathbf{p})$. Cùng lập luận quanh $\mathbf{q}$ cho $c > f(\mathbf{q})$. Đoạn thẳng từ $\mathbf{p}$ đến $\mathbf{q}$ là một đường đi, nên $c$ hữu hạn.
2. Tập $K$ đóng, vì nó là nghịch ảnh của $(-\infty, c + 1]$ qua một hàm liên tục (@prop:top-preimages). Vì $f$ bức, có một $R$ với $f > c + 1$ bên ngoài $B(\mathbf{0}, R)$, nên $K$ bị chặn. Theo @thm:heine-borel nó compact. Một đường đi với $\max f \circ \boldsymbol{\gamma} \le c + 1$ có mọi điểm của nó nằm trong $K$, theo định nghĩa của $K$.
3. Nếu không, có các điểm $\mathbf{x}_k$ với $|f(\mathbf{x}_k) - c| \le 1/k$ và $\lVert \nabla f(\mathbf{x}_k) \rVert < 1/k$. Chúng nằm trong $K$, nên theo @thm:bolzano-weierstrass-rn có một dãy con dần tới một điểm $\bar{\mathbf{x}}$. Do tính liên tục, $f(\bar{\mathbf{x}}) = c$ và $\nabla f(\bar{\mathbf{x}}) = \mathbf{0}$, trái với giả thiết. Ta cũng có thể lấy $\varepsilon \le 1$ và $c - \varepsilon > \max\big(f(\mathbf{p}), f(\mathbf{q})\big)$.
4. Cho $G$ là một cận của $\lVert \nabla f \rVert$ trên $K$, và cho $K'$ là tập các điểm có khoảng cách đến $K$ không quá 1. Tập này compact, nên $\nabla f$ liên tục đều trên nó. Chọn $\tau > 0$ với $\tau G \le 1$, và với $\lVert \nabla f(\mathbf{z}) - \nabla f(\mathbf{x}) \rVert \le \alpha/2$ mỗi khi $\mathbf{x} \in K$, $\mathbf{z} \in K'$ và $\lVert \mathbf{z} - \mathbf{x} \rVert \le \tau G$. Cũng lấy $\tau \alpha^2 / 16 < \varepsilon/2$. Sau đó đặt $\eta = \min(\varepsilon, \tau\alpha^2/2)$, và lấy một đường đi $\boldsymbol{\gamma}$ với $\max f \circ \boldsymbol{\gamma} < c + \eta$. Đường đi này nằm trong $K$.

Cho $\mathbf{x}$ là một điểm của đường đi, $\mathbf{g} = \nabla f(\mathbf{x})$ và $\mathbf{y} = \mathbf{x} - \tau\rho(\mathbf{x})\mathbf{g}$. Theo @prop:chain-mvt-scalar có một điểm $\mathbf{z}$ của đoạn thẳng $[\mathbf{x}, \mathbf{y}]$ với $f(\mathbf{y}) - f(\mathbf{x}) = -\tau\rho(\mathbf{x}) \nabla f(\mathbf{z}) \cdot \mathbf{g}$. Ở đây $\nabla f(\mathbf{z}) \cdot \mathbf{g} \ge \lVert \mathbf{g} \rVert^2 - \tfrac{\alpha}{2} \lVert \mathbf{g} \rVert \ge -\alpha^2/16$, nên $f(\mathbf{y}) \le f(\mathbf{x}) + \tau\alpha^2/16$ trong mọi trường hợp. Nếu $f(\mathbf{x}) \le c - \varepsilon/2$, điều này cho $f(\mathbf{y}) < c$. Nếu $f(\mathbf{x}) > c - \varepsilon/2$ thì $\rho(\mathbf{x}) = 1$ và $\lVert \mathbf{g} \rVert \ge \alpha$ theo phần 3, nên $\nabla f(\mathbf{z}) \cdot \mathbf{g} \ge \lVert \mathbf{g} \rVert (\lVert \mathbf{g} \rVert - \alpha/2) \ge \alpha^2/2$. Khi đó $f(\mathbf{y}) \le f(\mathbf{x}) - \tau\alpha^2/2 < c + \eta - \tau\alpha^2/2 \le c$.

Hai đầu $\mathbf{p}$ và $\mathbf{q}$ có $f < c - \varepsilon$, nên tại đó $\rho = 0$, và chúng đứng yên. Đường đi mới liên tục, nên nó nằm trong $\Gamma$, và giá trị lớn nhất của nó nhỏ hơn $c$. Điều này mâu thuẫn với định nghĩa của $c$. Vậy có một điểm tới hạn với giá trị $c$, và vì $c > f(\mathbf{p}), f(\mathbf{q})$, nó không phải là $\mathbf{p}$ cũng không phải là $\mathbf{q}$.
5. $\nabla f = (4x(x^2 - 1), 2y)$ bằng không tại $(-1, 0)$, $(0, 0)$ và $(1, 0)$. Hàm này $\ge 0$ và bằng 0 tại $(\pm 1, 0)$, hai điểm cực tiểu. Nó bức, vì $f \ge y^2$ và $f \ge (x^2 - 1)^2$. Mỗi đường đi từ $(-1, 0)$ đến $(1, 0)$ cắt trục $y$ tại một điểm $(0, y)$ nào đó, tại đó $f = 1 + y^2 \ge 1$, và đường đi dọc theo trục $x$ có giá trị lớn nhất $f(0, 0) = 1$. Vậy $c = 1$, giá trị tại gốc tọa độ. Tại đó $H_f = \operatorname{diag}(-4, 2)$ không xác định dấu, nên điểm tới hạn thứ ba là một điểm yên ngựa: đèo.
:::
