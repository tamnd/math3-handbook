---
title: "Lời giải"
source: content/N7-functional-analysis/10-compact-spectral-theorem/solutions.md
source_hash: "79756538"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cst-examples
1. Với $\lambda = 0$ các nghiệm là $u = c_0 + c_1 x$, và các điều kiện cho $c_0 = 0$ và $c_1 = 0$. Với $\lambda = -\nu^2 < 0$, điều kiện $u(0) = 0$ cho $u = c \sinh(\nu x)$, và $u'(1) = c \nu \cosh\nu = 0$ cho $c = 0$. Với $\lambda = \omega^2 > 0$, ta có $u = c \sin(\omega x)$ và $u'(1) = c \omega \cos\omega = 0$. Vậy $\omega = (n - \frac12) \pi$, và các trị riêng là $\lambda = (n - \frac12)^2 \pi^2$ với các nghiệm $\sin((n - \frac12) \pi x)$, $n \ge 1$.
2. Không. Theo @prop:cst-string, $u = \lambda K u$ với $\lambda \ne 0$ đúng khi $-u'' = \lambda u$. Ở đây $-u'' = \pi^2 \sin(\pi x) + 4 \pi^2 \sin(2 \pi x)$, và hàm này không là bội của $u$. Ngoài ra $K u \ne 0$, vì $-(K u)'' = u \ne 0$. Vậy $K u$ không là bội của $u$.
3. Ta có $4/\pi^3 - \frac18 = 0.004006$. Tại $x = \frac12$, $\sin(n \pi/2)$ lần lượt là $1, -1, 1, \ldots$ với $n = 1, 3, 5, \ldots$, nên chuỗi là $\frac{4}{\pi^3} (1 - \frac{1}{27} + \frac{1}{125} - \cdots)$. Các số hạng của nó đan dấu và giảm về môđun, nên tổng nằm giữa tổng riêng thứ nhất và tổng riêng thứ hai. Vậy số hạng đầu lớn hơn tổng $\frac18$.
:::

::: answer chk:cst-theorem
1. Toán tử $T$ có các trị riêng $1/n$ với các vectơ riêng $\delta_n$, các vectơ đơn vị của $\ell^2$, và $\lVert T \rVert = 1$. Vậy $\mu_n = 1/n$ và $e_n = \delta_n$, sai khác các nhân tử có môđun $1$. Ở đây $\ker T = \{0\}$, và các $e_n$ lập thành một hệ đầy đủ.
2. Theo @prop:cst-norm-eigenvalue, $1$ hoặc $-1$ là một trị riêng. Vì $1$ không là trị riêng, $-1$ là một trị riêng, và $\langle x, T x \rangle$ nhận giá trị $-1$ tại một vectơ riêng đơn vị.
3. Ta có $T x = 0$ đúng khi $\langle u, x \rangle = \langle v, x \rangle = 0$, vì $u$ và $v$ độc lập tuyến tính. Vậy $\ker T = \{u, v\}^\perp$. Ngoài ra $T u = u$ và $T v = -v$, nên $\mu_1 = 1$, $\mu_2 = -1$, $e_1 = u$, $e_2 = v$ (hoặc theo thứ tự ngược lại, vì $|\mu_1| = |\mu_2|$). Khai triển chính là công thức của $T$.
:::

::: answer chk:cst-min-max
1. Ta có $K 1 = \frac12 x (1 - x)$, nên $R_K(1) = \langle 1, K 1 \rangle / \langle 1, 1 \rangle = \int_0^1 \frac12 x (1 - x) \, dx = \frac{1}{12} = 0.083333$. Theo @prop:cst-rayleigh-bound, đây là một cận dưới của $\mu_1 = 1/\pi^2 = 0.101321$, và nó thấp hơn $17.8$ phần trăm. Hàm thử $1$ không triệt tiêu tại hai đầu mút, nên nó khác xa $\sin(\pi x)$.
2. Các trị riêng dương là $1, \frac13, \frac15, \ldots$, nên $\mu_1^+ = 1$ và $\mu_2^+ = \frac13$, với $e_1^+ = \delta_1$ và $e_2^+ = \delta_3$.
3. Với $j = 1$ thuật toán cho $\rho_1 = \max \{ R_T(x) : x \in E_m, \, x \ne 0 \}$. Nếu $E_m \subseteq E_{m'}$ thì giá trị lớn nhất trên $E_{m'}$ được lấy trên nhiều vectơ hơn, nên nó không nhỏ hơn.
:::

::: answer chk:cst-functions
1. Với $f(\mu) = \mu^2$ và $\ker K = \{0\}$, ta có $K^2 f = \sum_n \frac{1}{n^4 \pi^4} \langle e_n, f \rangle e_n$ với $e_n = \sqrt2 \sin(n \pi x)$. Các trị riêng là $1/(n^4 \pi^4)$.
2. Các môđun là $1, \frac12, \frac13, \ldots$, nên $s_1 = 1$, $s_2 = \frac12$ và $s_3 = \frac13$.
3. Có: $V$ compact, nên $V V^*$ compact theo @prop:fred-ideal. Chuẩn của nó là $\lVert V^* \rVert^2 = \lVert V \rVert^2 = 4/\pi^2$, theo @thm:sptr-adjoint và @prop:cst-volterra-norm.
:::

::: answer chk:cst-hilbert-schmidt
1. Không. Với các vectơ đơn vị $\delta_n$, ta có $\sum_n \lVert \delta_n \rVert^2 = \infty$. Toán tử đồng nhất cũng không compact, vì $\lVert \delta_n - \delta_m \rVert = \sqrt2$ với $n \ne m$, nên $(\delta_n)$ không có dãy con hội tụ.
2. Ta có $\lVert T \rVert_{\mathrm{HS}}^2 = \int_0^1 \!\! \int_0^1 x^2 y^2 \, dy \, dx = \frac19$, nên $\lVert T \rVert_{\mathrm{HS}} = \frac13$. Ngoài ra $T f = \langle x, f \rangle \, x$ có hạng một, với trị riêng khác không duy nhất là $\lVert x \rVert^2 = \frac13$, nên cũng có $\lVert T \rVert = \frac13$. Với hạng một, hai chuẩn trùng nhau.
3. Với một hệ trực chuẩn đầy đủ $(u_n)$, ta có $\sum_n \lVert S T u_n \rVert^2 \le \lVert S \rVert^2 \sum_n \lVert T u_n \rVert^2 = \lVert S \rVert^2 \lVert T \rVert_{\mathrm{HS}}^2$.
:::

::: answer chk:cst-mercer
1. Nhân $x - y$ không là hạch Mercer, vì $k(y, x) = -k(x, y)$, khác $\overline{k(x, y)}$ khi $x \ne y$. Ngoài ra $k(x, x) = 0$ với mỗi $x$. Nhân $x y$ là hạch Mercer, vì $\sum_{i, j} \overline{c_i} x_i x_j c_j = |\sum_j c_j x_j|^2 \ge 0$.
2. Nhân là $e^x e^y$, một hạch Mercer theo cùng lập luận đó. Vết của nó là $\int_0^1 e^{2x} \, dx = (e^2 - 1)/2 = 3.194528$. Toán tử $T f = \langle e^x, f \rangle e^x$ có hạng một, nên trị riêng khác không duy nhất của nó chính là vết, $\lVert e^x \rVert^2 = (e^2 - 1)/2$.
3. Không. Các giá trị kỳ dị của nó là $1/((n - \frac12) \pi)$ theo @prop:cst-volterra-norm, và $\sum_n 1/((n - \frac12) \pi) = \infty$, như với chuỗi điều hòa. Nó là một toán tử Hilbert-Schmidt, với $\lVert V \rVert_{\mathrm{HS}}^2 = \frac12$.
:::

::: answer chk:cst-integral-equations
1. Ở đây $g = e_2/\sqrt2$, nên $\langle e_n, g \rangle = 0$ với $n \ne 2$. Theo @thm:cst-hilbert-schmidt-solution, phương trình có nghiệm đúng khi $\lambda \ne 4 \pi^2$. Nghiệm đó là $f = 4 \pi^2 \sin(2 \pi x) / (4 \pi^2 - \lambda)$. Với $\lambda = n^2 \pi^2$ và $n \ne 2$, ta có thể cộng thêm mọi bội của $\sin(n \pi x)$.
2. Ta có $N(100) = \lfloor 10/\pi \rfloor = \lfloor 3.183 \rfloor = 3$. Các trị riêng $\pi^2$, $4 \pi^2$ và $9 \pi^2 = 88.8$ nằm dưới $100$, còn $16 \pi^2 = 157.9$ thì không.
3. Hệ số $\langle e_1, x \rangle = \sqrt2/\pi$ khác $0$, và nhân tử $\lambda \mu_1 / (1 - \lambda \mu_1) = \lambda/(\pi^2 - \lambda)$ dần tới vô cùng. Vậy $\lVert f \rVert \to \infty$, và $f$ gần với một bội lớn của $\sin(\pi x)$. Trong công thức dạng đóng, $\sin\sqrt\lambda \to 0$ ở mẫu số.
:::

::: answer chk:cst-link-n4
1. Các trị riêng của bài toán là $\lambda_n = n^2 \pi^2 / 4$, với các hàm riêng $\sin(n \pi t / 2)$. Vậy $T_G$ có các trị riêng $4/(n^2 \pi^2)$, $n \ge 1$.
2. Với $y = t (1 - t)$, ta có $D(y, y) = \int_0^1 (1 - 2t)^2 + t^2 (1 - t)^2 \, dt = \frac13 + \frac{1}{30} = \frac{11}{30}$, và $\langle y, y \rangle = \frac{1}{30}$. Vậy $R[y] = 11$, và $\lambda_1 \le 11$. Cận trên này lớn hơn $1 + \pi^2 = 10.8696$ khoảng $1.2$ phần trăm.
:::

## Bài tập

::: solution exr:cst-kernel-quadratic
1. Ta có $T f(x) = x^2 \int_0^1 f + \int_0^1 y^2 f(y) \, dy$, nên ảnh nằm trong không gian sinh bởi $x^2$ và $1$, và nó chứa cả hai hàm này. Với $u = a x^2 + b$,
$$ T u = \Big( \frac{a}{3} + b \Big) x^2 + \frac{a}{5} + \frac{b}{3} . $$
Trong cơ sở $(x^2, 1)$ ma trận là $\begin{pmatrix} 1/3 & 1 \\ 1/5 & 1/3 \end{pmatrix}$, với các trị riêng $\mu = \frac13 \pm \frac{1}{\sqrt5}$, tức là $0.780547$ và $-0.113880$. Phương trình $\frac{a}{3} + b = \mu a$ cho $b = \pm a/\sqrt5$, nên các hàm riêng là $x^2 \pm 1/\sqrt5$. Các vectơ riêng khác nằm trong $\ker T$, và đây là phần bù trực giao của ảnh, vì $T$ tự liên hợp.
2. Tổng là $\frac23 = \int_0^1 2 x^2 \, dx$. Tổng các bình phương là $2 (\frac19 + \frac15) = \frac{28}{45}$, và
$$ \lVert k \rVert_{L^2}^2 = \int_0^1 \!\! \int_0^1 (x^4 + 2 x^2 y^2 + y^4) \, dy \, dx = \frac15 + \frac29 + \frac15 = \frac{28}{45} , $$
đúng như @prop:cst-hs-compact và @thm:cst-hilbert-schmidt-kernel khẳng định.
3. Không. Một hạch Mercer cho một toán tử dương, còn $T$ có trị riêng âm $\frac13 - \frac{1}{\sqrt5}$. Trực tiếp, tại các điểm $0$ và $1$, ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 2 \end{pmatrix}$ có định thức $-1$, nên nó không nửa xác định dương.
:::

::: solution exr:cst-hs-volterra
Theo @prop:cst-volterra-norm và @thm:cst-hilbert-schmidt-kernel,
$$ \lVert V^* V \rVert_{\mathrm{HS}}^2 = \int_0^1 \!\! \int_0^1 \big( 1 - \max(x, y) \big)^2 \, dy \, dx = 2 \int_0^1 x (1 - x)^2 \, dx = 2 \cdot \frac{1}{12} = \frac16 , $$
vì hàm dưới dấu tích phân bằng $(1 - x)^2$ khi $y \le x$. Các trị riêng của $V^* V$ là $4/((2n - 1)^2 \pi^2)$, nên @prop:cst-hs-compact cho $\sum_n 16/((2n - 1)^4 \pi^4) = \frac16$, và $\sum_n (2n - 1)^{-4} = \pi^4/96$.
:::

::: solution exr:cst-rayleigh-second
1. Đặt $s = x - \frac12$. Khi đó $x (1 - x) = \frac14 - s^2$ và $1 - 2x = -2s$, nên $f$ là một hàm lẻ theo $s$. Với $n$ lẻ, $\sin(n \pi x) = \sin(n \pi/2 + n \pi s) = \pm \cos(n \pi s)$ là một hàm chẵn theo $s$. Vậy tích là một hàm lẻ theo $s$, và tích phân của nó trên $-\frac12 \le s \le \frac12$ bằng $0$.
2. Hàm $K f$ là nghiệm của $-u'' = f$ với $u(0) = u(1) = 0$, từ đó
$$ K f(x) = \frac{x}{60} - \frac{x^3}{6} + \frac{x^4}{4} - \frac{x^5}{10} , \qquad \langle f, K f \rangle = \frac{1}{8400} , \qquad \langle f, f \rangle = \frac{1}{210} . $$
Vậy $R_K(f) = \frac{1}{40} = 0.025$. Theo phần 1 và @eq:cst-string-expansion, $\langle f, K f \rangle = \sum_{n \text{ chẵn}} \mu_n |\langle e_n, f \rangle|^2 \le \mu_2 \lVert f \rVert^2$. Vậy $R_K(f) \le \mu_2 = 1/(4 \pi^2) = 0.0253303$, và cận này thấp hơn $1.3$ phần trăm. Hàm $f$ có dáng của $\sin(2 \pi x)$: nó dương trên $(0, \frac12)$ và âm trên $(\frac12, 1)$.
:::

::: solution exr:cst-volterra-square
1. Ta có $T^* = (V^*)^2$ theo @thm:sptr-adjoint. Đặt $w = V^2 u$ và $z = (V^*)^2 w = T^* T u$. Khi đó $w'' = u$ và $w(0) = w'(0) = 0$. Vì $V^* g(x) = \int_x^1 g$, ta có $(V^* g)' = -g$ và $V^* g(1) = 0$, nên $z'' = w$ và $z(1) = z'(1) = 0$. Giờ giả sử $T^* T u = \mu u$ với $u \ne 0$. Khi đó $\mu \lVert u \rVert^2 = \lVert T u \rVert^2 > 0$, vì $V$ là đơn ánh (@prop:bop-volterra-range). Vậy $u = z/\mu$ liên tục, rồi thuộc lớp $C^4$. Từ $\mu u = z$ ta được $\mu u'''' = w'' = u$, $u(1) = u'(1) = 0$, $\mu u''(0) = w(0) = 0$ và $\mu u'''(0) = w'(0) = 0$.
2. Đặt $\kappa = \mu^{-1/4}$. Các nghiệm của $u'''' = \kappa^4 u$ là $u = A \cos\kappa x + B \sin\kappa x + C \cosh\kappa x + D \sinh\kappa x$. Các điều kiện tại $0$ cho $C = A$ và $D = B$. Các điều kiện tại $1$ là
$$ A (\cos\kappa + \cosh\kappa) + B (\sin\kappa + \sinh\kappa) = 0 , \qquad A (\sinh\kappa - \sin\kappa) + B (\cos\kappa + \cosh\kappa) = 0 . $$
Định thức là $(\cos\kappa + \cosh\kappa)^2 - (\sinh^2\kappa - \sin^2\kappa) = 2 + 2 \cos\kappa \cosh\kappa$. Vậy có nghiệm $u \ne 0$ đúng khi $1 + \cos\kappa \cosh\kappa = 0$, và khi đó nghiệm là duy nhất sai khác một nhân tử. Ngược lại, với $u$ như vậy, đặt $d = \mu u - T^* T u$. Khi đó $d'''' = 0$ với cùng bốn điều kiện, nên $d$ là một đa thức bậc ba với $d''(0) = d'''(0) = 0$, tức là một hàm tuyến tính với $d(1) = d'(1) = 0$, và $d = 0$. Vậy các trị riêng của $T^* T$ là $\kappa_n^{-4}$, mỗi trị riêng đều đơn, và $s_n(T) = \kappa_n^{-2}$.
3. Phương pháp chia đôi cho $\kappa_1 = 1.875104$ và $\kappa_2 = 4.694091$, nên $s_1(T) = 0.284413$ và $s_2(T) = 0.045383$. Vậy $\lVert V^2 \rVert = 0.284413$, nhỏ hơn $\lVert V \rVert^2 = 4/\pi^2 = 0.405285$.
:::

::: solution exr:cst-exp-kernel
1. Viết $u = A + B$ với $A(x) = e^{-x} \int_0^x e^y f(y) \, dy$ và $B(x) = e^x \int_x^1 e^{-y} f(y) \, dy$. Khi đó $A' = -A + f$ và $B' = B - f$, nên $u' = B - A$ và $u'' = B - f + A - f = u - 2 f$. Ngoài ra $A(0) = 0$ và $B(1) = 0$, nên $u'(0) = B(0) = u(0)$ và $u'(1) = -A(1) = -u(1)$.
2. Giả sử $T u = \mu u$ với $u \ne 0$. Khi đó $\mu \ne 0$, vì $T u = 0$ cho $u = \frac12 (-(T u)'' + T u) = 0$ khi $u$ liên tục, và các hàm riêng đều liên tục. Vậy $u = T u/\mu$ thuộc lớp $C^2$, với $\mu (-u'' + u) = 2 u$ và hai điều kiện trên. Do đó $u'' = (1 - 2/\mu) u$. Nếu $1 - 2/\mu = \nu^2 \ge 0$ thì $u = a \cosh\nu x + b \sinh\nu x$ (hoặc $a + b x$ khi $\nu = 0$). Điều kiện tại $0$ cho $a = \nu b$ (hoặc $b = a$), và khi đó $u'(1) + u(1)$ bằng $b$ nhân với một số dương, nên $u = 0$. Vậy $1 - 2/\mu = -\omega^2$ với $\omega > 0$, và $\mu = 2/(1 + \omega^2)$. Khi đó $u = a \cos\omega x + b \sin\omega x$ với $a = \omega b$, và $u'(1) = -u(1)$ cho
$$ b \big( (1 - \omega^2) \sin\omega + 2 \omega \cos\omega \big) = 0 , \qquad \tan\omega = \frac{2 \omega}{\omega^2 - 1} . $$
Các hàm riêng là $\omega \cos\omega x + \sin\omega x$. Ngược lại, với $\omega$ như vậy, đặt $d = T u - \mu u$. Khi đó $-d'' + d = 0$ với $d'(0) = d(0)$ và $d'(1) = -d(1)$, và trường hợp $\nu = 1$ ở trên cho $d = 0$.
3. Năm nghiệm đầu là $\omega = 1.306542$, $3.673194$, $6.584620$, $9.631685$, $12.723241$, với $\mu = 0.738811$, $0.138004$, $0.045088$, $0.021329$, $0.012279$. Tổng của chúng là $0.955511$. Mọi trị riêng đều dương, nên $T$ dương, và $k$ là một hạch Mercer theo @exr:cst-mercer-positive. Theo @eq:cst-trace, tổng của mọi trị riêng là $\int_0^1 1 \, dx = 1$. Phần còn lại, $0.044489$, nằm ở phần đuôi: các nghiệm gần $(n - 1) \pi$, và $\mu_n$ giảm như $2/((n - 1)^2 \pi^2)$.
:::

::: solution exr:cst-periodic-kernel
1. Với $n \ge 1$, ta có $\int_0^1 t^2 \cos(2 \pi n t) \, dt = \frac{1}{2 \pi^2 n^2}$, còn $t$ và $1$ cho $0$. Vậy $\int_0^1 g(t) \cos(2 \pi n t) \, dt = \frac{1}{4 \pi^2 n^2}$. Ngoài ra $\int_0^1 g = 0$, và $g(1 - t) = g(t)$ cho các hệ số sin bằng $0$. Theo @thm:hilb-trig-complete, sau phép đổi biến $x = 2 \pi t - \pi$, hàm $g$ là tổng của chuỗi Fourier của nó trong $L^2$. Chuỗi $\sum_n \cos(2 \pi n t)/(2 \pi^2 n^2)$ hội tụ đều tới một hàm liên tục, và $g$ liên tục với $g(0) = g(1)$. Vậy hai hàm bằng nhau tại mỗi điểm.
2. Với $\cos(2 \pi n (x - y)) = \cos 2 \pi n x \cos 2 \pi n y + \sin 2 \pi n x \sin 2 \pi n y$,
$$ k(x, y) = \sum_{n \ge 1} \frac{1}{4 \pi^2 n^2} \big( c_n(x) c_n(y) + s_n(x) s_n(y) \big) , \qquad c_n = \sqrt2 \cos 2 \pi n x , \quad s_n = \sqrt2 \sin 2 \pi n x , $$
đều trên $[0, 1]^2$. Vậy $T_k c_n = c_n/(4 \pi^2 n^2)$, $T_k s_n = s_n/(4 \pi^2 n^2)$ và $T_k 1 = 0$. Hệ $1, c_n, s_n$ đầy đủ theo @thm:hilb-trig-complete. Vậy các trị riêng là $1/(4 \pi^2 n^2)$, mỗi trị riêng có bội $2$, và $\ker T_k$ là không gian sinh bởi $1$.
3. Theo tính tuần hoàn, $\lVert k \rVert_{L^2}^2 = \int_0^1 \int_0^1 g(x - y)^2 \, dy \, dx = \int_0^1 g(t)^2 \, dt = \frac{1}{720}$. Theo @prop:cst-hs-compact, $\frac{1}{720} = 2 \sum_n \frac{1}{16 \pi^4 n^4}$, nên $\sum_n 1/n^4 = 8 \pi^4/720 = \pi^4/90$.
:::

::: solution exr:cst-sqrt-k
1. Theo @prop:cst-square-root, $\sqrt{K}$ có các trị riêng $1/(n \pi)$ với các hàm riêng $\sqrt2 \sin(n \pi x)$, và $\ker \sqrt{K} = \ker K = \{0\}$.
2. Trong cơ sở gồm các hàm riêng, $\lVert \sqrt K \rVert_{\mathrm{HS}}^2 = \sum_n 1/(n^2 \pi^2) = \frac16$. Nhưng $\sum_n 1/(n \pi) = \infty$, nên $\sqrt K$ không thuộc lớp vết.
3. Theo @thm:cst-hilbert-schmidt-kernel, $\sqrt K = T_h$ với $h = \sum_n \frac{2}{n \pi} \sin(n \pi x) \sin(n \pi y)$ trong $L^2([0, 1]^2)$, như trong @eq:cst-kernel-expansion. Ta có $2 \sin a \sin b = \cos(a - b) - \cos(a + b)$, nên
$$ \begin{aligned} h(x, y) &= \frac1\pi \sum_n \frac{\cos(n \pi (x - y)) - \cos(n \pi (x + y))}{n} \\ &= \frac1\pi \Big( -\log \Big| 2 \sin \frac{\pi (x - y)}{2} \Big| + \log \Big| 2 \sin \frac{\pi (x + y)}{2} \Big| \Big) . \end{aligned} $$
Các chuỗi theo $\theta$ hội tụ trong $L^2[-\pi, \pi]$, và chúng tuần hoàn với chu kỳ $2\pi$. Một hàm $F(\pi (x \pm y))$ trên $[0, 1]^2$ có $\int \!\! \int |F(\pi (x \pm y))|^2 \le \frac{1}{\pi} \int_{-\pi}^{\pi} |F|^2$, nên phép thế giữ nguyên sự hội tụ trong $L^2([0, 1]^2)$. Các thừa số $2$ triệt tiêu trong thương.
:::

::: solution exr:cst-weyl-square
1. Áp dụng $-\Delta$ vào $\sin(m \pi x) \sin(n \pi y)$ ta được $\pi^2 (m^2 + n^2)$ nhân với chính hàm đó. Vậy các trị riêng là $\pi^2 (m^2 + n^2)$, và $\pi^2 (m^2 + n^2) \le t$ đúng khi $m^2 + n^2 \le r^2$ với $r = \sqrt t/\pi$.
2. Gán cho mỗi điểm được đếm $(m, n)$ hình vuông đơn vị $[m - 1, m] \times [n - 1, n]$. Các hình vuông này không chồng lên nhau, và chúng nằm trong một phần tư hình tròn $Q_r = \{ u, v \ge 0, \, u^2 + v^2 \le r^2 \}$. Vậy $N(t) \le \pi r^2/4$. Mỗi điểm của $Q_{r - \sqrt2}$ nằm trong hình vuông của một điểm với $m^2 + n^2 \le r^2$, nên $N(t) \ge \pi (r - \sqrt2)^2/4$ khi $r > \sqrt2$. Cả hai cận đều bằng $\pi r^2/4 = t/(4 \pi)$ sai khác một nhân tử dần tới $1$.
3. Ta có $m^2 + n^2 = 5$ chỉ với $(1, 2)$ và $(2, 1)$, nên $5 \pi^2$ là trị riêng bội hai. Ta có $50 = 1 + 49 = 25 + 25 = 49 + 1$, nên $50 \pi^2$ có bội $3$, với $(1, 7)$, $(5, 5)$ và $(7, 1)$. Ngoài ra $65 = 1 + 64 = 16 + 49$ cho bội $4$.
:::

::: solution exr:cst-resonance
1. Một nghiệm $f$ là liên tục, vì $f = 1 + \lambda K f$. Vậy $f$ thuộc lớp $C^2$ với $-f'' = \lambda f$ và $f(0) = f(1) = 1$. Hàm $f$ đã cho thỏa $-f'' = \lambda f$, và $f(0) = f(1) = \cos(\sqrt\lambda/2)/\cos(\sqrt\lambda/2) = 1$. Theo chứng minh của @prop:cst-string, $f - 1 = \lambda K f$, nên nó là một nghiệm. Đó là nghiệm duy nhất khi $\lambda \ne n^2 \pi^2$ với mọi $n$, theo @thm:cst-hilbert-schmidt-solution.
2. Ta có $\langle e_n, 1 \rangle = 2 \sqrt2/(n \pi)$ với $n$ lẻ và $0$ với $n$ chẵn. Với $\lambda = 5$, @eq:cst-solution cho
$$ f(x) = 1 + \sum_{n \text{ lẻ}} \frac{20 \sin(n \pi x)}{n \pi (n^2 \pi^2 - 5)} . $$
Tại $x = \frac12$, ta có $f(\frac12) = 1/\cos(\sqrt5/2) = 2.285969$. Các tổng riêng với $n \le 1, 3, 5, 7$ là $2.307334$, $2.282019$, $2.287286$ và $2.285385$.
3. Với $\lambda = n^2 \pi^2$, phương trình giải được đúng khi $\langle e_n, 1 \rangle = 0$, tức là với $n$ chẵn. Với $\lambda = 4 \pi^2$, công thức của phần 1 cho $f = \cos(2 \pi x - \pi)/\cos\pi = \cos(2 \pi x)$, và mọi nghiệm là $\cos(2 \pi x) + c \sin(2 \pi x)$, $c \in \mathbb{C}$.
:::

::: solution exr:cst-normal
Toán tử $T^*$ compact theo @thm:fred-schauder, nên $A$ và $B$ compact. Chúng tự liên hợp, và $T = A + i B$. Ngoài ra
$$ 4 i (A B - B A) = (T + T^*)(T - T^*) - (T - T^*)(T + T^*) = 2 (T^* T - T T^*) = 0 . $$
Áp dụng @thm:cst-spectral cho $A$. Khi đó $H$ là tổng trực giao của $\ker A$ và các không gian riêng $E_j$ ứng với các trị riêng khác không $\alpha_j$ của $A$; có đếm được các không gian này, và mỗi không gian hữu hạn chiều. Vì $A B = B A$, toán tử $B$ biến mỗi $E_j$ và $\ker A$ vào chính nó. Trên $E_j$, $B$ là một toán tử tự liên hợp trên một không gian hữu hạn chiều, nên $E_j$ có một cơ sở trực chuẩn gồm các vectơ riêng của $B$ (@thm:spectral-real, @thm:spec-complex). Trên $\ker A$, $B$ compact và tự liên hợp theo @prop:cst-invariant, nên @thm:cst-spectral cho $\ker A = (\ker A \cap \ker B) \oplus F$, với $F$ sinh bởi các vectơ riêng của $B$ ứng với các trị riêng $\beta \ne 0$.

Gộp lại, ta được một dãy trực chuẩn $(e_n)$ với $A e_n = \alpha_n e_n$, $B e_n = \beta_n e_n$ và $(\alpha_n, \beta_n) \ne (0, 0)$. Đặt $\lambda_n = \alpha_n + i \beta_n \ne 0$, khi đó $T e_n = \lambda_n e_n$. Không gian $H$ là tổng trực giao của $\ker A \cap \ker B$ và bao tuyến tính đóng của các $e_n$, và $T = 0$ trên $\ker A \cap \ker B$. Vậy $T x = \sum_n \lambda_n \langle e_n, x \rangle e_n$ theo tính liên tục. Nếu $|\lambda_n| \ge \varepsilon > 0$ với vô hạn chỉ số $n$ thì $\lVert T e_n - T e_m \rVert^2 = |\lambda_n|^2 + |\lambda_m|^2 \ge 2 \varepsilon^2$ với các chỉ số này, và $(T e_n)$ không có dãy con hội tụ. Điều này mâu thuẫn với tính compact, nên $|\lambda_n| \to 0$.
:::

::: solution exr:cst-min-max-proof
Lấy các $e_j^+$ trong số các $e_m$ của @thm:cst-spectral. Với mỗi $x$, @eq:cst-expansion cho $\langle x, T x \rangle = \sum_m \mu_m |\langle e_m, x \rangle|^2$.

1. Ánh xạ tuyến tính $x \mapsto (\langle e_1^+, x \rangle, \dots, \langle e_{n-1}^+, x \rangle)$ từ $E$ vào $\mathbb{K}^{n-1}$ có hạt nhân khác $\{0\}$, vì $\dim E = n$. Lấy một vectơ đơn vị $x$ trong hạt nhân đó. Trong $\langle x, T x \rangle$, bỏ các số hạng với $\mu_m < 0$. Các số hạng của $e_j^+$ với $j < n$ bằng $0$, và các số hạng còn lại có $\mu_j^+ \le \mu_n^+$, nên $\langle x, T x \rangle \le \mu_n^+ \sum_m |\langle e_m, x \rangle|^2 \le \mu_n^+$ theo bất đẳng thức Bessel. Vậy giá trị nhỏ nhất của $R_T$ trên $E$ không vượt quá $\mu_n^+$.
2. Với $x = \sum_{j \le n} c_j e_j^+ \ne 0$, ta có $\langle x, T x \rangle = \sum_{j \le n} \mu_j^+ |c_j|^2 \ge \mu_n^+ \sum_j |c_j|^2 = \mu_n^+ \lVert x \rVert^2$. Vậy trên không gian này giá trị nhỏ nhất của $R_T$ là $\mu_n^+$, đạt tại $e_n^+$. Cùng với phần 1, giá trị lớn nhất trong @eq:cst-min-max tồn tại và bằng $\mu_n^+$.
3. Giả sử $T$ có $p < n$ trị riêng dương. Như trong phần 1, $E$ chứa một vectơ $x \ne 0$ trực giao với $e_1^+, \dots, e_p^+$. Khi đó chỉ còn các số hạng với $\mu_m < 0$ trong $\langle x, T x \rangle$, nên $R_T(x) \le 0$. Vậy vế phải của @eq:cst-min-max không vượt quá $0$, và định lý cần đến giả thiết của nó.
:::

::: solution exr:cst-mercer-proof
Toán tử $T_k$ dương, nên mọi $\mu_n$ đều dương.

1. Các $e_n$ liên tục, nên $k_N$ liên tục, và $k_N(y, x) = \overline{k_N(x, y)}$. Nhân $\mu_n e_n(x) \overline{e_n(y)}$ cho toán tử $f \mapsto \mu_n \langle e_n, f \rangle e_n$. Vậy theo @eq:cst-expansion, $\langle f, T_{k_N} f \rangle = \sum_{n > N} \mu_n |\langle e_n, f \rangle|^2 \ge 0$.
2. Giá trị $k_N(x, x)$ là số thực. Giả sử $k_N(x_0, x_0) < 0$. Theo tính liên tục, có $\varepsilon > 0$ với $\operatorname{Re} k_N(x, y) < 0$ khi $|x - x_0|, |y - x_0| < \varepsilon$. Gọi $f \ge 0$ là một hàm liên tục, khác $0$, và bằng $0$ ngoài khoảng này. Khi đó $\langle f, T_{k_N} f \rangle = \int \!\! \int f(x) \operatorname{Re} k_N(x, y) f(y) \, dy \, dx < 0$, trái với phần 1.
3. Theo phần 2, $\sum_{n \le N} \mu_n |e_n(x)|^2 \le k(x, x) \le C = \max_x k(x, x)$ với mỗi $N$. Theo bất đẳng thức Cauchy-Schwarz, với $N < P$,
$$ \sum_{n = N+1}^{P} \mu_n |e_n(x)| \, |e_n(y)| \le \Big( \sum_{n > N} \mu_n |e_n(x)|^2 \Big)^{1/2} C^{1/2} . $$
4. Với $x$ cố định, vế phải dần tới $0$ khi $N \to \infty$, đều theo $y$. Vậy chuỗi hội tụ tuyệt đối và đều theo $y$, tới một hàm liên tục $h_x$. Với $f \in L^2[a, b]$, lấy tích phân từng số hạng: $\int h_x(y) f(y) \, dy = \sum_n \mu_n \langle e_n, f \rangle e_n(x) = T_k f(x)$, theo phần 1 của @thm:cst-hilbert-schmidt-solution. Vậy $\int (h_x(y) - k(x, y)) f(y) \, dy = 0$ với mỗi $f$, và $h_x = k(x, \cdot)$, vì cả hai hàm đều liên tục.
5. Theo phần 4 tại $y = x$, ta có $\sum_n \mu_n |e_n(x)|^2 = k(x, x)$. Các tổng riêng liên tục và tăng tới hàm liên tục $k(x, x)$, nên theo @prop:nsp-dini sự hội tụ là đều trên $[a, b]$. Vậy $\sup_x \sum_{n > N} \mu_n |e_n(x)|^2 \to 0$, và phần 3 cho thấy @eq:cst-mercer hội tụ tuyệt đối và đều trên $[a, b]^2$. Lấy tích phân từng số hạng của chuỗi trên đường chéo, với $\int |e_n|^2 = 1$, ta được @eq:cst-trace.
:::

::: solution exr:cst-weak-compactness
1. Gọi $s$ là cận trên đúng, và lấy $\lVert x_n \rVert \le 1$ với $\langle x_n, T x_n \rangle \to s$. Theo @prop:wtop-sequential và @thm:hilb-riesz-frechet, có một dãy con hội tụ yếu tới một $x$ nào đó, với $\lVert x \rVert \le 1$. Ta giữ lại dãy con này. Theo @prop:fred-weak-to-norm, $T x_n \to T x$ theo chuẩn. Khi đó
$$ \langle x_n, T x_n \rangle - \langle x, T x \rangle = \langle x_n, T x_n - T x \rangle + \langle x_n - x, T x \rangle \to 0 , $$
vì số hạng thứ nhất không vượt quá $\lVert T x_n - T x \rVert$, và số hạng thứ hai dần tới $0$ do hội tụ yếu. Vậy $\langle x, T x \rangle = s$.
2. Giả sử $s > 0$. Khi đó $x \ne 0$, và $\langle x/\lVert x \rVert, T x / \lVert x \rVert \rangle = s/\lVert x \rVert^2 \le s$, nên $\lVert x \rVert = 1$. Với mỗi $y$ và mỗi số thực $t$, ta có $\varphi(t) = \langle x + t y, T(x + t y) \rangle - s \lVert x + t y \rVert^2 \le 0$, với $\varphi(0) = 0$. Vậy $\varphi'(0) = 2 \operatorname{Re} \langle y, T x - s x \rangle = 0$. Với $y = T x - s x$, điều này cho $T x = s x$.
3. Theo phần 2, $\langle x, T x \rangle \le 0$ trên hình cầu, và điều tương tự đúng với $-T$. Vậy $\langle x, T x \rangle = 0$ với mỗi $x$, và $\lVert T \rVert = 0$ theo @prop:sptr-numerical-norm. Với $M$, ta có $\langle f, M f \rangle = \int_0^1 x |f|^2 \le \lVert f \rVert^2 \le 1$. Với $f = \sqrt{n}$ trên $[1 - 1/n, 1]$ và bằng $0$ ở những chỗ khác, $\langle f, M f \rangle = 1 - 1/(2n)$, nên cận trên đúng bằng $1$. Nếu $\langle f, M f \rangle = 1$ với $\lVert f \rVert \le 1$ thì $\int_0^1 (1 - x) |f|^2 \le \lVert f \rVert^2 - 1 \le 0$, nên $f = 0$ hầu khắp nơi, một mâu thuẫn. Vậy cận trên đúng không đạt được, và phần 1 không còn đúng vì $M$ không compact.
:::

::: solution exr:cst-trace-basis
1. Đặt $R = \sqrt T$ (@prop:cst-square-root). Khi đó $\langle u_n, T u_n \rangle = \langle R u_n, R u_n \rangle = \lVert R u_n \rVert^2$. Trong một hệ đầy đủ các vectơ riêng (@cor:cst-eigenbasis), tổng này là $\sum_n \mu_n = \operatorname{tr} T < \infty$, nên $R$ là một toán tử Hilbert-Schmidt. Tổng $\sum_n \lVert R u_n \rVert^2$ không phụ thuộc vào hệ, nên nó bằng $\operatorname{tr} T$ với mỗi $(u_n)$.
2. Ta có $\langle 1, K 1 \rangle = \frac{1}{12}$. Với $u_n = \sqrt2 \cos(n \pi x)$, hàm $K u_n$ là nghiệm của $-w'' = u_n$ với $w(0) = w(1) = 0$, nên
$$ K u_n = \frac{\sqrt2}{n^2 \pi^2} \big( \cos(n \pi x) - 1 + (1 - (-1)^n) \, x \big) . $$
Với $\int_0^1 x \cos(n \pi x) \, dx = ((-1)^n - 1)/(n^2 \pi^2)$, ta được $\langle u_n, K u_n \rangle = 1/(n^2 \pi^2)$ với $n$ chẵn và $1/(n^2 \pi^2) - 8/(n^4 \pi^4)$ với $n$ lẻ. Tổng là $\frac{1}{12} + \frac16 - \frac{8}{\pi^4} \cdot \frac{\pi^4}{96} = \frac16$, theo @prop:cst-basel và @exr:cst-hs-volterra.
3. Như trong phần 1, $\sum_n \lVert R u_n \rVert^2 < \infty$, nên $R$ là một toán tử Hilbert-Schmidt. Trong một hệ vectơ riêng, cũng tổng đó bằng $\sum_n \mu_n$, nên $\sum_n s_n(T) = \sum_n \mu_n < \infty$.
:::

::: solution exr:cst-schmidt-best
1. Thu hẹp của $F$ lên không gian sinh bởi $e_1, \dots, e_{N+1}$ ánh xạ một không gian có số chiều $N + 1$ vào một không gian có số chiều không quá $N$, nên nó có hạt nhân khác $\{0\}$. Gọi $x = \sum_{n \le N+1} c_n e_n$ là một vectơ đơn vị trong hạt nhân đó. Khi đó $\lVert (T - F) x \rVert^2 = \lVert T x \rVert^2 = \sum_{n \le N+1} s_n^2 |c_n|^2 \ge s_{N+1}^2$. Nếu $T$ có không quá $N$ giá trị kỳ dị, ta đặt $s_{N+1} = 0$.
2. Theo @thm:cst-schmidt, $N$ số hạng đầu cho một toán tử có hạng $N$ ở khoảng cách $s_{N+1}$ tới $T$. Vậy $s_{N+1}(T)$ là khoảng cách nhỏ nhất từ $T$ tới một toán tử có hạng không quá $N$.
3. Gọi $A_{m-1}$ và $B_{n-1}$ là các xấp xỉ tốt nhất có hạng $m - 1$ và $n - 1$ theo phần 2. Tổng của chúng có hạng không quá $m + n - 2$, nên
$$ s_{m+n-1}(A + B) \le \lVert A - A_{m-1} \rVert + \lVert B - B_{n-1} \rVert = s_m(A) + s_n(B) . $$
Giờ lấy $A = T - F$ và $B = F$, với $m = j$ và $n = N + 1$. Vì $s_{N+1}(F) = 0$, ta có $s_{j+N}(T) \le s_j(T - F)$ với mỗi $j$. Toán tử $T - F$ là một toán tử Hilbert-Schmidt, vì $F$ có hạng hữu hạn, và @prop:cst-hs-compact cho $\lVert T - F \rVert_{\mathrm{HS}}^2 = \sum_j s_j(T - F)^2 \ge \sum_{n > N} s_n(T)^2$.
4. Nhân $\sum_{j \le N} a_j(x) b_j(y)$ là nhân của toán tử $f \mapsto \sum_j \langle \overline{b_j}, f \rangle a_j$ có hạng không quá $N$. Theo @thm:cst-hilbert-schmidt-kernel và phần 3, khoảng cách của nó tới $k$ trong $L^2$ ít nhất là $(\sum_{n > N} s_n^2)^{1/2}$. Lấy $N$ số hạng đầu của @eq:cst-schmidt cho $T_k$; chúng có nhân $\sum_{n \le N} s_n \tilde e_n(x) \overline{e_n(y)}$, và phần còn lại có chuẩn Hilbert-Schmidt $(\sum_{n > N} s_n^2)^{1/2}$. Vậy chúng đạt cận đó.
:::

::: solution exr:cst-mercer-positive
Các $\varphi_{\varepsilon, i}$ là hàm thực, và $\langle f, T_k f \rangle \ge 0$ cho
$$ \sum_{i, j} \overline{c_i} c_j \int \!\! \int \varphi_{\varepsilon, i}(x) \, k(x, y) \, \varphi_{\varepsilon, j}(y) \, dy \, dx \ge 0 . $$
Vì $\varphi_{\varepsilon, i} \ge 0$ với tích phân bằng $1$, tích phân kép sai khác $k(x_i, x_j)$ không quá giá trị lớn nhất của $|k(x, y) - k(x_i, x_j)|$ khi $|x - x_i| \le \varepsilon$ và $|y - x_j| \le \varepsilon$. Đại lượng này dần tới $0$ khi $\varepsilon \to 0$, vì $k$ liên tục đều. Qua giới hạn, ta được $\sum_{i, j} \overline{c_i} k(x_i, x_j) c_j \ge 0$. Các điểm lặp lại có thể gộp lại bằng cách cộng các hệ số của chúng, nên điều kiện đúng với mọi bộ điểm.
:::

::: solution exr:cst-compute
1. Chương trình của @alg:cst-kernel cho các giá trị này. Với $n = 1000$, chúng được lấy từ công thức dạng đóng của phần 3, và công thức này khớp với chương trình khi $n = 10$ và $100$.

| $n$ | $\nu_1$ | $\nu_2$ | $\nu_3$ | tổng |
|---|---|---|---|---|
| 10 | 0.10215865 | 0.02618034 | 0.01212960 | 0.165 |
| 100 | 0.10132952 | 0.02533863 | 0.01126625 | 0.16665 |
| 1000 | 0.10132127 | 0.02533038 | 0.01125799 | 0.1666665 |
| chính xác | 0.10132118 | 0.02533030 | 0.01125791 | 0.1666667 |

Các sai số đều dương, và $n^2$ nhân với sai số bằng $0.08375$, $0.08334$ và $0.08333$ với $j = 1$. Vậy sai số gần bằng $1/(12 n^2)$.

2. Tổng của mọi trị riêng là vết của ma trận, $\frac1n \sum_{i=1}^{n-1} x_i (1 - x_i) = \frac16 - \frac{1}{6 n^2}$. Đây là công thức hình thang cho $\int_0^1 x (1 - x) \, dx$, với sai số $-\frac{1}{6 n^2}$.
3. Tại các nút ở hai đầu, nhân bằng $0$. Với các nút bên trong, $a_{ij} = \frac1n k(x_i, x_j) = \frac{1}{n^3} \min(i, j) (n - \max(i, j))$. Ma trận sai phân cấp hai $D$ cỡ $n - 1$, với $2$ trên đường chéo và $-1$ ở hai bên đường chéo, có nghịch đảo $\min(i, j)(n - \max(i, j))/n$. Vậy $a = (n^2 D)^{-1}$. Ma trận $D$ có các trị riêng $4 \sin^2(j \pi/(2 n))$, nên
$$ \nu_j = \frac{1}{4 n^2 \sin^2(j \pi / (2 n))} = \frac{1}{j^2 \pi^2} + \frac{1}{12 n^2} + O\Big( \frac{j^2}{n^4} \Big) . $$
Điều này giải thích phần 1: mỗi trị riêng ở đầu dãy lớn hơn giá trị đúng khoảng $1/(12 n^2)$. Các trị riêng lớn nhất của $D$ gần $4$, nên các $\nu_j$ ở cuối dãy gần $1/(4 n^2)$, thấp hơn nhiều so với $1/(j^2 \pi^2)$. Chính chúng làm tổng nhỏ hơn $\frac16$.
:::

::: solution exr:cst-lean
Một lời giải, đã được kiểm tra với Mathlib, là

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (T : E →L[ℂ] E) (hT : IsCompactOperator T) (hs : (T : E →ₗ[ℂ] E).IsSymmetric) :
    (⨆ μ, Module.End.eigenspace (T : Module.End ℂ E) μ).topologicalClosure = ⊤ :=
  Submodule.topologicalClosure_eq_top_iff.mpr
    (ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot hT hs)

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
    (T : E →L[ℂ] E) (hT : IsCompactOperator T) (hs : (T : E →ₗ[ℂ] E).IsSymmetric)
    (h : ∀ μ, Module.End.HasEigenvalue (T : Module.End ℂ E) μ → μ = 0) : T = 0 :=
  (ContinuousLinearMap.eq_zero_of_forall_hasEigenvalue_eq_zero hT hs).mp h
```

Phát biểu thứ nhất là phần 3 của @thm:cst-spectral: $\ker T$ là không gian riêng của $0$, nên $H$ là bao đóng của tổng mọi không gian riêng. Phát biểu thứ hai là trường hợp của Bước 3 khi quá trình dừng ngay từ đầu: nếu $\mu_1 = 0$ thì $\lVert T \rVert = |\mu_1| = 0$.
:::
