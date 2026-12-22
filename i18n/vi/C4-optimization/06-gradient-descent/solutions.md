---
title: "Lời giải"
source: content/C4-optimization/06-gradient-descent/solutions.md
source_hash: "9ca5bdeb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gdes-descent
Gradient là $\nabla f(x, y) = (2x, 4y)$, nên $\nabla f(1, 1) = (2, 4)$ và $\langle (2, 4), (1, -1) \rangle = -2 < 0$. Vậy $d$ là một hướng giảm. Ma trận Hesse là $\operatorname{diag}(2, 4)$, nên $L = 4$. Theo @prop:gdes-one-step, $f$ giảm với $0 < t < 2/L = \frac12$, và bảo đảm tốt nhất đạt tại $t = 1/L = \frac14$, với lượng giảm ít nhất $\lVert \nabla f \rVert^2 / (2L) = 20/8 = 2.5$. Thật vậy, bước đi từ $(1, 1)$ đến $(1, 1) - \frac14 (2, 4) = (\frac12, 0)$, và $f$ giảm từ $3$ xuống $\frac14$, tức giảm $2.75$.
:::

::: answer chk:gdes-convex
Định lý cho $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2k) = 2 \cdot 9 / (2k) = 9/k$. Giá trị này không quá $10^{-2}$ khi $k \ge 900$. Theo @prop:gdes-monotone-distance, các khoảng cách $\lVert x_k - x^* \rVert$ không bao giờ tăng, nên mọi điểm lặp nằm trong quả cầu đóng tâm $x^*$ bán kính $3$. Với một điểm cực tiểu khác, cùng lập luận đó đúng với bán kính là khoảng cách tới điểm ấy.
:::

::: answer chk:gdes-strong
Ma trận Hesse là $\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix}$ tại mọi điểm, với các trị riêng $2$ và $6$. Vậy $\mu = 2$, $L = 6$ và $\kappa = 3$. Theo @prop:gdes-optimal-step, cỡ bước cố định tốt nhất là $2/(\mu + L) = \frac14$, và khoảng cách co lại theo hệ số $(\kappa - 1)/(\kappa + 1) = \frac12$ ở mỗi bước. Vì $2^{-20} < 10^{-6} < 2^{-19}$, hai mươi bước giảm khoảng cách đi một thừa số $10^{-6}$. Phần 3 của @cor:gdes-iteration-count cho cận $2 \log 10^6 \approx 27.6$, tức $28$ bước, nhiều hơn một chút.
:::

::: answer chk:gdes-least-squares
Các giá trị kỳ dị của $A$ là $2$ và $\frac12$, nên $L = 4$, $\mu = \frac14$ và $\kappa = 16$, bình phương của $\kappa(A) = 4$. Điểm cực tiểu là $A^{-1} b = (1, 2)$. Với $t = \frac14$, các hệ số lọc là $1 - (1 - \frac14 \cdot 4)^k = 1$ khi $k \ge 1$ và $1 - (1 - \frac14 \cdot \frac14)^k = 1 - (\frac{15}{16})^k$. Vậy $x_k = \big( 1, \, 2 (1 - (\frac{15}{16})^k) \big)$ khi $k \ge 1$: tọa độ thứ nhất đúng sau một bước. Tọa độ thứ hai ít nhất bằng $1$ khi $(\frac{15}{16})^k \le \frac12$, tức là $k \ge \log 2 / \log \frac{16}{15} \approx 10.7$, nên sau $11$ bước.
:::

::: answer chk:gdes-line-search
Ở đây $g = f'(1) = 2$ và $\lVert g \rVert^2 = 4$. Lần thử $t = 1$ cho $f(1 - 2) = 1$, lớn hơn $1 - \frac12 \cdot 1 \cdot 4 = -1$, nên bị loại. Lần thử $t = \frac12$ cho $f(0) = 0 \le 1 - \frac12 \cdot \frac12 \cdot 4 = 0$, nên được nhận, và $x_1 = 0$ là điểm cực tiểu. Với $L = 2$, cận là $\min(t_0, 2\beta(1 - c)/L) = \min(1, \frac14) = \frac14$, và cỡ bước được nhận $\frac12$ lớn hơn cận đó. Cỡ bước $\frac12$ cũng là cỡ bước lớn nhất $2(1 - c)/L$ mà phần 1 của mệnh đề bảo đảm.
:::

::: answer chk:gdes-projected
Hàm tăng trên $C$, vì điểm cực tiểu $-1$ của nó nằm ngoài $C$, nên điểm cực tiểu trên $C$ là $x^* = 0$, với $f'(0) = 1 \ne 0$. Điều kiện @eq:kkt-variational đúng: $f'(0) (y - 0) \ge 0$ với mọi $y \ge 0$. Tại $x = 0$, $P_C(0 - 1) = 0$, nên $G_1(0) = 0$ dù $f'(0) = 1$. Tại $x = 2$, $f'(2) = 3$ và $P_C(2 - 3) = 0$, nên $G_1(2) = 2 < 3 = f'(2)$. Bước chiếu đi từ $2$ đến $x^*$ trong một bước, và $\lvert G_1(x) \rvert \le \lvert f'(x) \rvert$ trong cả hai trường hợp.
:::

::: answer chk:gdes-practice
Ở đây $\mu = 1$ và $L = 100$. Theo @eq:gdes-stop-bounds, phép thử bảo đảm $f(x_k) - f^* \le \frac12 (10^{-3})^2 = 5 \cdot 10^{-7}$ và $\lVert x_k - x^* \rVert \le 10^{-3}$. Ma trận Hesse là $\mathrm{diag}(1, 100)$, nên phép co giãn Jacobi là $D = \mathrm{diag}(1, \frac{1}{10})$, và $DAD = I$. Với $x = Dz$, tức $z = (x, 10y)$, hàm đã co giãn là $h(z) = \frac12 (z_1^2 + z_2^2)$, với $\kappa = 1$. Phương pháp hạ gradient với $t = 1$ đưa mọi $z$ về $z - z = 0$, nên nó đến điểm cực tiểu trong một bước. Theo biến $x$, đây là @eq:gdes-scaled: $x - DD^{\mathsf T} \nabla f(x) = (x - x, \, y - 100y/100) = 0$.
:::

::: answer chk:gdes-link-c1
Viết $A = 0.1 I + 0.9 \, \mathbf{1} \mathbf{1}^{\mathsf T}$. Vectơ $\mathbf{1}$ là một vectơ riêng với trị riêng $0.1 + 0.9 \cdot 3 = 2.8$, và mọi vectơ trực giao với $\mathbf{1}$ là một vectơ riêng với trị riêng $0.1$. Mọi trị riêng đều dương, nên $A$ xác định dương. Đường chéo của $A$ là $I$, nên $\mathrm{diag}(A)^{-1} A = A$, với các trị riêng $2.8$, $0.1$ và $0.1$. Trị riêng lớn nhất lớn hơn $2$, nên ma trận lặp $I - A$ của phép lặp Jacobi có trị riêng $-1.8$. Phép lặp phân kỳ từ mọi điểm xuất phát mà sai số có thành phần khác không theo $\mathbf{1}$. Theo ngôn ngữ của chương này, cỡ bước $t = 1$ dài hơn $2/L = 2/2.8$. Phép lặp Gauss-Seidel hội tụ với mọi điểm xuất phát, theo @prop:itm-gauss-seidel-spd, vì $A$ đối xứng xác định dương.
:::

## Bài tập

::: solution exr:gdes-one-step
Gradient là $\nabla f = (2x, 8y)$, bằng $(2, 8)$ tại $(1, 1)$. Bước cho $(1 - 0.2, \, 1 - 0.8) = (0.8, 0.2)$, và $f$ giảm từ $5$ xuống $0.64 + 0.16 = 0.8$. Ma trận Hesse là $\mathrm{diag}(2, 8)$, nên $L = 8$. Cận của @prop:gdes-one-step là $5 - 0.1 \, (1 - 0.4) \cdot 68 = 0.92$, và thật vậy $0.8 \le 0.92$. Với $g = (2, 8)$ và ma trận Hesse $H$, tìm kiếm theo đường chính xác lấy $t = g^{\mathsf T} g / g^{\mathsf T} H g = 68/520 = 17/130 \approx 0.131$. Nó đạt $f = 5 - 68^2/(2 \cdot 520) = 36/65 \approx 0.554$.
:::

::: solution exr:gdes-largest-step
Gradient là $(x, 10y)$, nên $x_k = (1 - t)^k x_0$ và $y_k = (1 - 10t)^k y_0$. Cả hai tiến về $0$ với mọi điểm xuất phát khi và chỉ khi $\lvert 1 - t \rvert < 1$ và $\lvert 1 - 10t \rvert < 1$, tức là $0 < t < 0.2 = 2/L$. Với $t = 0.2$, tọa độ thứ nhất tiến về $0$, nhưng $y_k = (-1)^k y_0$ nhảy qua lại giữa $y_0$ và $-y_0$, và $f(x_k) \to 5 y_0^2$. Từ $(10, 1)$ giá trị tiến về $5$, như trong @fig:gdes-step-sizes. Với một điểm xuất phát có $y_0 = 0$, chỉ hệ số $1 - t$ có ý nghĩa, và mọi $t \in (0, 2)$ đều hội tụ.
:::

::: solution exr:gdes-ls-constant
Ở đây
$$ A^{\mathsf T} A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} , $$
có vết $3$ và định thức $1$, nên các trị riêng của nó là $(3 \pm \sqrt5)/2 = \varphi^{\pm 2}$. Theo @prop:gdes-least-squares-constants, $L = \varphi^2 \approx 2.618$, $\mu = \varphi^{-2} \approx 0.382$ và $\kappa = \varphi^4 \approx 6.854$. Các giá trị kỳ dị của $A$ là $\varphi$ và $\varphi^{-1}$, nên $\kappa(A) = \varphi^2$ và $\kappa = \kappa(A)^2$.
:::

::: solution exr:gdes-quadratic-steps
Vì $b = A x^*$, gradient là $\nabla f(x) = A(x - x^*)$, và $x_{k+1} - x^* = x_k - x^* - tA(x_k - x^*) = (I - tA)(x_k - x^*)$. Quy nạp cho công thức. Viết $x_0 - x^* = \sum_i c_i v_i$ với một cơ sở trực chuẩn gồm các vectơ riêng $v_i$. Khi đó
$$ x_k - x^* = \sum_{i=1}^n (1 - t\lambda_i)^k c_i v_i . $$
Đại lượng này tiến về $0$ với mọi $c$ khi và chỉ khi $\lvert 1 - t \lambda_i \rvert < 1$ với mọi $i$, tức là $0 < t\lambda_i < 2$. Vì $0 < \lambda_i \le L$, điều này nghĩa là $0 < t < 2/L$. Nếu $t > 2/L$ thì $1 - tL < -1$. Khi $x_0 - x^*$ có một thành phần khác không $c$ theo một vectơ riêng đơn vị của $L$, chuẩn $\lVert x_k - x^* \rVert \ge \lvert 1 - tL \rvert^k \lvert c \rvert$ tiến ra $\infty$.
:::

::: solution exr:gdes-optimal-step
1. Đặt $t_0 = 2/(\mu + L)$. Với $0 < t \le t_0$ ta có $t \le 1/\mu$, và $1 - t\mu \ge 1 - tL$ và $1 - t\mu \ge tL - 1$. Vậy $q(t) = 1 - t\mu$, một hàm giảm. Với $t \ge t_0$, cùng các phép so sánh cho $q(t) = tL - 1$, một hàm tăng. Vậy $q$ nhỏ nhất tại $t_0$, với $q(t_0) = 1 - 2\mu/(\mu + L) = (L - \mu)/(L + \mu) = (\kappa - 1)/(\kappa + 1)$.
2. Với các ký hiệu của @exr:gdes-quadratic-steps và $q = q(t_0)$, @prop:itm-quadratic cho
$$ f(x_k) - f^* = \frac12 \sum_i \lambda_i c_i^2 (1 - t_0 \lambda_i)^{2k} \le q^{2k} \cdot \frac12 \sum_i \lambda_i c_i^2 = q^{2k} \bigl( f(x_0) - f^* \bigr) . $$
3. Với dung sai $\varepsilon$, các số bước khoảng $\log(1/\varepsilon) / \bigl( -2 \log(1 - 1/\kappa) \bigr)$ và $\log(1/\varepsilon) / \bigl( 2 \log \frac{\kappa + 1}{\kappa - 1} \bigr)$. Khi $\kappa \to \infty$, $-\log(1 - 1/\kappa) \sim 1/\kappa$ và $\log \frac{\kappa + 1}{\kappa - 1} \sim 2/\kappa$, nên tỉ số tiến tới $2$. Với $\kappa = 10$, tỉ số của các lôgarit là $\log(11/9) / \log(10/9) \approx 1.90$, gần với $52/28 \approx 1.86$.
:::

::: solution exr:gdes-exact-worst
Ở đây $A = \mathrm{diag}(1, \kappa)$ và $g = \nabla f(\kappa, 1) = (\kappa, \kappa)$. Cỡ bước chính xác là
$$ t = \frac{g^{\mathsf T} g}{g^{\mathsf T} A g} = \frac{2\kappa^2}{\kappa^2 + \kappa^3} = \frac{2}{\kappa + 1} . $$
Khi đó $x_1 = \bigl( \kappa - \frac{2\kappa}{\kappa + 1}, \, 1 - \frac{2\kappa}{\kappa + 1} \bigr) = \frac{\kappa - 1}{\kappa + 1} (\kappa, -1)$. Ánh xạ $(x, y) \mapsto (x, -y)$ giữ nguyên $f$, và $f$ thuần nhất bậc $2$. Vậy bước từ $(\kappa, -1)$ là ảnh đối xứng của bước đầu tiên, và $x_k = q^k (\kappa, (-1)^k)$ với $q = (\kappa - 1)/(\kappa + 1)$. Do đó $f(x_k) = q^{2k} f(x_0)$, với $f^* = 0$: mọi bước đều đạt cận của @prop:gdes-exact-line-search. Từ $(1, 0)$ gradient là $(1, 0)$, cỡ bước là $t = 1$, và $x_1 = 0$. Từ $(0, 1)$ gradient là $(0, \kappa)$, cỡ bước là $\kappa^2/\kappa^3 = 1/\kappa$, và cũng có $x_1 = 0$. Trong cả hai trường hợp, gradient là một vectơ riêng của $A$.
:::

::: solution exr:gdes-box-two-steps
Gradient là $(x - 2, \, 4(y + \frac12))$ và ma trận Hesse là $\mathrm{diag}(1, 4)$, nên $L = 4$ và $t = \frac14$. Phép chiếu lên hình hộp cắt mỗi tọa độ về $[0, 1]$.

| $k$ | $x_k$ | $\nabla f(x_k)$ | $x_k - t \nabla f(x_k)$ | $f(x_k)$ |
| --- | --- | --- | --- | --- |
| $0$ | $(0, 1)$ | $(-2, 6)$ | $(0.5, -0.5)$ | $6.5$ |
| $1$ | $(0.5, 0)$ | $(-1.5, 2)$ | $(0.875, -0.5)$ | $1.625$ |
| $2$ | $(0.875, 0)$ | $(-1.125, 2)$ | $(1.15625, -0.5)$ | $1.1328$ |

Phép chiếu thứ ba cho $x_3 = (1, 0)$, với $f = 1$. Tại $x^* = (1, 0)$ gradient là $(-1, 2)$, và $x^* - t \nabla f(x^*) = (1.25, -0.5)$ chiếu trở về $(1, 0)$. Vậy $G_t(x^*) = 0$, và $x^*$ là điểm cực tiểu theo @exr:gdes-mapping-zero. Tại đó, vectơ $-\nabla f$ chỉ ra ngoài hình hộp ở cả hai cạnh hoạt động, như @eq:kkt-variational đòi hỏi.
:::

::: solution exr:gdes-mapping-zero
1. $G_t(x) = 0$ nghĩa là $x = P_C(y)$ với $y = x - t \nabla f(x)$. Theo phần 2 của @thm:cvxs-projection, một điểm $x \in C$ là $P_C(y)$ khi và chỉ khi $\langle y - x, z - x \rangle \le 0$ với mọi $z \in C$. Ở đây $y - x = -t \nabla f(x)$ với $t > 0$, nên điều kiện trở thành $\langle \nabla f(x), z - x \rangle \ge 0$ với mọi $z \in C$. Đó là @eq:kkt-variational. Theo các phần 2 và 3 của @thm:kkt-variational, điều kiện này đúng khi và chỉ khi $x$ cực tiểu hóa hàm lồi $f$ trên $C$. Câu trả lời không phụ thuộc vào $t$.
2. Vì $x \in C$, ta có $x = P_C(x)$. Vậy $t G_t(x) = P_C(x) - P_C(x - t \nabla f(x))$, và @prop:cvxs-nonexpansive cho $t \lVert G_t(x) \rVert \le \lVert t \nabla f(x) \rVert$.
:::

::: solution exr:gdes-pl-nonconvex
1. $f''(x) = 2 + 6 \cos 2x$ nhận giá trị trong $[-4, 8]$, và $f''(\pi/2) = -4 < 0$, nên $f$ không lồi. Vì $\lvert f'' \rvert \le 8$, định lý giá trị trung bình cho thấy $f'$ là $8$-Lipschitz. Đặt $s = 2x$, khi đó $f'(x) = s + 3 \sin s$. Với $0 < s \le \pi$ ta có $-3 \sin s \le 0 < s$, và với $s > \pi$ ta có $\lvert 3 \sin s \rvert \le 3 < s$. Vậy $f'(x) > 0$ khi $x > 0$, và $f'(x) < 0$ khi $x < 0$, vì $f'$ là hàm lẻ. Điểm tới hạn duy nhất là $0$, với $f(0) = 0 = f^*$, vì $f \ge x^2$.
2. Đặt $r(x) = f'(x)^2 / (2 f(x))$ với $x \ne 0$. Theo phần 1, hàm này liên tục và dương. Gần $0$, $f'(x) = 8x + O(x^3)$ và $f(x) = 4x^2 + O(x^4)$, nên $r(x) \to 8$. Khi $\lvert x \rvert \to \infty$, $f'(x) \sim 2x$ và $f(x) \sim x^2$, nên $r(x) \to 2$. Một hàm liên tục dương trên $\mathbb{R} \setminus \{0\}$ có giới hạn dương tại $0$ và tại $\pm\infty$ thì có cận dưới đúng dương $\mu$, và khi đó @eq:cvxf-pl đúng. Tính trên một lưới mịn cho giá trị nhỏ nhất $r \approx 0.1755$ tại $x \approx \pm 2.20$, nên $\mu = 0.175$ dùng được.
3. Chứng minh của @thm:gdes-strong-rate chỉ dùng @eq:cvxf-sufficient-decrease, điều cần tính $L$-trơn, và @eq:cvxf-pl. Cả hai đều đúng ở đây, nên $f(x_{k+1}) - f^* \le f(x_k) - f^* - \frac{1}{16} f'(x_k)^2 \le (1 - \mu/8) \bigl( f(x_k) - f^* \bigr)$. Do đó $f(x_k) \le (1 - 0.175/8)^k f(x_0) \approx 0.978^k f(x_0)$, và $\lvert x_k \rvert \le \sqrt{f(x_k)}$ cũng tiến về $0$ tuyến tính. Trong thực tế lần chạy nhanh hơn. Từ $x_0 = 3$, các bước đầu hạ $f$ chậm, từ $9.06$ xuống $7.05$, $6.71$ và $6.39$. Gần $0$, $f''(0) = 8 = L$, nên cỡ bước $1/8$ gần với một bước Newton ở đó, và $\lvert x_{10} \rvert < 10^{-17}$.
:::

::: solution exr:gdes-convex-rate-proof
Viết $g_j = \nabla f(x_j)$. Vì $Lt \le 1$, @prop:gdes-one-step cho $f(x_{j+1}) \le f(x_j) - t(1 - Lt/2) \lVert g_j \rVert^2 \le f(x_j) - \frac{t}{2} \lVert g_j \rVert^2$. Nói riêng, các giá trị không tăng. Tính lồi, tức @eq:cvxf-first-order với $y = x^*$, cho $f(x_j) \le f^* + \langle g_j, x_j - x^* \rangle$. Vậy
$$ f(x_{j+1}) \le f^* + \langle g_j, x_j - x^* \rangle - \frac{t}{2} \lVert g_j \rVert^2 = f^* + \frac{1}{2t} \bigl( \lVert x_j - x^* \rVert^2 - \lVert x_j - x^* - t g_j \rVert^2 \bigr) , $$
bằng cách khai triển bình phương. Vì $x_j - t g_j = x_{j+1}$, đây là bất đẳng thức cho một bước. Lấy tổng theo $j = 0, \dots, k-1$. Vế phải là một tổng rút gọn:
$$ \sum_{j=1}^{k} \bigl( f(x_j) - f^* \bigr) \le \frac{1}{2t} \bigl( \lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2 \bigr) \le \frac{\lVert x_0 - x^* \rVert^2}{2t} . $$
Các giá trị không tăng, nên vế trái ít nhất bằng $k \bigl( f(x_k) - f^* \bigr)$. Với $t = 1/L$ đây là @thm:gdes-convex-rate.
:::

::: solution exr:gdes-strong-rate-proof
Đặt $t = 2/(\mu + L)$, $x^+ = x - t \nabla f(x)$ và $g = \nabla f(x) - \nabla f(x^*) = \nabla f(x)$. Khi đó
$$ \lVert x^+ - x^* \rVert^2 = \lVert x - x^* \rVert^2 - 2t \langle g, x - x^* \rangle + t^2 \lVert g \rVert^2 . $$
Bất đẳng thức đã cho với $y = x^*$ chặn số hạng ở giữa, và
$$ \lVert x^+ - x^* \rVert^2 \le \Bigl( 1 - \frac{2t\mu L}{\mu + L} \Bigr) \lVert x - x^* \rVert^2 + t \Bigl( t - \frac{2}{\mu + L} \Bigr) \lVert g \rVert^2 . $$
Số hạng cuối bằng $0$ với $t$ của ta, và $1 - 4\mu L/(\mu + L)^2 = \bigl( (L - \mu)/(L + \mu) \bigr)^2$. Vậy $\lVert x^+ - x^* \rVert \le \frac{\kappa - 1}{\kappa + 1} \lVert x - x^* \rVert$, và quy nạp cho điều cần chứng minh. Chỉ dùng đạo hàm cấp một.
:::

::: solution exr:gdes-backtracking-proof
Viết $g_j = \nabla f(x_j)$. Theo @thm:gdes-backtracking, mỗi cỡ bước được nhận có $t_j \ge t_{\min}$, và điều kiện Armijo với $c = \frac12$ cho $f(x_{j+1}) \le f(x_j) - \frac{t_j}{2} \lVert g_j \rVert^2$. Vậy các giá trị không tăng. Như trong @exr:gdes-convex-rate-proof, tính lồi cho
$$ f(x_{j+1}) - f^* \le \frac{1}{2 t_j} D_j , \qquad D_j = \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 . $$
Bước này dùng điều kiện Armijo, không dùng $t_j \le 1/L$. Vế trái ít nhất bằng $0$, nên $D_j \ge 0$. Khi đó $t_j \ge t_{\min}$ cho $\frac{1}{2t_j} D_j \le \frac{1}{2 t_{\min}} D_j$. Bây giờ hệ số đứng trước $D_j$ như nhau với mọi $j$, và tổng các $D_j$ rút gọn thành $\lVert x_0 - x^* \rVert^2 - \lVert x_k - x^* \rVert^2$. Như trước, $k \bigl( f(x_k) - f^* \bigr) \le \lVert x_0 - x^* \rVert^2 / (2 t_{\min})$.
:::

::: solution exr:gdes-projected-rate-proof
1. Viết $g = \nabla f(x)$ và $y = x - tg$, nên $x^+ = P_C(y) = x - tG$. Có ba bất đẳng thức. Bổ đề giảm @eq:cvxf-descent cho $f(x^+) \le f(x) + \langle g, x^+ - x \rangle + \frac{L}{2} \lVert x^+ - x \rVert^2$. Tính lồi mạnh @eq:cvxf-strong-lower cho $f(x) \le f(z) + \langle g, x - z \rangle - \frac{\mu}{2} \lVert x - z \rVert^2$. Phần 2 của @thm:cvxs-projection cho $\langle y - x^+, z - x^+ \rangle \le 0$. Vì $y - x^+ = t(G - g)$, bất đẳng thức cuối nói rằng $\langle g, x^+ - z \rangle \le \langle G, x^+ - z \rangle$. Cộng hai bất đẳng thức đầu:
$$ f(x^+) \le f(z) + \langle g, x^+ - z \rangle + \frac{L}{2} \lVert x^+ - x \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 \le f(z) + \langle G, x^+ - z \rangle + \frac{L t^2}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x - z \rVert^2 . $$
Mà $\langle G, x^+ - z \rangle = \langle G, x - z \rangle - t \lVert G \rVert^2$ và $L t^2 / 2 = t/2$. Điều này cho điều cần chứng minh. Với $\mu = 0$ đó là @prop:gdes-gradient-mapping.
2. Lấy $x = x_k$ và $z = x^*$. Vì $f(x_{k+1}) \ge f^*$,
$$ 0 \le \langle G, x_k - x^* \rangle - \frac{t}{2} \lVert G \rVert^2 - \frac{\mu}{2} \lVert x_k - x^* \rVert^2 = \frac{1}{2t} \bigl( \lVert x_k - x^* \rVert^2 - \lVert x_{k+1} - x^* \rVert^2 \bigr) - \frac{\mu}{2} \lVert x_k - x^* \rVert^2 , $$
bằng cùng phép khai triển như trong @exr:gdes-convex-rate-proof. Nhân với $2t$: $\lVert x_{k+1} - x^* \rVert^2 \le (1 - \mu t) \lVert x_k - x^* \rVert^2 = (1 - \mu/L) \lVert x_k - x^* \rVert^2$.
:::

::: solution exr:gdes-cauchy
1. Phần tuyến tính $u - \theta \lVert \nabla u \rVert^2$ bằng không khi $\theta = u / \lVert \nabla u \rVert^2$. Tại một điểm có $\nabla u = 0$, công thức chia cho không, và phương pháp dừng. Một điểm như vậy có thể có $u > 0$: khi đó nó là một điểm tới hạn của $u$ mà không là nghiệm của phương trình nào. Với $F(x) = x^2 + 1$ trên $\mathbb{R}$, $u = (x^2 + 1)^2$ có $u'(0) = 0$ và $u(0) = 1$. Phương pháp hạ gradient trên một tổng bình phương có thể dừng tại một cực tiểu địa phương của $u$ mà không là nghiệm.
2. Ở đây $u = (x^2 - 2)^2$ và $u' = 4x(x^2 - 2)$, nên $\theta u' = u/u' = (x^2 - 2)/(4x)$. Bước là $x - (x^2 - 2)/(4x)$, còn phương pháp Newton cho $x^2 - 2 = 0$ lấy $x - (x^2 - 2)/(2x)$. Ánh xạ là $g(x) = 3x/4 + 1/(2x)$, và
$$ g(x) - \sqrt2 = \frac{(x - \sqrt2)(3x - \sqrt2)}{4x} . $$
Với $x > 0$, theo bất đẳng thức giữa các trung bình, $g(x) \ge 2\sqrt{3/8} = \sqrt{3/2}$. Vậy $x_k \ge \sqrt{3/2}$ khi $k \ge 1$. Với những $x$ như vậy, tỉ số $(3x - \sqrt2)/(4x) = \frac34 - \sqrt2/(4x)$ nằm trong $(0.46, 0.75)$. Vậy $\lvert x_{k+1} - \sqrt2 \rvert \le 0.75 \lvert x_k - \sqrt2 \rvert$, các điểm lặp hội tụ về $\sqrt2$, và tỉ số tiến tới $\frac34 - \frac14 = \frac12$.
3. $\nabla u = 2M^{\mathsf T}(Mx - c)$ và $\nabla^2 u = 2 M^{\mathsf T} M$. Vậy $L = 2\sigma_{\max}(M)^2$, $\mu = 2\sigma_{\min}(M)^2$ và $\kappa = \kappa(M)^2$, như trong @prop:gdes-least-squares-constants. Tìm kiếm theo đường chính xác hạ $u$ ít nhất bằng cỡ bước $1/L$ trên cùng tia. Vậy cận của @thm:gdes-strong-rate đúng: $u(x_k) \le (1 - 1/\kappa(M)^2)^k u(x_0)$, vì $u^* = 0$. Phương pháp chậm khi $M$ có điều kiện xấu, qua bình phương của $\kappa(M)$.
:::

::: solution exr:gdes-armijo-rule
1. Với $t \le 1/L$, @prop:gdes-one-step cho $f(x_k - t g_k) \le f(x_k) - t(1 - Lt/2) \lVert g_k \rVert^2 \le f(x_k) - \frac{t}{2} \lVert g_k \rVert^2$, nên điều kiện đúng. Các lần thử chia đôi cỡ bước, nên cỡ bước được nhận đầu tiên hoặc là $t_0$, hoặc lớn hơn một nửa của một cỡ bước bị loại, và một cỡ bước bị loại thì lớn hơn $1/L$. Vậy $t_k \ge \min(t_0, 1/(2L))$. Chỉ cần hữu hạn lần chia đôi để đưa $t_0$ xuống dưới $1/L$.
2. Với $t_{\min} = \min(t_0, 1/(2L))$, điều kiện cho $f(x_{k+1}) \le f(x_k) - \frac{t_{\min}}{2} \lVert g_k \rVert^2$. Lấy tổng theo $k = 0, \dots, N - 1$: $\frac{t_{\min}}{2} \sum_{k<N} \lVert g_k \rVert^2 \le f(x_0) - f(x_N) \le f(x_0) - \inf f$. Vậy chuỗi hội tụ, và $g_k \to 0$. Nếu $x_{k_j} \to \bar x$ thì $\nabla f(\bar x) = \lim_j g_{k_j} = 0$, vì $\nabla f$ liên tục.
3. Các giá trị không tăng, nên mọi $x_k$ nằm trong tập bị chặn $\{ f \le f(x_0) \}$. Mọi dãy con có một dãy con nữa hội tụ, và theo phần 2, giới hạn của nó là một điểm tới hạn. Với $f$ lồi, một điểm tới hạn là một điểm cực tiểu, nên giới hạn là $x^*$. Một dãy bị chặn mà mọi dãy con hội tụ đều có giới hạn $x^*$ thì hội tụ về $x^*$.
:::

::: solution exr:gdes-step-counts
Từ $(1, 1)$, $f(x_0) - f^* = (1 + \kappa)/2$. Với cỡ bước $1/L$, bước đầu tiên xóa $y$, và $f(x_k) = \frac12 (1 - 1/\kappa)^{2k}$. Với cỡ bước $2/(\mu + L)$, cả hai tọa độ được nhân với $\pm q$ với $q = (\kappa - 1)/(\kappa + 1)$, và $f(x_k) = q^{2k} (1 + \kappa)/2$. Số bước để $f < 10^{-6}$, và cận $\kappa \log \bigl( (f(x_0) - f^*)/\varepsilon \bigr)$ với lôgarit tự nhiên:

| $\kappa$ | cỡ bước $1/L$ | cỡ bước $2/(\mu + L)$ | cận |
| --- | --- | --- | --- |
| $10$ | $63$ | $39$ | $156$ |
| $100$ | $653$ | $444$ | $1774$ |
| $1000$ | $6558$ | $5008$ | $20\,032$ |

Số bước $653$ là số bước của `TestFixedKappa100`. Cận dùng hệ số $1 - 1/\kappa$ cho $f$, hệ số đúng với mọi hàm lồi mạnh $L$-trơn. Trên một hàm bậc hai, cỡ bước $1/L$ cho hệ số $(1 - 1/\kappa)^2$, nên nó cần khoảng một nửa số bước, và nó xóa ngay phần $\kappa/2$ của $f(x_0)$. Cỡ bước $2/(\mu + L)$ cho hệ số $q^2 \approx 1 - 4/\kappa$, gấp bốn lần tốc độ của cận, nhưng nó bắt đầu từ toàn bộ $f(x_0)$.
:::

::: solution exr:gdes-hilbert
Giá trị kỳ dị lớn nhất và nhỏ nhất của $H$ là $1.7519$ và $1.09 \cdot 10^{-13}$. Nhiễu có độ lớn tương đối $\lVert e \rVert / \lVert H \bar x \rVert = 0.01$. Với các hệ số lọc @eq:gdes-filter, sai số $\lVert x_k - \bar x \rVert$ là
$$ \begin{gathered} \sqrt{10} \approx 3.16 \ (k = 0) , \quad 1.23 \ (10) , \quad 0.542 \ (100) , \quad 0.339 \ (1000) , \\ 0.321 \ (10^4) , \quad 1.16 \ (10^5) , \quad 4.77 \ (10^6) . \end{gathered} $$
Sai số nhỏ nhất là $0.191$, tại $k = 2949$; `TestSemiconvergence` kiểm tra cùng các số đó. Hệ số lọc của $\sigma_i$ gần $1$ khi $k \sigma_i^2 / L \gg 1$, và gần $k \sigma_i^2 / L$ trước đó. Khi $k$ tăng, phép lặp trước hết khớp các thành phần của $\bar x$ theo các giá trị kỳ dị lớn. Về sau nó đến các giá trị kỳ dị nhỏ, nơi nhiễu bị chia cho $\sigma_i$. Giới hạn khi $k \to \infty$ là nghiệm bình phương tối thiểu $H^{-1} b$, với sai số khoảng $2.9 \cdot 10^{11}$. Dừng gần $k = 3000$ là một phép chính quy hóa, với số bước là tham số của nó.
:::

::: solution exr:gdes-lean-step
Khử mẫu, các mẫu khác không vì $L > 0$, rồi so sánh các đa thức.

```lean
import Mathlib

theorem descent_step (f g L : ℝ) (hL : 0 < L) :
    f - g * (g / L) + L / 2 * (g / L) ^ 2 = f - g ^ 2 / (2 * L) := by
  field_simp
  ring
```
:::
