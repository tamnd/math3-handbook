---
title: Lời giải
source: content/N9-partial-differential-equations/01-examples-classification/solutions.md
source_hash: "a933c455"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcl-opening
1. Với $x$ cố định, hàm $u - y^2$ của $y$ có đạo hàm bằng $0$, nên $u(x, y) = y^2 + h(x)$ với $h$ thuộc lớp $C^1$. Đường thẳng $y = x$ cắt mỗi đường thẳng đứng đúng một lần. Các giá trị $u(x, x) = \varphi(x)$ cho $h(x) = \varphi(x) - x^2$, nên chúng chọn ra một nghiệm với mỗi $\varphi \in C^1(\mathbb{R})$.
2. Cấp là $3$. Số hạng $u_{xxx}$ có hệ số $1$, và tích $u u_x$ không chứa đạo hàm cấp $3$ nào. Vậy phương trình là nửa tuyến tính, và nó không tuyến tính.
3. Không. Hàm $u = \frac{x}{1 + t}$ là nghiệm của phương trình với $t > -1$, vì $u_t = -\frac{x}{(1 + t)^2}$ và $u u_x = \frac{x}{(1 + t)^2}$. Với $w = u + u$ ta được $w_t + w w_x = 2u_t + 4 u u_x = 2 u u_x \ne 0$ khi $x \ne 0$.
:::

::: answer chk:pcl-models
1. Thông lượng là $\mathbf{F} = u b - k \nabla u$. Với $b$ và $k$ hằng và không có nguồn, định luật cân bằng cho $u_t + b \cdot \nabla u = k \Delta u$.
2. Vế trái là $a u$ và vế phải là $-3b^2 u$. Vậy $a = -3b^2$. Với $b = 0$, hàm bằng $0$, và nó là nghiệm của phương trình với mọi $a$.
3. Pháp tuyến $\nu$ hướng ra ngoài hộp. Nếu $\mathbf{F} \cdot \nu > 0$ thì đại lượng đi ra, và lượng bên trong giảm.
:::

::: answer chk:pcl-two-variables
1. Ở đây $a = 1$, $b = x$, $c = y$ và $b^2 - ac = x^2 - y$. Tại $(2, 1)$ nó bằng $3$: hyperbolic. Tại $(1, 1)$ nó bằng $0$: parabolic. Tại $(0, 1)$ nó bằng $-1$: eliptic.
2. Phương trình cho hệ số góc là $y'^2 - 4 = 0$, nên các đường đặc trưng là các đường thẳng $y - 2x = \text{hằng số}$ và $y + 2x = \text{hằng số}$. Với $\xi = y - 2x$ và $\eta = y + 2x$, phương trình trở thành $v_{\xi\eta} = 0$. Vậy $u = F(y - 2x) + G(y + 2x)$ với $F$ và $G$ thuộc lớp $C^2$.
3. Phương trình truyền nhiệt có $b^2 - ac = 0$ còn dạng mới có $b^2 - ac = -1$. Theo @prop:pcl-invariant, dấu không thể thay đổi.
:::

::: answer chk:pcl-symbol
1. Ma trận có khối $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ ứng với $x$ và $y$, với các trị riêng $3$ và $-1$, và phần tử $2$ ứng với $z$. Các dấu là $(+, +, -)$, nên phương trình là hyperbolic.
2. Không. Pháp tuyến là $(0, 1)$, và $\sigma = y \cdot 0^2 + 1^2 = 1 \ne 0$.
3. Cấp là $4$, nên $\partial_t^2$ là một số hạng cấp thấp. Ký hiệu là $|\xi|^4$, với $\xi$ là phần không gian của pháp tuyến. Nó bằng $0$ chỉ khi $\xi = 0$, nên các mặt phẳng đặc trưng là $t = \text{hằng số}$.
:::

::: answer chk:pcl-well-posed
1. Một nghiệm không phụ thuộc vào $x$, nên nó chỉ tồn tại khi $g$ là hằng: tính chất thứ nhất không thỏa mãn. Với $g = 0$, mỗi hàm $h(y)$ với $h(0) = 0$ là một nghiệm, nên tính chất thứ hai không thỏa mãn. Tính chất thứ ba nói về nghiệm với dữ kiện cho trước, nên ở đây nó không có nghĩa.
2. Độ lớn của $g_n^{(k)}$ bây giờ là $n^{k-1}$. Nó dần tới $0$ chỉ khi $k = 0$. Độ lớn của $u_n$ là $\frac{\sinh n|y|}{n^2}$, và nó vẫn dần tới $\infty$. Vậy phần 3 vẫn đúng, và bài toán đặt không chỉnh đối với chuẩn sup của $g$.
3. Sai số là $10^{-16} \sinh(n)/n$. Với $n = 41$ nó bằng $0.78$ và với $n = 42$ nó bằng $2.1$. Vậy $n$ vào khoảng $41$.
:::

::: answer chk:pcl-kovalevskaya
1. Ta có $C = 3$ và $T = \frac{1}{3e} = 0.123$.
2. Ở Bước 1. Một đạo hàm tốn thừa số $1/\varepsilon = k/\delta$, nên $k$ lần dùng $L$ tốn nhiều nhất $(Ck/\delta)^k$, và $k!$ bù lại được điều này. Với các đạo hàm cấp $2$, chi phí sẽ tăng như $k^{2k}$. Ở Bước 4, cấp không đóng vai trò gì.
3. Có. Khi viết thành $u_{xx} = u_t$, phương trình được giải theo đạo hàm cấp hai theo $x$, và vế phải có cấp $1$ theo $t$. Đường thẳng $x = 0$ không đặc trưng. Áp dụng @cor:pcl-second-order với $x$ đóng vai trò thời gian, ta được một nghiệm chỉnh hình gần mỗi điểm của đường thẳng.
:::

::: answer chk:pcl-limits
1. Mọi đạo hàm cấp chẵn của $e^{-x}$ đều bằng $e^{-x}$. Vậy chuỗi là $\sum_k \frac{t^k}{k!} e^{-x} = e^{t - x}$, và nó hội tụ với mọi $t$.
2. Đường thẳng $t = 0$ là đặc trưng. Trong dạng $u_t = Lu$, toán tử $L$ có cấp $2$, không phải cấp $1$. Các hệ số và dữ kiện có thể giải tích.
3. Hàm $f$ thuộc lớp $C^\infty$ nhưng không giải tích thực.
:::

::: answer chk:pcl-computing
1. Loại không đổi nếu ta nhân phương trình với $10^{-20}$ hoặc với $10^{20}$, và sai số làm tròn tỉ lệ với độ lớn của các phần tử. Nếu chỉ dùng $\varepsilon$, phương trình nhỏ sẽ chỉ có các trị riêng bằng không.
2. Ta có $G = \sinh(10)/100 \approx e^{10}/200 = 110$.
3. Không. Với $M = I$ và $J = 2I$, các trị riêng là $1$ và $4$. Chỉ có dấu là trùng nhau. Nếu $J$ trực giao thì các trị riêng bằng nhau.
:::

## Bài tập

::: solution exr:pcl-six-equations
1. Cấp $1$, tuyến tính và thuần nhất: mọi hệ số chỉ phụ thuộc vào $x$.
2. Cấp $2$, nửa tuyến tính: các đạo hàm cấp hai có hệ số hằng, và $\sin u$ không tuyến tính theo $u$.
3. Cấp $3$, tuyến tính.
4. Cấp $2$, tựa tuyến tính: các đạo hàm cấp hai xuất hiện tuyến tính, với các hệ số chứa $u_x$ và $u_y$.
5. Cấp $2$, phi tuyến hoàn toàn: nó chứa tích của các đạo hàm cấp hai.
6. Cấp $1$, phi tuyến hoàn toàn: các đạo hàm cấp một là các đạo hàm cấp cao nhất, và chúng xuất hiện dưới dạng bình phương.
:::

::: solution exr:pcl-type-constant
Ở đây $a = 1$, $b = 2$, $c = 1$ và $b^2 - ac = 3 > 0$, nên phương trình là hyperbolic. Các hệ số góc là nghiệm của $y'^2 - 4y' + 1 = 0$, nên $y' = 2 \pm \sqrt 3$. Các đường đặc trưng là các đường thẳng $y - (2 + \sqrt 3) x = \text{hằng số}$ và $y - (2 - \sqrt 3) x = \text{hằng số}$.

Đặt $\xi = y - (2 + \sqrt 3)x$ và $\eta = y - (2 - \sqrt 3)x$. Đây là một phép đổi biến tuyến tính khả nghịch với $A = C = 0$ và $B \ne 0$. Vậy $v_{\xi\eta} = 0$ trên toàn mặt phẳng, và như trong @ex:pcl-wave-variables
$$ u(x, y) = F \big( y - (2 + \sqrt 3) x \big) + G \big( y - (2 - \sqrt 3) x \big) , \qquad F, G \in C^2(\mathbb{R}) . $$
:::

::: solution exr:pcl-mixed-derivative
Với $x$ cố định, hàm $y \mapsto u_x(x, y)$ là hằng, nên $u_x(x, y) = u_x(x, 0)$. Lấy tích phân theo $x$ từ $0$: $u(x, y) - u(0, y) = u(x, 0) - u(0, 0)$. Vậy
$$ u(x, y) = u(x, 0) + u(0, y) - u(0, 0) , $$
và mọi nghiệm có dạng $F(x) + G(y)$ với $F$, $G$ thuộc lớp $C^2$. Với dữ kiện đã cho, nghiệm là $u(x, y) = f(x) + g(y) - f(0)$. Nó có $u(x, 0) = f(x) + g(0) - f(0) = f(x)$ và $u(0, y) = g(y)$. Theo công thức trên, đó là nghiệm duy nhất.
:::

::: solution exr:pcl-heat-solution
Ta có $u_t = -e^{-t} \sin x$ và $u_{xx} = -e^{-t} \sin x$, nên $u_t = u_{xx}$. Với $w = e^{at} \cos bx$ ta được $w_t = aw$ và $w_{xx} = -b^2 w$. Tại $x = 0$ hàm $w$ khác $0$, nên $w$ là nghiệm khi và chỉ khi $a = -b^2$.
:::

::: solution exr:pcl-parabolic-form
1. Ở đây $a = 1$, $b = -1$, $c = 1$ và $b^2 - ac = 0$. Hệ số góc là $y' = b/a = -1$, nên $\xi = x + y$ là hằng trên các đường đặc trưng. Với $\eta = x$ ta có $\xi_x = \xi_y = \eta_x = 1$ và $\eta_y = 0$. Vậy $A = 1 - 2 + 1 = 0$, $B = 1 - 1 = 0$ và $C = 1$. Vì $u_x = v_\xi + v_\eta$, dạng chính tắc là
$$ v_{\eta\eta} = v_\xi + v_\eta . $$
2. Đặt $E = e^{\eta/2 - \xi/4}$ và $v = Ew$. Khi đó $v_\xi = E(w_\xi - \frac14 w)$, $v_\eta = E(w_\eta + \frac12 w)$ và $v_{\eta\eta} = E(w_{\eta\eta} + w_\eta + \frac14 w)$. Thế vào và chia cho $E$:
$$ w_{\eta\eta} + w_\eta + \tfrac14 w = w_\xi - \tfrac14 w + w_\eta + \tfrac12 w . $$
Mọi số hạng trừ $w_{\eta\eta}$ và $w_\xi$ đều triệt tiêu, nên $w_\xi = w_{\eta\eta}$.
:::

::: solution exr:pcl-hyperbolic-form
Ở đây $a = 1$, $b = 0$, $c = -x^2$ và $b^2 - ac = x^2 > 0$. Các hệ số góc là $y' = \pm x$, nên các đường đặc trưng là các parabol $y \mp \frac12 x^2 = \text{hằng số}$. Đặt $\xi = y - \frac12 x^2$ và $\eta = y + \frac12 x^2$. Khi đó $\xi_x = -x$, $\eta_x = x$, $\xi_y = \eta_y = 1$, và
$$ A = C = x^2 - x^2 = 0 , \qquad B = -x^2 - x^2 = -2x^2 . $$
Các số hạng cấp thấp đến từ $\xi_{xx} = -1$ và $\eta_{xx} = 1$. Vậy phương trình trở thành $-4x^2 v_{\xi\eta} - v_\xi + v_\eta = 0$. Vì $x^2 = \eta - \xi$, dạng chính tắc là
$$ v_{\xi\eta} = \frac{v_\eta - v_\xi}{4(\eta - \xi)} , \qquad \eta > \xi . $$
:::

::: solution exr:pcl-invariant
1. Viết $(p_1, q_1) = (\xi_x, \xi_y)$ và $(p_2, q_2) = (\eta_x, \eta_y)$. Các số hạng của $B^2 - AC$ là:
   - với $a^2$: $p_1^2 p_2^2 - p_1^2 p_2^2 = 0$, và với $c^2$ cũng vậy;
   - với $ab$: $2p_1 p_2 (p_1 q_2 + q_1 p_2) - 2p_1^2 p_2 q_2 - 2p_1 q_1 p_2^2 = 0$;
   - với $bc$: $2q_1 q_2 (p_1 q_2 + q_1 p_2) - 2p_1 q_1 q_2^2 - 2q_1^2 p_2 q_2 = 0$;
   - với $b^2$: $(p_1 q_2 + q_1 p_2)^2 - 4 p_1 q_1 p_2 q_2 = (p_1 q_2 - q_1 p_2)^2$;
   - với $ac$: $2 p_1 p_2 q_1 q_2 - p_1^2 q_2^2 - q_1^2 p_2^2 = -(p_1 q_2 - q_1 p_2)^2$.

   Tổng là $(p_1 q_2 - q_1 p_2)^2 (b^2 - ac)$, và $p_1 q_2 - q_1 p_2 = \det J$.
2. Đặt $d = b^2 - ac$. Khi đó $a Q(p, q) = (ap + bq)^2 - d q^2$. Nếu $d < 0$ thì $a \ne 0$, và $Q(p, q) = 0$ cho $q = 0$ và $ap = 0$, nên $p = q = 0$. Nếu $d \ge 0$ và $a = 0$ thì $Q(1, 0) = 0$. Nếu $d \ge 0$ và $a \ne 0$, lấy $p = -b + \sqrt d$ và $q = a \ne 0$. Khi đó $ap + bq = a\sqrt d$ và $aQ = a^2 d - d a^2 = 0$. Vậy khẳng định đúng.

   Dạng mới là $Q'(r) = r^{\mathsf T} J M J^{\mathsf T} r = Q(J^{\mathsf T} r)$ với một cột $r \in \mathbb{R}^2$. Nếu $Q$ chỉ bằng $0$ tại $0$ và $Q'(r) = 0$ thì $J^{\mathsf T} r = 0$, và $r = 0$ vì $J$ khả nghịch.
:::

::: solution exr:pcl-variable-conduction
1. Mật độ nhiệt là $\kappa u$, và thông lượng là $-\lambda(x) u_x$. Với $u$ có $u_t$ và $u_{xx}$ liên tục, @prop:pcl-balance với $n = 1$ cho $\kappa u_t = (\lambda u_x)_x = \lambda u_{xx} + \lambda' u_x$. Số hạng cấp $2$ duy nhất là $\lambda u_{xx}$, nên $b^2 - ac = 0$, và phương trình là parabolic.
2. Nếu $u_t = 0$ thì $\lambda u_x$ là một hằng số $C$, nên $u(x) = C \int_0^x \frac{ds}{\lambda(s)}$ với $u(0) = 0$. Giá trị tại $1$ cho
$$ u(x) = \frac{\int_0^x ds/\lambda(s)}{\int_0^1 ds/\lambda(s)} . $$
Với $\lambda = 1 + x$, nghiệm này là $u(x) = \frac{\log(1 + x)}{\log 2}$.
:::

::: solution exr:pcl-backward-heat
1. Hàm $u_n(x, t) = \frac1n e^{n^2 (T - t)} \sin nx$ có $(u_n)_t = -n^2 u_n = (u_n)_{xx}$ và $u_n(x, T) = g_n(x)$. Với $T = 1$ và $n = 10$, độ lớn tại $t = 0$ là $\frac{1}{10} e^{100} = 2.7 \cdot 10^{42}$.
2. Giả sử bài toán đặt chỉnh. Nghiệm với $g = 0$ là $0$, và nghiệm với $g_n$ là $u_n$, do tính duy nhất. Ở đây $\sup |g_n| = \frac1n \to 0$, nhưng với mỗi $t < T$ ta có $\sup_x |u_n(x, t)| = \frac1n e^{n^2(T - t)} \to \infty$. Điều này mâu thuẫn với tính chất thứ ba.
3. Lấy $g_n(x) = e^{-n} \sin nx$. Đạo hàm cấp $k$ có độ lớn $n^k e^{-n} \to 0$. Nghiệm có độ lớn $e^{n^2(T - t) - n}$, và nó dần tới $\infty$ với mỗi $t < T$.
:::

::: solution exr:pcl-cauchy-data
1. Trên $S$ ta có $z = 0$ và $\partial_\nu z = 0$. Đạo hàm của $z$ theo mỗi hướng tiếp xúc bằng $0$, vì $z = 0$ trên $S$. Vậy $\nabla z = 0$ trên $S$. Cho $\tau$ tiếp xúc với $S$ tại $P$, và cho $\gamma$ là một đường cong $C^1$ trong $S$ với $\gamma(0) = P$ và $\gamma'(0) = \tau$. Lấy đạo hàm $\nabla z(\gamma(s)) = 0$ tại $s = 0$, ta được $H\tau = 0$.

   Với $\tau \perp \nu$ ta có $\tau \cdot H\nu = H\tau \cdot \nu = 0$, vì $H$ đối xứng. Vậy $H\nu = \mu\nu$ với một số $\mu$ nào đó. Các ma trận $H$ và $\mu\nu\nu^{\mathsf T}$ trùng nhau trên $\nu$ và trên mọi $\tau \perp \nu$, nên chúng bằng nhau. Tại $P$, các số hạng cấp không quá $1$ của $Lz$ bằng $0$, nên
$$ 0 = (Lz)(P) = \sum_{i,j} a_{ij}(P) \mu \nu_i \nu_j = \mu \, \sigma(P, \nu) . $$
   Vì $\sigma(P, \nu) \ne 0$, ta được $\mu = 0$ và $H = 0$.
2. Đặt $z = \varphi^2$, một hàm thuộc lớp $C^2$. Trên $S$, $z = 0$ và $\nabla z = 2\varphi \nabla\varphi = 0$, nên dữ kiện Cauchy bằng $0$. Các đạo hàm cấp hai trên $S$ là $2\varphi \varphi_{x_i x_j} + 2 \varphi_{x_i} \varphi_{x_j} = 2 \varphi_{x_i} \varphi_{x_j}$. Chúng không đồng thời bằng $0$, vì $\nabla \varphi \ne 0$. Tại $P$, $(Lz)(P) = 2 \sigma(P, \nabla\varphi(P)) = 0$.
:::

::: solution exr:pcl-light-cone
1. Điều kiện là $\varphi_t^2 = c^2 |\nabla\varphi|^2$. Gọi $\alpha \in [0, \frac{\pi}{2}]$ là góc giữa pháp tuyến $(\nabla\varphi, \varphi_t)$ và trục $t$. Khi đó $\tan \alpha = |\nabla\varphi| / |\varphi_t|$. Mặt phẳng tiếp xúc tạo với trục $t$ góc $\beta = \frac{\pi}{2} - \alpha$, nên $\tan\beta = |\varphi_t| / |\nabla\varphi|$. (Nếu $\nabla\varphi = 0$ thì $\beta = \frac{\pi}{2}$, và mặt không đặc trưng tại đó, vì $\varphi_t \ne 0$.) Vậy điều kiện là $\tan\beta = c$. Với $c = 1$, nó là $\beta = 45$ độ, và trong trường hợp tổng quát $\beta = \arctan c$.
2. Với $\varphi = t - \psi(x)$, điều kiện là $1 = c^2 |\nabla\psi|^2$. Nếu $\psi = h(|x|)$ với $h \in C^2$ thì $|\nabla\psi| = |h'|$, nên $h' = \pm\frac1c$ với một dấu cố định, do tính liên tục. Vậy $\psi(x) = t_0 \pm \frac{|x|}{c}$. Đây là hai nửa của mặt nón có đỉnh tại $(0, t_0)$.
:::

::: solution exr:pcl-shift-series
1. Ở đây $L = \partial_x$, và chuỗi là $\sum_k \frac{t^k}{k!} u_0^{(k)}(x)$. Đây là chuỗi Taylor của $u_0$ tại $x$ với số gia $t$, nên tổng là $u_0(x + t)$. Chuỗi chắc chắn hội tụ với $|t| < R - |x|$, vì $u_0$ chỉnh hình trong đĩa bán kính này tâm $x$. Với $|x| < R - \delta$, điều này bao gồm mọi $|t| \le \delta$.
2. Ta có $u_0^{(k)}(x) = k!\,(1 - x)^{-k-1}$, và chuỗi là $\frac{1}{1 - x} \sum_k \big( \frac{t}{1 - x} \big)^k$. Nó hội tụ khi và chỉ khi $|t| < |1 - x|$. Tổng là $\frac{1}{1 - x - t}$.
3. Ở đây $C = 1$, nên $T = \delta/e$, còn cận thực sự ít nhất là $\delta$. Sự mất mát đến từ Bước 2. Bước này dùng ước lượng Cauchy cho một đạo hàm $k$ lần, và nhận được $\frac{k^k}{\delta^k}$, tức là tới $e^k \frac{k!}{\delta^k}$. Với $L = \partial_x$, ta có thể dùng ngay ước lượng cho đạo hàm cấp $k$: $|u_0^{(k)}(x)| \le \frac{k!}{\delta^k} \sup |u_0|$ (@thm:cif-estimates). Khi đó chuỗi hội tụ với $|t| < \delta$.
:::

::: solution exr:pcl-heat-diverges
1. Ta có $\frac{1}{x - i} = \frac{x + i}{x^2 + 1}$, với phần ảo $\frac{1}{1 + x^2}$. Đạo hàm cấp $2k$ của $\frac{1}{x - i}$ là $(2k)!\,(x - i)^{-2k-1}$. Với $x$ thực, đạo hàm của phần ảo là phần ảo của đạo hàm. Vì $x - i = \rho e^{-i\theta}$, ta được $(2k)!\,\rho^{-2k-1} e^{i(2k+1)\theta}$, và phần ảo của nó chính là khẳng định.
2. Đặt $s_k = \sin((2k+1)\theta)$ và $c_k = \cos((2k+1)\theta)$. Khi đó $s_{k+1} = s_k \cos 2\theta + c_k \sin 2\theta$. Giả sử $s_k \to 0$. Khi đó $|c_k| \to 1$, và đẳng thức cho $\sin 2\theta = 0$. Vì $0 < \theta < \pi$, ta có $\theta = \frac{\pi}{2}$. Nhưng khi đó $|s_k| = 1$ với mọi $k$, mâu thuẫn.
3. Theo phần 2, có một $\varepsilon > 0$ và vô hạn $k$ với $|s_k| \ge \varepsilon$. Ta có $\frac{(2k)!}{k!} = (k + 1)(k + 2) \cdots (2k) \ge k^k$. Vậy với các $k$ này, số hạng của chuỗi có độ lớn ít nhất là
$$ \frac{|t|^k}{k!} (2k)!\,\rho^{-2k-1} \varepsilon \ge \frac{\varepsilon}{\rho} \Big( \frac{k |t|}{\rho^2} \Big)^k , $$
và nó dần tới $\infty$ khi $t \ne 0$. Các số hạng không dần tới $0$, nên chuỗi phân kỳ.
:::

::: solution exr:pcl-ultrahyperbolic
1. Các dấu là $(+, +, -, -)$, với $n = 4$. Phương trình không eliptic, không parabolic vì $n_0 = 0$, và không hyperbolic vì $n_+ = n_- = 2$. Nó không thuộc loại nào trong ba loại. Mặt phẳng $x_1 - y_1 = 0$ có pháp tuyến $(1, 0, -1, 0)$ với $\sigma = 1 - 1 = 0$, nên nó là đặc trưng. Mặt phẳng $y_2 = 0$ có $\sigma = -1$, nên nó không đặc trưng.
2. Hàm $u_n = \frac{e^{-\sqrt n}}{n} \sin(n y_1) \sinh(n y_2)$ có $(u_n)_{y_1 y_1} = -n^2 u_n$ và $(u_n)_{y_2 y_2} = n^2 u_n$, và nó không phụ thuộc vào $x$. Vậy nó là nghiệm của phương trình. Dữ kiện của nó trên $y_2 = 0$ là $u = 0$ và $u_{y_2} = e^{-\sqrt n} \sin n y_1$. Đó là dữ kiện của @prop:pcl-hadamard, và nghiệm có cùng độ lớn. Vậy chứng minh ở đó áp dụng được nguyên văn.
3. Trên mặt phẳng $y_2 = 0$, ta áp dụng được @prop:pcl-cauchy-data. Với dữ kiện giải tích, @cor:pcl-second-order cho một nghiệm gần mặt phẳng. Định lý Holmgren cho tính duy nhất trong $C^2$. Chương này không nói với những dữ kiện không giải tích nào thì có nghiệm, hay những dữ kiện nào khác cho một bài toán đặt chỉnh.
:::

::: solution exr:pcl-majorants
1. Cho $\rho < r < \rho_0$. Theo ước lượng Cauchy, mỗi chuỗi trong ba chuỗi có các hệ số với độ lớn không quá $K r^{-k} \le K \rho^{-k}$, trong đó $K$ là một cận của $|a|$, $|b|$ và $|u_0|$ trên $|x| = r$. Các hệ số của $\frac{M}{1 - x/\rho}$ là $M \rho^{-k}$. Lấy $M = K$.
2. Đặt $a = \sum a_i x^i$ và $b = \sum b_i x^i$. Các hệ số của $t^j x^k$ ở hai vế của phương trình cho
$$ (j + 1)\, c_{j+1, k} = \sum_{i=0}^{k} \big( a_i (k - i + 1)\, c_{j, k-i+1} + b_i\, c_{j, k-i} \big) , $$
và $c_{0k}$ là hệ số của $u_0$. Vậy các $c_{jk}$ được xác định bằng quy nạp theo $j$. Chỉ có phép cộng, phép nhân và phép chia cho $j + 1$ xuất hiện, nên $c_{jk}$ là một đa thức với hệ số không âm. Thay $a$, $b$, $u_0$ bằng các chuỗi trội của chúng. Cùng các đa thức đó cho các hệ số $C_{jk}$ của $V$, và do đó $|c_{jk}| \le C_{jk}$.
3. Vì $V_x + V = e^{-x} W_x$, bài toán là $\big( 1 - \frac{x}{\rho} \big) W_t = M W_x$ với $W(0, x) = \frac{M e^x}{1 - x/\rho}$. Ta có $s_t = M$ và $s_x = 1 - \frac{x}{\rho}$, nên mỗi hàm $W = h(s)$ là nghiệm của phương trình. Tại $t = 0$, $s = x - \frac{x^2}{2\rho}$ cho $1 - \frac{x}{\rho} = \sqrt{1 - 2s/\rho}$ với $x$ nhỏ, tức là $x = X(s) = \rho \big( 1 - \sqrt{1 - 2s/\rho} \big)$. Vậy
$$ V = \frac{M e^{X(s) - x}}{\sqrt{1 - 2s/\rho}} , \qquad s = x - \frac{x^2}{2\rho} + Mt . $$
Hàm này chỉnh hình theo $(t, x)$ chừng nào $|s| < \frac{\rho}{2}$, do đó gần $(0, 0)$. Chuỗi lũy thừa của nó ở đó là nghiệm của bài toán cho $V$, nên theo tính duy nhất ở phần 2, nó là $\sum C_{jk} t^j x^k$, và nó hội tụ tuyệt đối gần $(0, 0)$. Theo phần 2, chuỗi của $u$ cũng hội tụ ở đó. Tổng của nó là nghiệm của phương trình, vì các hệ số ở hai vế trùng nhau.
:::

::: solution exr:pcl-hadamard-lectures
1. Phần thực là $u_y$ và phần ảo là $u_x$, cả hai đều thuộc lớp $C^1$. Các phương trình Cauchy-Riemann là $(u_y)_x = (u_x)_y$ và $(u_y)_y = -(u_x)_x$. Phương trình thứ nhất là tính đối xứng của các đạo hàm cấp hai, và phương trình thứ hai là $\Delta u = 0$.
2. Hàm $h$ mở rộng liên tục lên $D^+ \cup I$. Trên $I$ ta có $u = 0$, nên $u_x = 0$ và $h(x) = g(x)$ là thực. Theo phần 2 của @thm:harm-schwarz-reflection, $h$ mở rộng thành một hàm chỉnh hình trên đĩa $|z| < r$. Chuỗi Taylor của nó tại một điểm của $I$ hội tụ gần điểm này, và với $x$ thực, tổng của nó là $g(x)$. Vậy $g$ giải tích thực trên $I$.
3. Hàm $|x|^3$ thuộc lớp $C^2$, nhưng nó không giải tích thực gần $0$: một chuỗi lũy thừa bằng $x^3$ với $x > 0$ nhỏ thì là $x^3$, và hàm này không bằng $|x|^3$ khi $x < 0$. Vậy không có nghiệm trong $D^+$ với bất kỳ $r > 0$ nào. Nếu $u$ là một nghiệm ở dưới đường thẳng thì $-u(x, -y)$ là một nghiệm ở trên đường thẳng với cùng dữ kiện, nên ở dưới cũng không có nghiệm. Với các đa thức $g_n \to g$, các nghiệm $u_n$ tồn tại trên toàn mặt phẳng. Theo @prop:pcl-hadamard, những thay đổi nhỏ của $g$ có thể gây ra những thay đổi lớn của $u$, nên các $u_n$ không nhất thiết hội tụ, và không có mâu thuẫn.
:::

::: solution exr:pcl-mach
Ở đây $a = 1 - M^2$, $b = 0$, $c = 1$, và các trị riêng là $1 - M^2$ và $1$. Phương trình là eliptic với $M = 0, \dots, 0.8$ và parabolic với $M = 1$. Khi đó nó là $u_{yy} = 0$, và các đường đặc trưng là các đường thẳng $x = \text{hằng số}$. Với $M > 1$, nó là hyperbolic. Các hệ số góc là nghiệm của $(1 - M^2) y'^2 + 1 = 0$, nên $m = \frac{1}{\sqrt{M^2 - 1}}$.

| $M$ | Hệ số góc $m$ | Góc tính bằng độ |
| --- | --- | --- |
| $1.2$ | $1.508$ | $56.4$ |
| $1.4$ | $1.021$ | $45.6$ |
| $1.6$ | $0.801$ | $38.7$ |
| $1.8$ | $0.668$ | $33.7$ |
| $2.0$ | $0.577$ | $30.0$ |

Góc $\theta$ có $\sin\theta = \frac1M$, vì $\tan\theta = \frac{1}{\sqrt{M^2 - 1}}$. Khi $M \to 1$ từ phía trên, $\theta \to 90$ độ, và các đường thẳng trở nên vuông góc với dòng chảy. Khi $M \to \infty$, $\theta \to 0$, và nhiễu động ở gần hướng của dòng chảy. Trong số học chính xác, $M = 1$ là một điểm của lưới; khi có sai số làm tròn, dung sai của @alg:pcl-type tìm ra nó.
:::

::: solution exr:pcl-lean-heat
Bổ đề `HasDerivAt.exp` chứa quy tắc dây chuyền. Mỗi lệnh `convert` để lại một đẳng thức giữa hai dạng của cùng một số, và `ring` đóng nó lại.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

theorem heat_solution (x t : ℝ) :
    HasDerivAt (fun s => exp (-s) * sin x) (-(exp (-t) * sin x)) t ∧
    HasDerivAt (fun y => exp (-t) * sin y) (exp (-t) * cos x) x ∧
    HasDerivAt (fun y => exp (-t) * cos y) (-(exp (-t) * sin x)) x := by
  refine ⟨?_, (hasDerivAt_sin x).const_mul _, ?_⟩
  · have h : HasDerivAt (fun s : ℝ => exp (-s)) (exp (-t) * -1) t :=
      (hasDerivAt_id t).neg.exp
    convert h.mul_const (sin x) using 1
    ring
  · convert (hasDerivAt_cos x).const_mul (exp (-t)) using 1
    ring
```

Ba phần nói rằng $u_t = -e^{-t} \sin x$, $u_x = e^{-t} \cos x$ và $(u_x)_x = -e^{-t} \sin x$. Vậy $u_t = u_{xx}$ tại mỗi điểm.
:::
