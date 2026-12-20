---
title: Lời giải
source: content/N7-functional-analysis/03-bounded-operators/solutions.md
source_hash: "769135f8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bop-examples
1. $V x^2 = x^3/3$ và $M x^2 = x^3$. Để tính $K x^2$, giải $-u'' = x^2$ với $u(0) = u(1) = 0$. Khi đó $u = -x^4/12 + a x + b$ với $b = 0$ và $a = \frac1{12}$, nên $K x^2 = (x - x^4)/12$.
2. $S x = (0, 1, 2, 3, 0, \ldots)$, nên $S^* S x = x$. $S^* x = (2, 3, 0, \ldots)$, nên $S S^* x = (0, 2, 3, 0, \ldots)$.
3. Với $y < x$, $V f(x) - V f(y) = \int_y^x f = \int_0^1 \mathbb{1}_{[y, x]} f$. Theo bất đẳng thức Cauchy-Schwarz, giá trị tuyệt đối của nó không vượt quá $\lVert \mathbb{1}_{[y, x]} \rVert \, \lVert f \rVert = \sqrt{x - y} \, \lVert f \rVert$. Vậy $V f$ liên tục đều.
:::

::: answer chk:bop-norm
1. Ma trận đường chéo biến $(x_1, x_2)$ thành $(3 x_1, -4 x_2)$, nên chuẩn của nó không vượt quá $4$, và $e_2$ cho giá trị $4$. Với hàng, $|x_1 + 2 x_2 + 2 x_3| \le 3 \lVert x \rVert_2$ theo bất đẳng thức Cauchy-Schwarz, với đẳng thức tại $x = (1, 2, 2)/3$. Vậy chuẩn của nó là $3$, chuẩn Euclid của hàng.
2. $|2 - x| \le 2$ trên $[0, 1]$, và $|2 - x| > 2 - c$ trên $[0, c)$ với mỗi $c > 0$, nên $\lVert g \rVert_\infty = 2$. Theo @prop:bop-mult-norm, $\lVert M_g \rVert = 2$. Với $f \ne 0$, $(2 - x)^2 f(x)^2 < 4 f(x)^2$ tại mọi nơi có $x > 0$ và $f(x) \ne 0$, một tập có độ đo dương. Vậy $\lVert M_g f \rVert < 2 \lVert f \rVert$.
3. $\lVert T_y x \rVert = |\varphi(x)| \, \lVert y \rVert$. Lấy cận trên đúng theo $\lVert x \rVert \le 1$.
:::

::: answer chk:bop-inverse
1. Với $\lambda = 1$ và $g = e^x$, $f(x) = e^x + \int_0^x e^{x - y} e^y \, dy = (1 + x) e^x$. Kiểm tra: $V f(x) = \int_0^x (1 + y) e^y \, dy = x e^x$, và $f - V f = e^x$.
2. Có. $M + 2 I = M_g$ với $g(x) = x + 2 \ge 2$. Theo @exr:bop-mult-range nghịch đảo của nó là $M_{1/(x + 2)}$, và theo @prop:bop-mult-norm chuẩn của nghịch đảo là $\lVert 1/(x + 2) \rVert_\infty = \frac12$.
3. $\lVert \lambda V \rVert = 2 |\lambda|/\pi$ theo @ex:bop-volterra-norm, và giá trị này nhỏ hơn $1$ khi và chỉ khi $|\lambda| < \pi/2$. Với $|\lambda|$ lớn hơn, ta cần chặn trên của các lũy thừa $V^n$.
:::

::: answer chk:bop-dual
1. Phiếm hàm là $\varphi_b$ với $b = (1, -2, 3, 0, \ldots)$. Chuẩn của nó là $\lVert b \rVert_\infty = 3$ trên $\ell^1$, $\lVert b \rVert_2 = \sqrt{14}$ trên $\ell^2$ và $\lVert b \rVert_1 = 6$ trên $c_0$.
2. Ở đây $b_k = 2^{-k}$. Trên $\ell^1$ chuẩn là $\lVert b \rVert_\infty = \frac12$, đạt tại $e_1$. Trên $\ell^2$ chuẩn là $(\sum_k 4^{-k})^{1/2} = 1/\sqrt3$, đạt tại $x = b/\lVert b \rVert_2$. Trên $c_0$ chuẩn là $\lVert b \rVert_1 = 1$, và nó không đạt được: $\sum_k 2^{-k} x_k = 1$ với $|x_k| \le 1$ buộc $x_k = 1$ với mọi $k$.
3. Ở bước cuối: $c_{00}$ trù mật trong $\ell^p$ với $p < \infty$. Trong $\ell^\infty$ dãy $(1, 1, \ldots)$ có khoảng cách $1$ tới $c_{00}$.
:::

::: answer chk:bop-measures
1. Độ đo là $\delta_0 + \delta_{1/2} + \delta_1$, có biến phân toàn phần $3$. Vậy chuẩn là $3$, và $u = 1$ đạt giá trị đó.
2. Độ đo là $x \, dx - \delta_1$. Hai phần kỳ dị lẫn nhau, nên chuẩn là $\int_0^1 x \, dx + 1 = \frac32$. Chuẩn không đạt được: một $u$ với $|u| \le 1$ và giá trị $\frac32$ cần $u = 1$ hầu khắp nơi và $u(1) = -1$, và không có $u$ liên tục nào như vậy.
3. Từ $-|u| \le u \le |u|$ và tính dương, $|f(u)| \le f(|u|)$. Từ $|u| \le \lVert u \rVert_\infty \cdot 1$, $f(|u|) \le \lVert u \rVert_\infty f(1)$. Vậy $\lVert f \rVert \le f(1)$, và $u = 1$ cho đẳng thức.
:::

::: answer chk:bop-kernel-range
1. $\ker S^* = \{ t e_1 : t \in \mathbb{R} \}$, và ảnh là $\ell^2$, vì $S^* (S x) = x$. Cả hai đều đóng.
2. $F = x^{1/2}$ liên tục tuyệt đối với $F(0) = 0$, nhưng $F'(x)^2 = 1/(4x)$ không khả tích. Vậy $F' \notin L^2$, và $x^{1/2}$ không thuộc ảnh. Với $x^{3/4}$, $F'(x)^2 = \frac{9}{16} x^{-1/2}$ khả tích, nên $x^{3/4} = V(\frac34 x^{-1/4})$ thuộc ảnh.
3. $M + I = M_{x + 1}$, và $|x + 1| \ge 1$, nên $\lVert (M + I) f \rVert \ge \lVert f \rVert$, với $c = 1$. $M - \frac12 I = M_{x - 1/2}$ không bị chặn dưới: với $f_n = \sqrt{n} \, \mathbb{1}_{[1/2, 1/2 + 1/n]}$, $\lVert f_n \rVert = 1$ và $\lVert (M - \frac12 I) f_n \rVert^2 = n \int_0^{1/n} t^2 \, dt = 1/(3 n^2)$.
:::

::: answer chk:bop-isometry
1. Ánh xạ $P$ tuyến tính, nó chỉ thay đổi thứ tự các số hạng, nên nó bảo toàn chuẩn, và $P^2 = I$, nên nó là toàn ánh. Theo đẳng thức phân cực nó bảo toàn tích trong. Vậy $P$ là unita.
2. Không. $S^* e_1 = 0$, trong khi $\lVert e_1 \rVert = 1$.
3. $\langle f, u_1 \rangle = \frac12$. $\langle f, u_2 \rangle = \sqrt2 \int_0^{1/2} \cos(2\pi x) \, dx = 0$. $\langle f, u_3 \rangle = \sqrt2 \int_0^{1/2} \sin(2\pi x) \, dx = \sqrt2 \cdot 2/(2\pi) = \sqrt2/\pi$.
:::

## Bài tập

::: solution exr:bop-mult-square
$\lVert g \rVert_\infty = 1$, nên $\lVert M_g \rVert = 1$ theo @prop:bop-mult-norm. Với $f \ne 0$, $x^4 f(x)^2 < f(x)^2$ tại mọi nơi có $0 < x < 1$ và $f(x) \ne 0$, nên $\lVert M_g f \rVert < \lVert f \rVert$. Với $f = 1$, $\lVert M_g 1 \rVert^2 = \int_0^1 x^4 \, dx = \frac15$, nên tỉ số là $1/\sqrt5 \approx 0.447$. Với $f_n$, $\lVert f_n \rVert = 1$ và
$$ \lVert M_g f_n \rVert^2 = n \int_{1 - 1/n}^1 x^4 \, dx = \frac{n}{5} \Big( 1 - \big( 1 - \tfrac1n \big)^5 \Big) \ge \big( 1 - \tfrac1n \big)^4 . $$
Vậy tỉ số ít nhất là $(1 - 1/n)^2$, và nó dần tới $1$.
:::

::: solution exr:bop-volterra-small
$V^2 1 = x^2/2$, $V^3 1 = x^3/6$ và $V^2 x = V(x^2/2) = x^3/6$. Khi đó $\lVert V^3 1 \rVert^2 = \int_0^1 x^6/36 \, dx = \frac1{252}$, nên $\lVert V^3 1 \rVert = 1/\sqrt{252} \approx 0.0630$. Vì $\lVert 1 \rVert = 1$, giá trị này nằm dưới chặn trên $1/3! \approx 0.167$. Chặn trên tốt hơn $1/(2! \sqrt{30}) \approx 0.0913$ của @prop:bop-volterra-powers gần hơn.
:::

::: solution exr:bop-functional-norm
Độ đo là $\nu = \delta_0 + \delta_1 - 2 m$, với $m$ là độ đo Lebesgue. Ba phần kỳ dị lẫn nhau, nên $\lVert f \rVert = |\nu|([0, 1]) = 1 + 1 + 2 = 4$. Chuẩn không đạt được: giá trị $4$ với $|u| \le 1$ cần $u(0) = u(1) = 1$ và $u = -1$ hầu khắp nơi, và không có $u$ liên tục nào như vậy. Đặt $u = -1$ trên $[\delta, 1 - \delta]$, $u(0) = u(1) = 1$, và $u$ tuyến tính trên $[0, \delta]$ và trên $[1 - \delta, 1]$. Hai mảnh tuyến tính có tích phân $0$, nên $\int_0^1 u = -(1 - 2\delta)$, và $f(u) = 2 + 2 (1 - 2\delta) = 4 - 4\delta$. Với $\delta = 0.02$ giá trị này là $3.92$.
:::

::: solution exr:bop-matrix-norm
$A^{\mathsf{T}} A$ có các hàng $(1, 2)$ và $(2, 5)$, với các trị riêng $3 \pm 2\sqrt2 = (1 \pm \sqrt2)^2$. Vậy $\lVert A \rVert = 1 + \sqrt2 \approx 2.414$. Với chuẩn max, $\lVert A x \rVert_\infty \le \max(|x_1| + 2|x_2|, |x_2|) \le 3 \lVert x \rVert_\infty$, và $x = (1, 1)$ cho $3$: chuẩn là tổng hàng lớn nhất $3$. Với $\lVert \cdot \rVert_1$, $\lVert A x \rVert_1 \le |x_1| + 3 |x_2| \le 3 \lVert x \rVert_1$, và $x = e_2$ cho $3$: chuẩn là tổng cột lớn nhất $3$.
:::

::: solution exr:bop-dual-c
1. $|f_a(x)| \le |a_0| \, |\lim x| + \sum_{k \ge 1} |a_k| |x_k| \le \lVert a \rVert_1 \lVert x \rVert_\infty$. Để có chặn dưới, cố định $n$, và đặt $x = (\operatorname{sgn} a_1, \dots, \operatorname{sgn} a_n, \operatorname{sgn} a_0, \operatorname{sgn} a_0, \ldots)$. Khi đó $\lim x = \operatorname{sgn} a_0$ và $f_a(x) \ge |a_0| + \sum_{k \le n} |a_k| - \sum_{k > n} |a_k|$, dần tới $\lVert a \rVert_1$.
2. Thu hẹp của $f$ lên $c_0$ là $\varphi_b$ với một $b \in \ell^1$ nào đó, với $b_k = f(e_k)$ (@thm:bop-dual-ell1, @exr:nsp-dual-c0). Đặt $a_k = b_k$ với $k \ge 1$ và $a_0 = f(\mathbf{1}) - \sum_{k \ge 1} b_k$. Với $x = L \mathbf{1} + y$, trong đó $L = \lim x$,
$$ f(x) = L f(\mathbf{1}) + \sum_{k \ge 1} b_k (x_k - L) = L a_0 + \sum_{k \ge 1} a_k x_k = f_a(x) . $$
Nếu $f = f_a$, thì $a_k = f(e_k)$ với $k \ge 1$ và $a_0 = f(\mathbf{1}) - \sum_{k \ge 1} a_k$, nên $a$ là duy nhất.
3. Hai không gian không đẳng cự đẳng cấu có thể có các không gian đối ngẫu đẳng cự đẳng cấu. Vậy không gian đối ngẫu không xác định được không gian ban đầu.
:::

::: solution exr:bop-resolvent-lambda
Theo @prop:bop-volterra-powers, $\lambda^n V^n$ có nhân $\lambda^n (x - y)^{n-1}/(n - 1)!$ trên $y < x$. Một tổng các toán tử tích phân có nhân là tổng các nhân, và quy nạp theo $N$ cho khẳng định. Với $f - 2 V f = x$, @thm:bop-volterra-inverse với $\lambda = 2$ cho
$$ f(x) = x + 2 \int_0^x e^{2(x - y)} y \, dy = x + \Big( \frac{e^{2x} - 1}{2} - x \Big) = \frac{e^{2x} - 1}{2} . $$
Kiểm tra: $F = V f = (e^{2x} - 1)/4 - x/2$ có $F(0) = 0$, và $F' = f$ và $x + 2 F = (e^{2x} - 1)/2$ khớp nhau.
:::

::: solution exr:bop-schur-hilbert-kernel
Nhân $1/(x + y)$ dương và đối xứng. Theo tích phân đã cho, $\int_0^\infty y^{-1/2}/(x + y) \, dy = \pi x^{-1/2}$, nên cả hai điều kiện của @prop:bop-schur thỏa mãn với $\alpha = \beta = \pi$. Vậy $\lVert T \rVert \le \pi$. Đây là dạng liên tục của bất đẳng thức Hilbert, và $\pi$ một lần nữa là hằng số tốt nhất.
:::

::: solution exr:bop-mult-range
1. Nếu $|g| \ge c$, thì $1/g \in L^\infty$, và $M_{1/g} M_g = M_g M_{1/g} = I$. Ngược lại, đặt $R = M_g^{-1}$. Khi đó $\lVert f \rVert = \lVert R M_g f \rVert \le \lVert R \rVert \, \lVert M_g f \rVert$. Cho $0 < c < 1/\lVert R \rVert$ và $A = \{ |g| < c \}$. Nếu $m(A) > 0$, thì $f = \mathbb{1}_A$ cho $\lVert M_g f \rVert \le c \lVert f \rVert < \lVert f \rVert / \lVert R \rVert$, điều này sai. Vậy $|g| \ge c$ hầu khắp nơi.
2. Nếu $g \ne 0$ hầu khắp nơi, $g f = 0$ buộc $f = 0$ hầu khắp nơi. Nếu $Z = \{ g = 0 \}$ có độ đo dương, thì $M_g \mathbb{1}_Z = 0$. Về tính trù mật, đặt $A_n = \{ |g| \ge 1/n \}$ và $u \in L^2[0, 1]$. Khi đó $u \mathbb{1}_{A_n} = M_g (u \mathbb{1}_{A_n}/g)$, và $|u \mathbb{1}_{A_n}/g| \le n |u|$. Các tập $A_n$ tăng tới một tập có độ đo đầy, nên $\lVert u - u \mathbb{1}_{A_n} \rVert \to 0$ theo định lý hội tụ đơn điệu.
3. Ảnh là $\{ u : u/(x - \frac12) \in L^2[0, 1] \}$. Nó trù mật theo phần 2. Nó không chứa $1$, vì $1/(x - \frac12)^2$ không khả tích gần $\frac12$. Một không gian con trù mật không phải là toàn bộ không gian thì không đóng.
:::

::: solution exr:bop-weighted-shift
1. $\lVert T x \rVert_2^2 = \sum_k w_k^2 x_k^2 \le \sup_k w_k^2 \lVert x \rVert_2^2$, và $T e_k = w_k e_{k+1}$ cho $\lVert T \rVert \ge |w_k|$. Ngoài ra $T^n e_k = w_k w_{k+1} \cdots w_{k+n-1} e_{k+n}$. Vậy $T^n$ lại là một phép dịch có trọng số, dịch $n$ vị trí, với các tích này làm trọng số, và cùng lập luận cho chuẩn của nó.
2. Với $w_k = 1/k$ tích là $1/(k (k + 1) \cdots (k + n - 1))$, lớn nhất tại $k = 1$, ở đó nó bằng $1/n!$. Vậy $\sum_n \lVert \lambda^n T^n \rVert \le e^{|\lambda|}$, và @prop:cmap-neumann cho thấy $I - \lambda T$ khả nghịch.
3. $(I - \lambda T)^{-1} e_1 = \sum_n \lambda^n T^n e_1 = \sum_{n \ge 0} (\lambda^n/n!) e_{n+1}$, tức là dãy $(1, \lambda, \lambda^2/2!, \lambda^3/3!, \ldots)$. Kiểm tra: nếu $y_{n+1} = \lambda^n/n!$, thì $\lambda (T y)_{n+1} = \lambda \cdot \frac1n \cdot \lambda^{n-1}/(n - 1)! = y_{n+1}$ với $n \ge 1$, nên $y - \lambda T y = e_1$.
:::

::: solution exr:bop-unbounded-functional
1. $|f(x_n)| = n$ trong khi $\lVert x_n \rVert = 1$, nên không có $C$ nào thỏa mãn $|f(x)| \le C \lVert x \rVert$ với mọi $x$.
2. Cho $z \in X$, và đặt $v_n = x_n/n$. Khi đó $f(v_n) = 1$ và $\lVert v_n \rVert = 1/n$. Các vectơ $z - f(z) v_n$ nằm trong $\ker f$ và dần tới $z$. Vậy $\ker f$ trù mật. Nó không phải là toàn bộ $X$, vì $f(x_1) = 1$, nên nó không đóng.
:::

::: solution exr:bop-k-norm
Hàm $u = \sin(\pi x)/\pi^2$ là nghiệm của $-u'' = \sin(\pi x)$ với $u(0) = u(1) = 0$. Hiệu của hai nghiệm của bài toán này là hàm tuyến tính và bằng $0$ tại hai đầu mút, nên nó bằng $0$. Vì $K f$ là nghiệm của bài toán với $f = \sin(\pi x)$ (Mục 3.1), $K \sin(\pi x) = \sin(\pi x)/\pi^2$. Nhân của $K$ dương và đối xứng, nên @prop:bop-schur áp dụng được với $p = q = \sin(\pi x)$ và $\alpha = \beta = 1/\pi^2$. Vậy $\lVert K \rVert \le 1/\pi^2$, và $f = \sin(\pi x)$ cho đẳng thức. Chặn trên $1/\sqrt{90} \approx 0.1054$ lớn hơn $1/\pi^2 \approx 0.1013$ khoảng $4\%$.
:::

::: solution exr:bop-hardy
1. Nhân bằng $1/x$ với $y < x$ và bằng $0$ trong trường hợp còn lại. Khi đó $\int_0^x x^{-1} y^{-1/2} \, dy = 2 x^{-1/2}$ và $\int_y^\infty x^{-1} x^{-1/2} \, dx = 2 y^{-1/2}$. Vậy $\alpha = \beta = 2$, và $\lVert P \rVert \le 2$.
2. $\lVert f_\varepsilon \rVert^2 = \int_1^\infty x^{-1-2\varepsilon} \, dx = 1/(2\varepsilon)$. Với $x \ge 1$,
$$ P f_\varepsilon(x) = \frac1x \int_1^x y^{-1/2-\varepsilon} \, dy = \frac{x^{-1/2-\varepsilon} - x^{-1}}{\frac12 - \varepsilon} . $$
Hàm $x^{-1}$ trên $[1, \infty)$ có chuẩn $1$. Theo bất đẳng thức tam giác, $\lVert P f_\varepsilon \rVert \ge (1/\sqrt{2\varepsilon} - 1)/(\frac12 - \varepsilon)$. Vậy $\lVert P f_\varepsilon \rVert / \lVert f_\varepsilon \rVert \ge (1 - \sqrt{2\varepsilon})/(\frac12 - \varepsilon)$, dần tới $2$ khi $\varepsilon \to 0$. Vậy $\lVert P \rVert = 2$.
:::

::: solution exr:bop-bounded-below-open
1. $\lVert A x \rVert \ge \lVert T x \rVert - \lVert (T - A) x \rVert \ge (c - \lVert A - T \rVert) \lVert x \rVert$. Vậy hình cầu bán kính $c$ tâm $T$ gồm các toán tử bị chặn dưới.
2. $\lVert (S - \lambda I) x \rVert \ge \lVert S x \rVert - |\lambda| \, \lVert x \rVert = (1 - |\lambda|) \lVert x \rVert$. Vì $|\lambda| < 1$, $v \in \ell^2$ và $v \ne 0$. Đặt $y = (S - \lambda I) x$, khi đó $y_1 = -\lambda x_1$ và $y_{k + 1} = x_k - \lambda x_{k + 1}$. Tổng $\sum_k y_k \lambda^{k - 1}$ hội tụ tuyệt đối, và vì các số hạng ở giữa triệt tiêu nhau, nó bằng $-\lambda x_1 + \sum_{k \ge 1} (x_k \lambda^k - x_{k + 1} \lambda^{k + 1}) = 0$. Vì $v_k = \overline{\lambda}^{k - 1}$, tổng này là tích vô hướng của $y$ và $v$, nên $y$ trực giao với $v$. Theo @thm:bop-closed-range ảnh là đóng. Nó không chứa $v$, vì $\langle v, v \rangle \ne 0$.
3. $S - \lambda I = -\lambda (I - S/\lambda)$ và $\lVert S/\lambda \rVert = 1/|\lambda| < 1$. Vậy @prop:cmap-neumann cho thấy nó khả nghịch.
:::

::: solution exr:bop-dual-c0-attain
1. Nếu chỉ $a_1, \dots, a_n$ có thể khác không, thì các dấu của $a_1, \dots, a_n$ tiếp theo là các số không cho giá trị $\lVert a \rVert_1$. Ngược lại, cho $\lVert x \rVert_\infty \le 1$ và $\varphi_a(x) = \lVert a \rVert_1$. Khi đó $\sum_k (|a_k| - a_k x_k) = 0$ với mỗi số hạng ít nhất bằng $0$, nên $|x_k| = 1$ tại mọi chỗ có $a_k \ne 0$. Vì $x_k \to 0$, chỉ có hữu hạn $a_k$ khác không.
2. Nếu $|b_k| = \lVert b \rVert_\infty$, thì $x = (\operatorname{sgn} b_k) e_k$ đạt chuẩn. Ngược lại, cho $b \ne 0$, $\lVert x \rVert_1 \le 1$ và $\varphi_b(x) = \lVert b \rVert_\infty$. Khi đó $\lVert b \rVert_\infty \le \sum_k |b_k| |x_k| \le \lVert b \rVert_\infty \sum_k |x_k| \le \lVert b \rVert_\infty$. Vậy $|b_k| = \lVert b \rVert_\infty$ tại mọi chỗ có $x_k \ne 0$, và có một $x_k \ne 0$.
3. Với $b \ne 0$, đặt $x_k = \operatorname{sgn}(b_k) |b_k|^{q-1}/\lVert b \rVert_q^{q-1}$, vectơ thử trong chứng minh của @thm:bop-dual-ellp. Vì $(q - 1) p = q$, $\lVert x \rVert_p = \lVert b \rVert_q^{q/p - q + 1} = 1$, và $\varphi_b(x) = \lVert b \rVert_q^q/\lVert b \rVert_q^{q-1} = \lVert b \rVert_q$.
:::

::: solution exr:bop-riesz-1909
1. Trong một tổng Riemann-Stieltjes $\sum_i u(t_i) (\alpha(x_i) - \alpha(x_{i-1}))$ chỉ các khoảng có đầu mút $\frac12$ cho các số hạng khác $0$. Nếu $\frac12 = x_j$, các số hạng này có tổng $u(t_j) - u(t_{j+1})$. Các điểm đánh dấu $t_j$ và $t_{j+1}$ cách $\frac12$ không quá đường kính phân hoạch, nên tổng này dần tới $0$ theo tính liên tục của $u$. Nếu $\frac12$ không phải là một điểm của phân hoạch, tổng bằng $0$. Vậy tích phân bằng $0$. Phân hoạch $0 < \frac12 < 1$ cho biến phân $2$, và không phân hoạch nào cho nhiều hơn. Vậy $\alpha$ không được xác định bởi phiếm hàm, và đẳng thức $V_a^b(\alpha) = \lVert f \rVert$ cần phép chuẩn hóa của Mục 3.5.
2. Theo @prop:bv-smooth-integrator, $\int_0^1 u \, d\alpha = \int_0^1 u \, \alpha' = \int_0^1 u w$. Theo @prop:bv-lipschitz, $V_0^1(\alpha) = \int_0^1 |w|$. Phiếm hàm có mật độ $w$, nên chuẩn của nó là $\int_0^1 |w|$ (@prop:radn-density-parts).
3. Theo tính tuyến tính, các mômen xác định $\Lambda$ trên các đa thức. Các đa thức trù mật trong $C[0, 1]$ theo định lý Weierstrass (@thm:sw-weierstrass), và $\Lambda$ liên tục. Vậy hai phiếm hàm có cùng các mômen thì bằng nhau. Với $\Lambda(u) = \int_0^1 u - u(\frac12)$, các mômen là $\Lambda(x^k) = 1/(k + 1) - 2^{-k}$. Mômen cấp $0$ bằng $0$.
:::

::: solution exr:bop-schur-1911
1. $\lVert a \rVert_2^2 = \sum_k k^{-1-\varepsilon} \le 1 + \int_1^\infty x^{-1-\varepsilon} \, dx = 1 + 1/\varepsilon$.
2. Với $x \in [i, i + 1]$ và $y \in [j, j + 1]$, $x^{-s} \le i^{-s}$, $y^{-s} \le j^{-s}$ và $x + y \ge i + j - 1$. Vậy mỗi số hạng $a_i a_j/(i + j - 1)$ ít nhất bằng tích phân của $x^{-s} y^{-s} (x + y)^{-1}$ trên hình vuông đơn vị $[i, i + 1] \times [j, j + 1]$. Các hình vuông này phủ $[1, \infty)^2$.
3. Với $y = x t$, tích phân trong là $x^{-s} \int_{1/x}^\infty t^{-s}/(1 + t) \, dt$. Vì $\int_0^{1/x} t^{-s}/(1 + t) \, dt \le \int_0^{1/x} t^{-s} \, dt = x^{s-1}/(1 - s)$, tích phân kép ít nhất bằng
$$ I(s) \int_1^\infty x^{-2s} \, dx - \frac{1}{1 - s} \int_1^\infty x^{-1-s} \, dx = \frac{I(s)}{\varepsilon} - \frac{1}{s (1 - s)} . $$
4. Theo các phần 1 đến 3,
$$ \lVert H \rVert \ge \frac{\langle H a, a \rangle}{\lVert a \rVert_2^2} \ge \frac{I(s)/\varepsilon - 1/(s (1 - s))}{1 + 1/\varepsilon} = \frac{I(s) - \varepsilon/(s (1 - s))}{1 + \varepsilon} . $$
Với $\frac14 \le s \le \frac34$, hàm dưới dấu tích phân của $I$ không vượt quá $(t^{-1/4} + t^{-3/4})/(1 + t)$, một hàm khả tích, nên $I$ liên tục tại $\frac12$ theo định lý hội tụ bị trội. Với $t = r^2$, $I(\frac12) = 2 \int_0^\infty dr/(1 + r^2) = \pi$. Khi $s \to \frac12$, $\varepsilon \to 0$ và chặn dưới dần tới $\pi$. Cùng với @thm:bop-hilbert-inequality, $\lVert H \rVert = \pi$.
:::

::: solution exr:bop-compute
`Norm` với $\tau = 10^{-12}$ trên các ma trận con góc của `Hilbert` cho các giá trị sau.

| $n$ | $\lVert H_n \rVert$ | $\pi - \lVert H_n \rVert$ | $(\pi - \lVert H_n \rVert) \log n$ |
|---|---|---|---|
| 10 | $1.7519197$ | $1.38967$ | $3.200$ |
| 100 | $2.1826961$ | $0.95890$ | $4.416$ |
| 1000 | $2.4431516$ | $0.69844$ | $4.825$ |
| 2000 | $2.5013338$ | $0.64026$ | $4.867$ |

Hiệu này giảm chậm hơn mọi lũy thừa của $n$. Trong miền này nó gần với $5/\log n$. Nếu xu hướng này tiếp tục, một hiệu bằng $0.1$ sẽ cần $n$ cỡ $e^{50}$. Phương pháp lũy thừa vẫn hội tụ nhanh, vì tỉ số $(\sigma_2/\sigma_1)^2$ bằng $0.04$ tại $n = 10$ và $0.26$ tại $n = 1000$.

Với các ma trận của @alg:bop-discretize, các giá trị như sau.

| $n$ | $V$ | $K$ |
|---|---|---|
| 10 | $0.6353102$ | $0.1021586$ |
| 100 | $0.6366067$ | $0.1013295$ |
| 1000 | $0.6366196$ | $0.1013213$ |
| giới hạn | $2/\pi = 0.6366198$ | $1/\pi^2 = 0.1013212$ |

Các giá trị của $V$ tăng tới $2/\pi$ từ bên dưới, đúng như chặn trên $\lVert P V P \rVert \le \lVert V \rVert$ đòi hỏi. Các giá trị của $K$ giảm tới $1/\pi^2$ từ bên trên, với các sai số $8.4 \cdot 10^{-4}$, $8.3 \cdot 10^{-6}$ và $8.3 \cdot 10^{-8}$. Mỗi sai số bằng khoảng $1/100$ sai số trước đó, nên nó có cấp $h^2$.
:::

::: solution exr:bop-lean
Trong Mathlib, `E →L[ℝ] F` là không gian các ánh xạ tuyến tính bị chặn, với chuẩn toán tử `ContinuousLinearMap.opNorm`. Bổ đề `le_opNorm` là chặn trên định nghĩa của nó. Một phiếm hàm `f : StrongDual ℝ E` là một ánh xạ `E →L[ℝ] ℝ`, nên cùng bổ đề đó áp dụng được.

```lean
import Mathlib.Analysis.Normed.Operator.Basic

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

example (T : E →L[ℝ] F) (x : E) : ‖T x‖ ≤ ‖T‖ * ‖x‖ :=
  T.le_opNorm x

example (f : StrongDual ℝ E) (x : E) : ‖f x‖ ≤ ‖f‖ * ‖x‖ :=
  f.le_opNorm x
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
