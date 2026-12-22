---
title: "Lời giải"
source: content/C8-classical-mechanics/03-variational-principles/solutions.md
source_hash: "aba0c264"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:varp-opening
1. Với $a = 0$ thời gian là $\sqrt{2b/g}$. Khi rơi tự do từ trạng thái nghỉ, $b = \frac12 gT^2$, cho cùng kết quả.
2. $T^2 = \frac2g\big(\frac{a^2}{b} + b\big)$. Đạo hàm theo $b$ là $\frac2g(1 - a^2/b^2)$, nên giá trị nhỏ nhất ở tại $b = a$, khi sợi dây đi xuống theo góc $45$ độ. Thời gian là $2\sqrt{a/g}$.
3. Hàm dưới dấu tích phân là $\sqrt{1 + 4s^2}/(\sqrt{2g}\,s)$, và tích phân của nó phân kỳ tại $s = 0$. Hạt cườm lúc xuất phát đứng yên tại một điểm mà sợi dây nằm ngang. Không lực nào tác dụng dọc theo sợi dây, và hạt cườm ở lại đó.
:::

::: answer chk:varp-first-variation
1. $\delta S(q)[h] = \int_0^1 2q'h' \, dt = 2\int_0^1 h' \, dt = 2(h(1) - h(0)) = 0$.
2. $\delta S(q)[h] = \int_0^1 h \, dt$. Với $h = t(1 - t)$ giá trị này là $\frac16 \ne 0$, tại mọi $q$.
3. Hàm dưới dấu tích phân là đạo hàm của $q^2/2$. Vậy $S(q) = \frac12(q(b)^2 - q(a)^2)$, và nó không thay đổi trong một biến phân với hai đầu cố định. Bằng công thức, $\delta S(q)[h] = \int_a^b (q'h + qh') \, dt = [qh]_a^b = 0$.
:::

::: answer chk:varp-euler-lagrange
1. Phương trình là $(t\,q')' = 0$. Vậy $q' = A/t$ và $q = A\log t + B$. Lagrangian phụ thuộc vào $t$. Ở đây $q'L_v - L = \frac12 t\,q'^2 = A^2/(2t)$ không phải là hằng số với $A \ne 0$.
2. Không. Dọc theo $y = c$ ta có $L_v = 0$, nhưng $L_y = -\frac{1}{2\sqrt{2g}}\,c^{-3/2} \ne 0$. Đây là @pit:varp-constants.
3. Đường xicloit với $r = 1$ đi qua điểm này tại $\theta_1 = \pi/2$. Theo phần 2 của @prop:varp-brachistochrone nó là đường duy nhất. Thời gian là $\frac\pi2/\sqrt{9.81} = 0.501517$ s.
:::

::: answer chk:varp-hamilton
1. Chuyển động là $x = dt/T$, với tác dụng $\frac12 m(d/T)^2 T = md^2/(2T)$. Với $h$ có $h(0) = h(T) = 0$, số hạng chéo là $m\frac dT\int h' \, dt = 0$. Vậy $S(x + h) = S(x) + \frac m2\int h'^2 \, dt$, lớn hơn với $h \ne 0$.
2. Tác dụng của $x = 0$ là $0$. Đường cong $\sin(\pi t/4)$ có tác dụng $\frac12 I = -0.383150$, theo @eq:varp-second-variation-sine. Đường cong $\sin(\pi t/2)$ có $I = \frac42(\frac{4\pi^2}{16} - 1) = 2.934802$, và tác dụng $1.467401$.
3. Tác dụng của mỗi đường cong trên $[a, b]$ thay đổi một lượng $-c(b - a)$. Đây là cùng một số với mọi đường cong, nên các đường cong dừng vẫn như cũ.
:::

::: answer chk:varp-constraints
1. Ở đây $L = y'^2$ và $K = y$. Không đường cong nào dừng đối với $G$, vì $K_y = 1$. Vậy $2y'' = -\lambda$, và với hai đầu thì $y = \frac\lambda4 x(1 - x)$. Ràng buộc cho $\frac{\lambda}{24} = 1$. Vậy $\lambda = 24$ và $y = 6x(1 - x)$.
2. Với nửa đường tròn phía trên trục, chạy theo chiều kim đồng hồ, $y_0 = 0$. Tại đỉnh $x'/\lvert v \rvert = 1$ và $y = R$, nên $\lambda = R = \ell/\pi$. Mặt khác $A(\ell) = \ell^2/(2\pi)$ và $A'(\ell) = \ell/\pi$. Vậy $\lambda = A'(\ell)$: nhân tử là phần diện tích tăng thêm trên mỗi đơn vị dây thừng.
3. Định lý hàm ẩn cần $\partial_u\Phi(0, 0) = \delta G(q)[h_1] \ne 0$. Khi đó nó hiệu chỉnh $q + sh$ bằng một bội của $h_1$, để ràng buộc được thỏa mãn.
:::

::: answer chk:varp-geodesics
1. Từ $L = \frac12(r'^2 + r^2\theta'^2)$ ta được $r'' - r\theta'^2 = 0$ và $(r^2\theta')' = 0$, tức là $\theta'' + \frac2r r'\theta' = 0$. Vậy $\Gamma^r_{\theta\theta} = -r$ và $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$. Các ký hiệu khác bằng $0$.
2. Với góc $\varphi$ và $z$, mêtric là $d\varphi^2 + dz^2$. Vậy $\varphi'' = z'' = 0$, và $\varphi$ và $z$ là các hàm affine của $t$. Các chuyển động là trạng thái nghỉ, các đường tròn, các đường thẳng đứng và các đường xoắn ốc. Một đường trắc địa từ $(1, 0, 0)$ đến $(1, 0, 1)$ quay một góc $2\pi k$ với một số nguyên $k$. Có vô số đường như vậy, với các độ dài $\sqrt{1 + 4\pi^2k^2}$.
3. Mêtric Jacobi là $2gy(dx^2 + dy^2)$, và thời gian đi xuống là độ dài theo $(dx^2 + dy^2)/(2gy)$. Hai thừa số là nghịch đảo của nhau. Các đường trắc địa của mêtric thứ nhất là các đường bay tự do, tức là các parabol và các đường thẳng đứng. Các đường trắc địa của mêtric thứ hai chứa các đường xicloit.
:::

::: answer chk:varp-maupertuis
1. Động lượng là $mv$, nên $S_0 = mvd = d\sqrt{2mE}$. Tác dụng là $S = \frac12 mv^2T = ET = md^2/(2T)$. Vậy $S_0 = 2ET$.
2. Mọi họ trơn các đường cong từ $A$ đến $B$ được chạy với tốc độ không đổi $\sqrt{2E/m}$. Thời gian là độ dài chia cho tốc độ này, nên mọi đường cong khác mất nhiều thời gian hơn đoạn thẳng.
3. $\sin\alpha_2 = \frac43\sin\alpha_1$ lớn hơn $1$ với $\sin\alpha_1 > \frac34$, tức là với $\alpha_1$ lớn hơn $48.59$ độ. Khi đó ánh sáng bị phản xạ tại mặt nước.
:::

## Lời giải

::: solution exr:varp-lines
Ở đây $L_y = 0$ và $L_v = y'/\sqrt{1 + y'^2}$. Phương trình là $\frac{d}{dx}\big(y'/\sqrt{1 + y'^2}\big) = 0$. Hàm $w/\sqrt{1 + w^2}$ tăng nghiêm ngặt theo $w$, với đạo hàm $(1 + w^2)^{-3/2}$. Vậy $y'/\sqrt{1 + y'^2}$ không đổi khi và chỉ khi $y'$ là một hằng số $m$, tức là khi $y = mx + c$.
:::

::: solution exr:varp-oscillator-equation
$L_v = x'$ và $L_x = -x$, nên phương trình là $x'' = -x$. Tích phân đầu là $x' \cdot x' - L = \frac12 x'^2 + \frac12 x^2$, tức năng lượng. Các nghiệm có $x(0) = 0$ là $x = c\sin t$, và $x(T) = c\sin T$. Nếu $T$ không phải là bội của $\pi$, có đúng một đường cong dừng, $\sin t/\sin T$. Nếu $T = k\pi$ với $k \ge 1$, thì $x(T) = 0$ với mỗi $c$, và không có đường nào.
:::

::: solution exr:varp-beltrami
Dọc theo đường cong $C^2$ $q$ các hàm $L_v$ và $L$ là $C^1$ theo $t$. Vì $L$ không phụ thuộc vào $t$, quy tắc dây chuyền cho $\frac{d}{dt}L = L_q \cdot q' + L_v \cdot q''$. Vậy
$$ \frac{d}{dt}\big(q' \cdot L_v - L\big) = q'' \cdot L_v + q' \cdot \frac{d}{dt}L_v - L_q \cdot q' - L_v \cdot q'' = q' \cdot \Big(\frac{d}{dt}L_v - L_q\Big) . $$
Nếu $q$ là nghiệm của phương trình Euler-Lagrange, vế phải bằng $0$, và vế trái là đạo hàm của một hằng số.

Ngược lại, cho $n = 1$ và giả sử tích phân đầu đúng. Tích của $q'$ và hàm liên tục $f = \frac{d}{dt}L_v - L_q$ bằng $0$. Vậy $f(t) = 0$ tại mỗi $t$ có $q'(t) \ne 0$. Những điểm như vậy có trong mỗi khoảng con, nên chúng trù mật, và $f = 0$ do tính liên tục.
:::

::: solution exr:varp-total-derivative
Dọc theo một đường cong $C^1$ $q$ số hạng thêm vào là $\frac{d}{dt}F(q(t), t)$. Vậy các phiếm hàm thỏa mãn $\tilde{S}(q) = S(q) + F(q(b), b) - F(q(a), a)$. Trong một biến phân với hai đầu cố định, hai số hạng cuối không thay đổi. Vậy $\tilde{S}(q_s)$ và $S(q_s)$ có cùng đạo hàm tại $s = 0$, và cùng các đường cong là dừng. Số hạng thêm vào $\sum_i F_{q^i}v^i + F_t$ là $C^1$, nên $\tilde{L}$ là một Lagrangian theo nghĩa của @def:varp-functional.
:::

::: solution exr:varp-catenary
Cho $D = \sqrt{1 + y'^2}$. Khi đó $L_y = D$ và $L_v = yy'/D$. Vì $\frac{d}{dx}(y'/D) = y''/D^3$, phương trình là
$$ \frac{y'^2}{D} + \frac{y\,y''}{D^3} = D . $$
Nhân với $D^3$: $y'^2D^2 + y\,y'' = D^4$. Vì $D^4 - y'^2D^2 = D^2(D^2 - y'^2) = D^2$, điều này là $y\,y'' = 1 + y'^2$. Mọi bước đều có thể đảo ngược.

Đường dây xích $y = c\cosh((x - x_0)/c)$ có $y' = \sinh((x - x_0)/c)$ và $y'' = \frac1c\cosh((x - x_0)/c)$. Vậy $y\,y'' = \cosh^2((x - x_0)/c) = 1 + y'^2$.

Giờ cho $y$ là một nghiệm bất kỳ, và lấy một điểm $x_1$ với $y(x_1) = y_1 > 0$ và $y'(x_1) = m$. Đặt $c = y_1/\sqrt{1 + m^2}$, và chọn $x_0$ với $\sinh((x_1 - x_0)/c) = m$. Đường dây xích với các hằng số này có tại $x_1$ hệ số góc $m$ và giá trị $c\sqrt{1 + m^2} = y_1$. Phương trình $y'' = (1 + y'^2)/y$ có vế phải trơn với $y > 0$. Theo @thm:exu-picard-lindelof hai nghiệm có cùng các giá trị ban đầu trùng nhau trên khoảng chung của chúng. Vậy $y$ là một mẩu của đường dây xích này.
:::

::: solution exr:varp-half-circles
Cho $D = \sqrt{1 + y'^2}$ và $L = D/y$. Khi đó $L_v = y'/(yD)$ và $L_y = -D/y^2$. Phương trình là
$$ \frac{y''}{yD^3} - \frac{y'^2}{y^2D} = -\frac{D}{y^2} . $$
Nhân với $y^2D^3$. Vì $D^4 - y'^2D^2 = D^2$, nó trở thành $y\,y'' = -(1 + y'^2)$.

Trên nửa đường tròn $y = \sqrt{R^2 - (x - x_0)^2}$ ta có $y\,y' = -(x - x_0)$, và thêm một lần lấy đạo hàm cho $y'^2 + y\,y'' = -1$. Vậy các nửa đường tròn có tâm trên trục là nghiệm. Cho $y$ là một nghiệm bất kỳ với $y(x_1) = y_1$ và $y'(x_1) = m$. Nửa đường tròn với $x_0 = x_1 + y_1m$ và $R = y_1\sqrt{1 + m^2}$ có cùng các giá trị tại $x_1$. Phương trình $y'' = -(1 + y'^2)/y$ trơn với $y > 0$, nên theo @thm:exu-picard-lindelof $y$ là một cung của nửa đường tròn này. Nó không thể đi quá một đầu, vì $y$ sẽ bằng $0$ ở đó.
:::

::: solution exr:varp-fundamental
Giả sử $f \ne 0$. Do tính liên tục có một thành phần $i$ và một điểm $t_0$ với $a < t_0 < b$ và $f^i(t_0) \ne 0$. Đổi dấu của $f$ nếu cần, để $f^i(t_0) = 2\mu > 0$. Do tính liên tục có $R > 0$ sao cho $[t_0 - R, t_0 + R] \subset (a, b)$ và $f^i(t) \ge \mu$ với $\lvert t - t_0 \rvert \le R$. Cho $\beta(t) = b_{R/2,R}(t - t_0)$ với hàm bướu @eq:pou-bump-rn cho $n = 1$. Theo @lem:pou-step nó trơn với giá trị trong $[0, 1]$, nó bằng $1$ với $\lvert t - t_0 \rvert \le R/2$, và bằng $0$ với $\lvert t - t_0 \rvert \ge R$. Cho $h$ có thành phần $h^i = \beta$ và mọi thành phần khác bằng $0$. Nó trơn và triệt tiêu gần $a$ và $b$. Nhưng
$$ \int_a^b f \cdot h \, dt = \int_{t_0 - R}^{t_0 + R} f^i\beta \, dt \ge \int_{t_0 - R/2}^{t_0 + R/2} \mu \, dt = \mu R > 0 , $$
một mâu thuẫn. Vậy $f = 0$ trên $(a, b)$, và do tính liên tục cả trên $[a, b]$.
:::

::: solution exr:varp-great-circles
Lagrangian $L = \sqrt{1 + \sin^2\theta\,\varphi'^2}$ không phụ thuộc vào $\varphi$. Vậy
$$ L_{\varphi'} = \frac{\sin^2\theta\,\varphi'}{\sqrt{1 + \sin^2\theta\,\varphi'^2}} = k $$
không đổi. Nếu $k = 0$, thì $\varphi$ không đổi, và đường cong nằm trên một kinh tuyến, trong một mặt phẳng qua tâm. Cho $k \ne 0$. Một phép phản xạ $\varphi \to -\varphi$ đổi dấu của $k$, nên cho $k > 0$. Công thức cho $k < \sin\theta \le 1$ dọc theo đường cong. Giải ra $\varphi' > 0$ ta được
$$ \varphi' = \frac{k}{\sin\theta\sqrt{\sin^2\theta - k^2}} . $$
Đặt $w = \cot\theta$, nên $dw/d\theta = -1/\sin^2\theta$ và $\sin^2\theta = 1/(1 + w^2)$. Khi đó
$$ \frac{d\varphi}{dw} = -\frac{k\sin\theta}{\sqrt{\sin^2\theta - k^2}} = -\frac{k}{\sqrt{1 - k^2 - k^2w^2}} . $$
Đây là đạo hàm của $\arccos(w/A)$ với $A = \sqrt{1 - k^2}/k$. Vậy $\varphi - \varphi_0 = \arccos(w/A)$, tức là $\cot\theta = A\cos(\varphi - \varphi_0)$. Nhân với $\sin\theta$. Với $x = \sin\theta\cos\varphi$, $y = \sin\theta\sin\varphi$ và $z = \cos\theta$ điều này là
$$ z = A(x\cos\varphi_0 + y\sin\varphi_0) , $$
phương trình của một mặt phẳng qua tâm.
:::

::: solution exr:varp-tautochrone
Theo sự bảo toàn năng lượng, tốc độ tại tham số $\theta$ là $\sqrt{2g(y(\theta) - y(\theta_0))} = \sqrt{2gr(\cos\theta_0 - \cos\theta)}$. Phần tử độ dài là $r\sqrt{2(1 - \cos\theta)} \, d\theta$. Vậy thời gian là
$$ T = \sqrt{\frac rg}\int_{\theta_0}^\pi \sqrt{\frac{1 - \cos\theta}{\cos\theta_0 - \cos\theta}} \, d\theta . $$
Cho $w = \cos(\theta/2)$ và $w_0 = \cos(\theta_0/2) \in (0, 1]$. Khi đó $1 - \cos\theta = 2\sin^2(\theta/2)$, $\cos\theta_0 - \cos\theta = 2(w_0^2 - w^2)$ và $dw = -\frac12\sin(\theta/2) \, d\theta$. Trên $[\theta_0 + \delta, \pi]$ phép thế cho $2\int_0^{w_1} dw/\sqrt{w_0^2 - w^2} = 2\arcsin(w_1/w_0)$, với $w_1 = \cos((\theta_0 + \delta)/2)$. Khi $\delta \to 0$, $w_1 \to w_0$ và giá trị tiến đến $\pi$. Vậy tích phân suy rộng hội tụ, và $T = \pi\sqrt{r/g}$ với mỗi $\theta_0$. Với $r = 1$ và $g = 9.81$ thời gian này là $1.00303$ s. Huygens đã chứng minh tính chất này của đường xicloit và dùng nó cho đồng hồ quả lắc của ông.
:::

::: solution exr:varp-snell
Thời gian là
$$ T(x) = \frac{\sqrt{x^2 + a^2}}{v_1} + \frac{\sqrt{(d - x)^2 + b^2}}{v_2} . $$
Hàm $\sqrt{x^2 + a^2}$ có đạo hàm cấp hai $a^2(x^2 + a^2)^{-3/2} > 0$, và điều tương tự đúng với số hạng thứ hai. Vậy $T'' > 0$ và $T'$ tăng nghiêm ngặt trên $\mathbb{R}$. Mà
$$ T'(x) = \frac{1}{v_1}\frac{x}{\sqrt{x^2 + a^2}} - \frac{1}{v_2}\frac{d - x}{\sqrt{(d - x)^2 + b^2}} , $$
nên $T'(0) < 0 < T'(d)$. Theo định lý giá trị trung gian $T'$ có một không điểm $x^*$ trong $(0, d)$, và chỉ một. Vì $T' < 0$ ở bên trái $x^*$ và $T' > 0$ ở bên phải, $x^*$ là cực tiểu duy nhất. Hai phân số trong $T'(x^*)$ là $\sin\alpha_1$ và $\sin\alpha_2$, cho @eq:varp-snell.
:::

::: solution exr:varp-short-minimum
*Bước 1.* Cho $c_k = \cos\frac{k\pi t}{T}$ và $s_k = \sin\frac{k\pi t}{T}$ với $k \ge 1$. Trong không gian các hàm liên tục trên $[0, T]$ với tích trong $\int_0^T fg \, dt$, các hàm $\sqrt{2/T}\,c_k$ lập thành một hệ trực chuẩn, và các hàm $\sqrt{2/T}\,s_k$ cũng vậy. Vì $h(0) = h(T) = 0$, tích phân từng phần cho
$$ \frac2T\int_0^T h'c_k \, dt = \frac2T \cdot \frac{k\pi}{T}\int_0^T h\,s_k \, dt = \frac{k\pi}{T}\,b_k . $$
Bất đẳng thức Bessel cho $h'$ cho $\frac T2\sum_{k \le N} \frac{k^2\pi^2}{T^2}b_k^2 \le \int_0^T h'^2 \, dt$ với mỗi $N$, và do đó với tổng vô hạn.

*Bước 2.* Mở rộng $h$ lên $[-T, T]$ thành một hàm lẻ, rồi lên $\mathbb{R}$ với chu kỳ $2T$. Mở rộng này liên tục, vì $h(0) = h(T) = 0$. Cho $\varepsilon > 0$. Sau một phép đổi thang, @cor:sw-trigonometric cho một đa thức lượng giác thực $P$ có chu kỳ $2T$ với $\lvert h - P \rvert < \varepsilon$. Phần lẻ $\frac12(P(t) - P(-t))$ là một tổ hợp tuyến tính của $s_1, \dots, s_N$ với một $N$ nào đó. Nó cũng gần $h$ hơn $\varepsilon$, vì $h$ lẻ. Trong các tổ hợp tuyến tính của $s_1, \dots, s_N$, phép chiếu trực giao $\sum_{k \le N} b_ks_k$ gần $h$ nhất theo chuẩn của tích trong. Vậy
$$ 0 \le \int_0^T h^2 \, dt - \frac T2\sum_{k \le N} b_k^2 = \int_0^T \Big( h - \sum_{k \le N} b_ks_k \Big)^2 dt \le \varepsilon^2T . $$
Vì $\varepsilon$ tùy ý, $\int_0^T h^2 \, dt = \frac T2\sum_{k \ge 1} b_k^2$.

*Bước 3.* Hai bước trên cho
$$ \int_0^T h'^2 \, dt \ge \frac T2\sum_{k \ge 1}\frac{k^2\pi^2}{T^2}b_k^2 \ge \frac{\pi^2}{T^2}\int_0^T h^2 \, dt . $$
Vậy $I(h) \ge (1 - T^2/\pi^2)\int_0^T h'^2 \, dt$ với mỗi $T$.

Cho $T < \pi$. Nếu $h \ne 0$, thì $h$ không phải là hàm hằng, vì $h(0) = 0$. Vậy $\int h'^2 \, dt > 0$ và $I(h) > 0$. Theo @eq:varp-second-variation chuyển động có tác dụng nhỏ nhất, và không đường cong nào khác có tác dụng này.

Cho $T = \pi$. Khi đó $I(h) \ge \frac\pi2\sum_k (k^2 - 1)b_k^2 \ge 0$. Nếu $I(h) = 0$, thì $b_k = 0$ với $k \ge 2$. Theo bước 2, $\int_0^\pi (h - b_1\sin t)^2 \, dt = 0$, nên $h = b_1\sin t$. Ngược lại, $I(c\sin t) = c^2\int_0^\pi \cos 2t \, dt = 0$.

Cho $T > \pi$. Với $h = s_k$ ta có $I(s_k) = \frac T2\big(\frac{k^2\pi^2}{T^2} - 1\big)$. Giá trị này âm với $k = 1$ và dương với $k > T/\pi$. Vì $I(\eta h) = \eta^2I(h)$, có những đường cong $x + \eta s_k$ gần $x$ tùy ý có tác dụng nhỏ hơn, và những đường khác có tác dụng lớn hơn.
:::

::: solution exr:varp-hamilton-principle
Cho $\gamma$ là một chuyển động và $\gamma_s$ là một biến phân với hai đầu cố định. Trường $h(t) = \partial_s\gamma_s(t)|_{s=0}$ của nó là một vectơ tiếp xúc của $Q$ tại $\gamma(t)$. Đường cong $\gamma$ được phủ bởi các miền bản đồ mở. Do tính compact có các điểm cắt $a = t_0 < \dots < t_k = b$ sao cho $\gamma([t_{i-1}, t_i])$ nằm trong miền của một bản đồ $q_{(i)}$. Lại do tính compact, $\gamma_s([t_{i-1}, t_i])$ nằm trong cùng miền ấy với $\lvert s \rvert$ nhỏ. Trong bản đồ này dùng @thm:varp-first-variation trên $[t_{i-1}, t_i]$. Vì $\gamma$ là nghiệm của các phương trình Lagrange, tích phân trong @eq:varp-first-variation-parts bằng $0$. Vậy
$$ \frac{d}{ds}S(\gamma_s)\Big|_{s=0} = \sum_{i=1}^k \big[ L_v \cdot h \big]_{t_{i-1}}^{t_i} , $$
trong đó $L_v \cdot h$ được tính trong bản đồ thứ $i$. Nhưng
$$ L_v \cdot h = \frac{d}{d\eta}L\big(\gamma(t), \gamma'(t) + \eta\,h(t), t\big)\Big|_{\eta=0} . $$
Vế phải chỉ dùng không gian vectơ $T_{\gamma(t)}Q$, nên nó có cùng giá trị trong mọi bản đồ. Các số hạng tại $t_1, \dots, t_{k-1}$ triệt tiêu lẫn nhau, và $h(a) = h(b) = 0$. Đạo hàm bằng $0$.

Ngược lại, cho $\gamma$ là dừng, và cho $q$ là một bản đồ có miền chứa $\gamma([c, d])$ với $a \le c < d \le b$. Cho $h \colon [c, d] \to \mathbb{R}^n$ trơn và triệt tiêu gần $c$ và $d$. Trong bản đồ cho $\gamma_s = q + sh$ trên $[c, d]$, và cho $\gamma_s = \gamma$ ở bên ngoài. Với $\lvert s \rvert$ nhỏ đây là một biến phân với hai đầu cố định. Theo @thm:varp-first-variation, $\int_c^d (L_q - \frac{d}{dt}L_v) \cdot h \, dt = 0$. Theo @lem:varp-fundamental, $\gamma$ là nghiệm của các phương trình Lagrange trên $[c, d]$ trong bản đồ $q$. Mỗi thời điểm nằm trong một khoảng như vậy, với mỗi bản đồ mà $\gamma$ gặp. Vậy $\gamma$ là một chuyển động.
:::

::: solution exr:varp-jacobi-metric
Cho $\gamma_s$ là một biến phân của $\gamma$ với hai đầu cố định. Vì $U(\gamma) < E$ trên khoảng compact $[a, b]$, các đường cong $\gamma_s$ ở lại trong $Q_E$ với $\lvert s \rvert$ nhỏ. Điều kiện năng lượng nói rằng $\lvert\gamma'\rvert_g^2 = 2(E - U(\gamma)) > 0$, nên $\gamma$ chính quy, và $\gamma_s$ chính quy với $\lvert s \rvert$ nhỏ. Vậy $A = \sqrt{2(E - U(\gamma_s))}$ và $B = \lvert\gamma_s'\rvert_g$ là các hàm trơn dương của $(s, t)$, và $A = B$ tại $s = 0$. Độ dài của $\gamma_s$ theo $g_E$ là $\int_a^b AB \, dt$. Tác dụng là
$$ S(\gamma_s) = \int_a^b \big( \tfrac12B^2 - U(\gamma_s) \big) \, dt = \int_a^b \tfrac12(A^2 + B^2) \, dt - E(b - a) . $$
Tại $s = 0$,
$$ \partial_s(AB) = B\,\partial_sA + A\,\partial_sB = A\,\partial_sA + B\,\partial_sB = \partial_s\big( \tfrac12(A^2 + B^2) \big) . $$
Vậy độ dài theo $g_E$ và tác dụng có cùng đạo hàm tại $s = 0$, với mỗi biến phân. Cái này triệt tiêu với mọi biến phân khi và chỉ khi cái kia cũng vậy. Theo @thm:varp-hamilton-principle đây là khẳng định cần chứng minh.
:::

::: solution exr:varp-isoperimetric-circle
1. Một đường cong kín chính quy không dừng đối với độ dài. Theo @ex:varp-lines một đường cong dừng là một đoạn thẳng chạy theo một chiều, và hai đầu của nó khác nhau. Vậy @prop:varp-isoperimetric áp dụng được với $L = y\,v_x$ và $K = \lvert v \rvert$. Các phương trình là @eq:varp-dido, và như trong @ex:varp-semicircle-multiplier chúng cho $(x - x_0)^2 + (y - y_0)^2 = \lambda^2$. Ở đây $\lambda \ne 0$, vì một đường cong chính quy không phải là một điểm. Vậy đường cong chuyển động trên một đường tròn. Nó chính quy, nên nó chạy theo một chiều. Nó bắt đầu và kết thúc tại $P$, nên nó chạy quanh cả đường tròn một hoặc nhiều lần.
2. Theo @thm:arc-length-parametrization cho đường cong có tốc độ không đổi trên $[0, 2\pi]$. Cho $P$ và $P'$ là các điểm của nó tại các thời điểm $0$ và $\pi$. Quay và tịnh tiến mặt phẳng sao cho $P$ và $P'$ nằm trên trục $x$. Điều này không thay đổi diện tích có dấu. Mỗi nửa có độ dài $\ell/2$ và có hai đầu trên trục. Theo @prop:varp-semicircle, với mỗi nửa $\int y\,x' \, dt \le (\ell/2)^2/(2\pi) = \ell^2/(8\pi)$. Tổng là $A \le \ell^2/(4\pi)$.

   Giả sử đẳng thức xảy ra. Khi đó nó xảy ra với cả hai nửa, và mỗi nửa là một nửa đường tròn có hai đầu trên trục, chạy theo chiều kim đồng hồ, có độ dài $\ell/2$ và do đó có bán kính $\ell/(2\pi)$. Nửa thứ nhất đi từ $P$ đến $P'$ và nửa thứ hai từ $P'$ đến $P$, nên cả hai có đường kính $PP'$. Cả hai chạy theo chiều kim đồng hồ, nên một nửa ở phía trên trục và nửa kia ở phía dưới nó. Cùng nhau chúng là một đường tròn chạy một lần theo chiều kim đồng hồ. Ngược lại, một đường tròn như vậy có $A = \pi R^2$ và $\ell = 2\pi R$, nên $\ell^2 = 4\pi A$.
:::

::: solution exr:varp-bernoulli
1. Tại mỗi ranh giới giữa hai lớp @eq:varp-snell cho $\sin\alpha/v = \sin\alpha'/v'$ với các tốc độ của hai lớp. Với $v = \sqrt{2gy}$ thương $\sin\alpha/\sqrt y$ như nhau trong mọi lớp. Trong giới hạn, ta đòi hỏi ở một tia trơn rằng $\sin\alpha/\sqrt y$ không đổi dọc theo nó. Góc với phương thẳng đứng có $\sin\alpha = dx/\sqrt{dx^2 + dy^2} = 1/\sqrt{1 + y'^2}$. Hằng số này dương. Viết nó là $1/\sqrt{2r}$ và bình phương: $y(1 + y'^2) = 2r$.
2. Khi tia đi xuống, $y' = \sqrt{(2r - y)/y}$, nên $dx = \sqrt{y/(2r - y)} \, dy$. Với $y = r(1 - \cos\theta)$, $0 < \theta < \pi$,
$$ \sqrt{\frac{y}{2r - y}} = \sqrt{\frac{1 - \cos\theta}{1 + \cos\theta}} = \tan\frac\theta2 , \qquad dx = \tan\frac\theta2 \cdot r\sin\theta \, d\theta = 2r\sin^2\frac\theta2 \, d\theta = r(1 - \cos\theta) \, d\theta . $$
Với $x = 0$ tại $\theta = 0$ điều này cho $x = r(\theta - \sin\theta)$, đường xicloit.
3. Cho $A$ là gốc tọa độ, cho $B = (a, b)$ với $a, b > 0$, và cho nhịp có bán kính $r_0$. Một điểm của nhịp nằm trên đường thẳng $AB$ khi và chỉ khi $x/y = a/b$. Trong chứng minh phần 2 của @prop:varp-brachistochrone ta đã thấy rằng điều này đúng với đúng một $\theta_1 \in (0, 2\pi)$. Vậy có đúng một điểm $Q$ như vậy, với khoảng cách $AQ > 0$. Phép co giãn theo hệ số $\rho = AB/AQ$ từ $A$ đưa $Q$ đến $B$. Nó đưa nhịp có bán kính $r_0$ đến nhịp có bán kính $\rho r_0$ từ $A$, vì cả hai tọa độ tỉ lệ với bán kính. Vậy nhịp được co giãn là đường xicloit của phần 2 của mệnh đề, và theo phần 3 nó là đường đoản thời trong các đồ thị.
4. Nó không chứng minh phần 3. Định luật khúc xạ là một điều kiện cho một đường đi dừng, và nó chỉ đúng với một tia trơn sau một giới hạn cần được chứng minh. Vậy lập luận này tìm ra ứng viên duy nhất. Việc đường xicloit nhanh hơn mọi đồ thị khác là một phát biểu riêng, và @prop:varp-brachistochrone chứng minh nó bằng tính lồi.
:::

::: solution exr:varp-euler
1. Phần tử độ dài là $\sqrt{r^2 + r'^2} \, d\theta$, nên tích phân là $\int v(r)\sqrt{r^2 + r'^2} \, d\theta$. Lagrangian của nó không phụ thuộc vào $\theta$. Tích phân đầu là
$$ r'\,\frac{v\,r'}{\sqrt{r^2 + r'^2}} - v\sqrt{r^2 + r'^2} = -\frac{v\,r^2}{\sqrt{r^2 + r'^2}} . $$
Vậy $v\,r^2/\sqrt{r^2 + r'^2} = C$ không đổi.
2. Tại một điểm của quỹ đạo, các vectơ đơn vị $\mathbf{e}_r$ và $\mathbf{e}_\theta$ cho hướng tiếp tuyến $(r'\mathbf{e}_r + r\mathbf{e}_\theta)/\sqrt{r^2 + r'^2}$. Vị trí là $r\mathbf{e}_r$. Khoảng cách từ tâm đến tiếp tuyến là độ dài của phần của $r\mathbf{e}_r$ vuông góc với tiếp tuyến, $P = r \cdot r/\sqrt{r^2 + r'^2}$. Vậy $vP = C$: tốc độ tỉ lệ nghịch với khoảng cách từ tâm đến tiếp tuyến. Với một khối lượng đơn vị $vP = \lvert\mathbf{x} \times \mathbf{x}'\rvert$ là độ dài của mômen động lượng. Theo @cor:nwtn-areal nó gấp đôi tốc độ quét diện tích, nên kết quả của Euler là định luật diện tích.
3. Ở đây $v^2 = 2(E + u)$ với $u = 1/r$. Vì $r' = -u'/u^2$, ta có $r^2 + r'^2 = (u^2 + u'^2)/u^4$, và phần 1 trở thành $C^2 = v^2/(u^2 + u'^2)$. Vậy
$$ u'^2 + u^2 = \frac{2(E + u)}{C^2} . $$
Đạo hàm là $2u'(u'' + u - 1/C^2) = 0$. Các điểm có $u' = 0$ là cô lập, nên $u'' + u = 1/C^2$ đúng ở khắp nơi do tính liên tục. Các nghiệm là $u = \frac{1}{C^2}(1 + e\cos(\theta - \theta_0))$ với $e > 0$, tức là
$$ r = \frac{C^2}{1 + e\cos(\theta - \theta_0)} . $$
Đây là các đường conic của @thm:nwtn-kepler-orbit với $p = C^2 = \lvert\mathbf{M}\rvert^2$.
4. Nguyên lý cần một tốc độ chỉ phụ thuộc vào vị trí, như định luật năng lượng cho nó. Với lực cản $-kv$ và không có lực nào khác, $v\,dv/ds = -kv$. Vậy $v = v_0 - ks$, trong đó $s$ là độ dài của đường đi mà vật đã đi qua. Tốc độ tại một điểm phụ thuộc vào đường đi đến đó. Khi đó $\int v \, ds$ không phải là tích phân của một hàm của vị trí và hướng, và năng lượng không phải là hằng số. @thm:varp-maupertuis không áp dụng được.
:::

::: solution exr:varp-compute
1. Với con lắc $U = -\cos q$, nên $U' = \sin q$ và $U'' = \cos q$. Lời gọi là `DiscretePath(math.Sin, math.Cos, 0, 1, 2, n)`. Nó không cho trụ âm nào và cho các giá trị

   | $n$ | $q(1)$ | $v_h$ |
   | --- | --- | --- |
   | $20$ | $0.844864$ | $0.995157$ |
   | $200$ | $0.844489$ | $0.996138$ |

2. Cho $F(v)$ là `Shoot(math.Sin, 0, v, 2, 2000)` trừ $1$. Phép chia đôi giữa $0.5$ và $1.9$ cho $v = 0.996148$, và chuyển động có $q(1) = 0.844485$. Các sai số của $q(1)$ là $3.8 \cdot 10^{-4}$ và $3.8 \cdot 10^{-6}$, và các sai số của $v_h$ là $9.9 \cdot 10^{-4}$ và $9.9 \cdot 10^{-6}$. Cả hai giảm khoảng $100$ lần khi $n$ tăng $10$ lần, như với một sai số cấp $h^2$.
3. Cho $q$ là chuyển động và $\eta \ne 0$ là một hàm $C^1$ với $\eta(0) = \eta(2) = 0$. Vì $U'' = \cos q \le 1$, định lý Taylor cho $U(q + \eta) \le U(q) + U'(q)\eta + \frac12\eta^2$. Số hạng $\int (q'\eta' - U'(q)\eta) \, dt$ bằng $0$, vì $q$ là một chuyển động. Vậy
$$ S(q + \eta) - S(q) \ge \tfrac12\int_0^2 (\eta'^2 - \eta^2) \, dt > 0 $$
theo phần 1 của @prop:varp-short-minimum, vì $2 < \pi$. Vậy chuyển động là đường cong duy nhất có tác dụng nhỏ nhất, và chỉ có một chuyển động với hai đầu này.
:::

::: solution exr:varp-lean-stationary
Đạo hàm của một hàm thực tại một cực tiểu địa phương bằng $0$, và `hmin.hasDerivAt_eq_zero` phát biểu điều này cho `HasDerivAt`.

```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E]
    (S : E → ℝ) (q h : E) (d : ℝ)
    (hmin : IsLocalMin (fun s : ℝ => S (q + s • h)) 0)
    (hd : HasDerivAt (fun s : ℝ => S (q + s • h)) d 0) :
    d = 0 :=
  hmin.hasDerivAt_eq_zero hd
```
:::
