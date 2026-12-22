---
title: "Lời giải"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/solutions.md
source_hash: "1d570a73"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgeo-opening
1. Đường đi có tốc độ không đổi và là một đường thẳng, nên $\gamma'' = 0$.
2. Vectơ $c'' = 4\gamma''$ vuông góc với mặt, nên $c$ thỏa mãn phương trình này. Đường cong $\gamma(t^2)$ thì không. Đạo hàm cấp hai của nó có phần tiếp xúc $2\gamma'(t^2)$.
3. Gia tốc của một đường tròn có tốc độ không đổi hướng về tâm của nó. Với xích đạo, tâm này là tâm của mặt cầu, nên gia tốc vuông góc với mặt cầu. Với các đường tròn khác, gia tốc có một phần tiếp xúc.
:::

::: answer chk:rgeo-geodesics
1. Ánh xạ $x \mapsto e^x$ là một phép đẳng cự lên $(0, \infty)$ với mêtric của $\mathbb{R}$. Vậy $x(t) = \log(at + b)$, xác định khi $at + b > 0$.
2. Không. Hai vận tốc có thể khác nhau. Trên mặt nón của @exr:rgeo-cone với $\beta < \pi$, một đường trắc địa tự cắt theo một góc.
3. Trên $(-\frac13, 2)$, theo $\gamma_{3v}(t) = \gamma_v(3t)$.
:::

::: answer chk:rgeo-exp
1. Với $|v| = \pi$. Cả đường tròn biến thành $-p$. Với $|v| < \pi$, đạo hàm có các thừa số $1$ và $\sin|v|/|v| > 0$.
2. Cả $\varphi \circ \varphi$ và ánh xạ đồng nhất đều cố định $p$ và có đạo hàm $1$ tại đó. Vậy chúng bằng nhau theo @thm:rgeo-isometry-rigidity.
3. Không. Một thành phần có số chiều $1$ là hoàn toàn trắc địa, nên nó là một đường trắc địa. Đường tròn này không phải là đường trắc địa.
:::

::: answer chk:rgeo-gauss
1. Ở đây $\exp_p v = p + v$, nên $A$ là ánh xạ đồng nhất.
2. Theo @eq:rgeo-exp-sphere, $|Aw|^2 = \sin^2(1) \, |w|^2 = 0.708 \, |w|^2$. Vậy $A$ không phải là một phép đẳng cự, mặc dù nó bảo toàn các tích với $v$.
3. Đó là $\frac12$. Với $|v|, |w| < \frac12$, hiệu $v - w$ ngắn hơn $1$, nên nó không phải là một phần tử khác không của dàn. Các vectơ $(\pm\frac12, 0)$ cho cùng một điểm.
:::

::: answer chk:rgeo-first-variation
1. Hàm $|\partial_t f|$ nói chung không có đạo hàm theo $s$ ở nơi nó bằng $0$. Công thức cũng chia cho $\ell$.
2. Hai đầu mút cho $\langle V(b), c'(b) \rangle - \langle V(a), c'(a) \rangle$ với $V(a) = V(b)$. Vậy các đường cong tới hạn là các đường trắc địa với $c'(b) = c'(a)$: các đường trắc địa đóng và các đường cong hằng.
3. Ta có $L = 1$ và $E = \frac12 \int_0^1 4t^2 \, dt = \frac23$. Vậy $L^2 = 1 \le 2E = \frac43$. Hai vế khác nhau vì tốc độ không phải là hằng số.
:::

::: answer chk:rgeo-convex
1. Các khoảng có độ dài không quá $\pi$. Một khoảng dài hơn chứa hai điểm đối nhau, và giữa hai điểm này có hai đường trắc địa ngắn nhất.
2. Có. Hình cầu này là ảnh của một hình cầu bán kính $\frac14$ trong $\mathbb{R}^2$. Hai điểm của nó có các điểm nâng ở đó cách nhau một khoảng nhỏ hơn $\frac12 = \operatorname{inj}$, và đoạn thẳng giữa hai điểm nâng nằm trong hình cầu. Ảnh của đoạn thẳng này là đường trắc địa ngắn nhất duy nhất.
3. Ta có $h(x) = \int_0^x \frac{d\tau}{1 - \tau^2} = \operatorname{artanh} x$.
:::

::: answer chk:rgeo-symmetry
1. Các phép tịnh tiến cho các thành phần của $\gamma'$. Phép quay $x \mapsto e^{tA} x$ với $A$ phản đối xứng cho $\langle A\gamma, \gamma' \rangle$, tức là mômen động lượng.
2. Ta có $c = 3 \sin 30^\circ = 1.5$, và $2 + \cos r = 1.5$ đúng với $r = \pm\frac{2\pi}{3}$.
3. Đó là ảnh của các đường thẳng $x + tv$. Các nhóm con một tham số là ảnh của các đường thẳng qua $0$.
:::

::: answer chk:rgeo-submersions
1. Các đường có thành phần trong $F$ là hằng.
2. Nâng từ $t = 0$ đến $t = 2\pi$ phủ đường trắc địa đóng hai lần. Các điểm tại $t$ và $t + \pi$ là $\zeta$ và $-\zeta$, và chúng nằm trên cùng một thớ.
3. Đó là $\frac{\pi}{2}$. Theo @eq:rgeo-cpn, một đường trắc địa từ $[z]$ có độ dài $s \in (\frac{\pi}{2}, \pi]$ kết thúc ở một điểm mà hướng ngược lại đi đến sau độ dài $\pi - s$. Vậy không có khoảng cách nào lớn hơn $\frac{\pi}{2}$. Theo @ex:rgeo-cpn, các điểm $[\cos t \, z + \sin t \, w]$ với $t < \frac{\pi}{2}$ cách $[z]$ một khoảng $t$, nên khoảng cách của $[w]$ là $\frac{\pi}{2}$.
:::

::: answer chk:rgeo-computing
1. Tốc độ $|\gamma'|$ không đổi dọc theo một đường trắc địa. Độ dài Euclid của $(\dot{x}^1, \dot{x}^2)$ phụ thuộc vào tọa độ và không phải là hằng số.
2. Đó là $2n + 1$ lần: $2n$ lần cho đạo hàm và một lần cho điểm cuối mới. Bước đầu tiên cần thêm một lần cho vectơ đầu tiên.
3. Ta có $\exp_p v = p + v$, và bước đầu tiên cho chính xác $v = q - p$.
:::

## Bài tập

::: solution exr:rgeo-cone
1. Một đường trắc địa của hình quạt là một đường thẳng, và nó đi tiếp qua hai cạnh được dán. Khi bạn lăn mặt nón trên mặt phẳng, đường trắc địa trở thành một đường thẳng duy nhất. Nếu nó không đi vào đỉnh, nó cách đỉnh một khoảng $\delta > 0$. Nhìn từ đỉnh, đường thẳng này phủ các hướng giữa hai hướng đối nhau, tức là một khoảng mở có độ dài $\pi$.
2. Đo góc từ chân đường vuông góc. Các điểm của đường thẳng tại các góc $\alpha_1 < \alpha_2$ là cùng một điểm của mặt nón khi và chỉ khi chúng cách đỉnh cùng một khoảng và $\alpha_2 - \alpha_1 = k\beta$ với $k \ge 1$. Vậy $\alpha_2 = -\alpha_1 = k\beta/2$, và số này phải nhỏ hơn $\frac{\pi}{2}$. Số điểm kép là số các $k \ge 1$ với $k\beta < 180^\circ$. Số này là $0$ với $\beta = 200^\circ$, là $1$ với $90^\circ$ và là $3$ với $50^\circ$.
:::

::: solution exr:rgeo-half-circle
Đó là một cung của một nửa đường tròn có tâm $(m, 0)$. Từ $m^2 + 1 = (1 - m)^2 + 1$ ta được $m = \frac12$ và bán kính $R = \frac{\sqrt5}{2}$. Với tốc độ đơn vị, nửa đường tròn là
$$ x = \tfrac12 + R \tanh t , \qquad y = \frac{R}{\cosh t} , $$
vì khi đó $x'^2 + y'^2 = R^2/\cosh^2 t = y^2$. Hai đầu mút có $\tanh t = \pm\frac{1}{\sqrt5}$. Vậy độ dài là
$$ 2 \operatorname{artanh} \tfrac{1}{\sqrt5} = \log \frac{\sqrt5 + 1}{\sqrt5 - 1} = \log \frac{3 + \sqrt5}{2} = 0.9624 . $$
:::

::: solution exr:rgeo-parallels
Với $r$ không đổi và $\theta' = 1/f$, phương trình thứ nhất của @eq:rgeo-geodesic là $0 = f f' \theta'^2$, và phương trình thứ hai đúng. Vậy đường tròn là một đường trắc địa khi và chỉ khi $f'(r) = 0$. Trên mặt xuyến, đó là xích đạo ngoài $r = 0$ và xích đạo trong $r = \pi$. Trên mặt dây xích, $f' = r/\sqrt{1 + r^2}$, nên chỉ có chỗ thắt $r = 0$.
:::

::: solution exr:rgeo-product
Trong các tọa độ tích, mêtric là một ma trận khối, và mỗi khối chỉ phụ thuộc vào các tọa độ của nhân tử tương ứng. Theo @eq:lcc-christoffel, các ký hiệu Christoffel hỗn hợp bằng $0$. Vậy @eq:rgeo-geodesic gồm một hệ cho mỗi nhân tử.

Các đường trắc địa của $S^2 \times \mathbb{R}$ là $(\sigma(t), \alpha t + \beta)$, trong đó $\sigma$ là một đường tròn lớn có tốc độ không đổi hoặc là một điểm. Một đường đóng có $\alpha = 0$. Vậy các đường trắc địa đóng là các đường tròn lớn trong các mặt cầu $S^2 \times \{\beta\}$.
:::

::: solution exr:rgeo-cylinder
1. Ánh xạ $(s, z) \mapsto (\rho \cos\frac{s}{\rho}, \rho \sin\frac{s}{\rho}, z)$ từ $\mathbb{R}^2$ đến mặt trụ là một phép đẳng cự địa phương. Hai điểm có cùng một ảnh khi và chỉ khi chúng khác nhau một bội của $(2\pi\rho, 0)$. Vậy $\exp_p$ là một vi phôi địa phương trên $T_pM$. Nó đơn ánh trên $B_{\pi\rho}(0)$, vì hiệu của hai vectơ ở đó ngắn hơn $2\pi\rho$. Các vectơ $(\pm\pi\rho, 0)$ cho cùng một điểm.
2. Cho $\gamma$ có tốc độ $\ell$. Khi đó $|r'| \le \ell$, nên trong một thời gian bị chặn, $r$ luôn nằm trong một khoảng compact $J$. Các vectơ có độ dài $\ell$ trên $J \times S^1$ là một tập compact. Theo @prop:vff-escape, đường trắc địa xác định với mọi thời gian.

Nhờ một phép quay, ta cho $\theta = 0$, và đặt $p = (r, 0)$ và $q = (r, \pi)$. Nửa đường tròn cho $d(p, q) \le \pi e^{-r}$. Giả sử $d(p, q) < \operatorname{inj}(p)$. Khi đó có đúng một đường trắc địa ngắn nhất từ $p$ đến $q$. Phép đẳng cự $\theta \mapsto -\theta$ cố định $p$ và $q$, nên nó biến đường trắc địa này thành chính nó, với cùng các thời điểm. Vậy đường trắc địa gồm các điểm bất động. Nhưng tập các điểm bất động là hợp của hai đường $\theta = 0$ và $\theta = \pi$, và hai đường này không gặp nhau. Đây là một mâu thuẫn, nên $\operatorname{inj}(p) \le d(p, q) \le \pi e^{-r}$.
:::

::: solution exr:rgeo-reparametrize
1. Nếu $c = \gamma \circ \tau$ với $\tau' > 0$, thì $c' = \tau' \gamma'(\tau)$ và $D_t c' = \tau'' \gamma'(\tau) = (\tau''/\tau') \, c'$. Ngược lại, cho $D_t c' = \lambda c'$. Ở đây $\lambda = \langle D_t c', c' \rangle/|c'|^2$ trơn. Gọi $\tau$ là một nghiệm của $\tau'' = \lambda \tau'$ với $\tau' = e^{\int \lambda} > 0$. Với $\gamma = c \circ \tau^{-1}$ ta có $c' = \tau' \gamma'(\tau)$, nên
$$ \lambda c' = D_t c' = \tau'' \gamma'(\tau) + \tau'^2 (D_t \gamma')(\tau) = \lambda c' + \tau'^2 (D_t \gamma')(\tau) . $$
Vậy $D_t \gamma' = 0$.
2. Theo @eq:lcc-half-plane-gamma, hai thành phần của $D_t c'$ là
$$ \ddot{x} - \frac{2 \dot{x} \dot{y}}{y} = -\cos t + 2 \cos t = \cos t , \qquad \ddot{y} + \frac{\dot{x}^2 - \dot{y}^2}{y} = -\sin t + \frac{\sin^2 t - \cos^2 t}{\sin t} = -\frac{\cos^2 t}{\sin t} . $$
Với $c' = (-\sin t, \cos t)$, đây là $\lambda c'$ với $\lambda = -\cot t$.
:::

::: solution exr:rgeo-parallel-gradient
1. Đạo hàm $(f \circ \gamma)' = \langle \operatorname{grad} f, \gamma' \rangle$ không đổi dọc theo $\gamma$, vì cả hai trường đều song song.
2. Độ dài $|\operatorname{grad} f|$ không đổi, vì liên thông này là liên thông mêtric và $M$ liên thông. Nó khác $0$, nên $df \ne 0$ ở mọi nơi, và mỗi tập mức là một đa tạp con nhúng với các không gian tiếp xúc $\ker df$. Nếu $\gamma$ xuất phát trong một tập mức và $df(\gamma'(0)) = 0$, thì $f \circ \gamma$ không đổi theo phần 1.
3. Trên một đa tạp compact $M$, hàm này có một giá trị lớn nhất, và $\operatorname{grad} f = 0$ ở đó. Độ dài của gradient không đổi, nên nó bằng $0$ ở mọi nơi.
:::

::: solution exr:rgeo-nearest
1. Theo @thm:rgeo-locally-shortest, có một đường trắc địa từ $p$ đến $q$ có độ dài $d(p, q)$. Mỗi đường cong từ $p$ đến một điểm $q'$ của $S$ có độ dài ít nhất là $d(p, q') \ge d(p, q)$. Vậy đường trắc địa này là một đường cong ngắn nhất từ đa tạp con $\{p\}$ đến $S$. Theo @cor:rgeo-perpendicular, nó vuông góc với $S$.
2. Bình phương khoảng cách từ $(0, 1)$ đến $(x, x^2)$ là $x^2 + (x^2 - 1)^2 = x^4 - x^2 + 1$. Đạo hàm $4x^3 - 2x$ của nó bằng $0$ tại $x = 0$ và $x = \pm\frac{1}{\sqrt2}$. Các giá trị là $1$ và $\frac34$. Vậy các điểm gần nhất là $(\pm\frac{1}{\sqrt2}, \frac12)$, ở khoảng cách $\frac{\sqrt3}{2}$. Cả ba không điểm đều cho các đường thẳng gặp parabol theo góc vuông. Đường thẳng đến $(0, 0)$ cũng vậy, nhưng nó không ngắn nhất.
:::

::: solution exr:rgeo-one-parameter
1. Theo @prop:lcc-killing, ánh xạ $v \mapsto \nabla_v X$ phản đối xứng. Với mỗi trường $Y$,
$$ \langle \nabla_X X, Y \rangle = -\langle \nabla_Y X, X \rangle = -\tfrac12 \, Y |X|^2 = 0 . $$
Vậy $\nabla_X X = 0$, và $D_t \gamma' = \nabla_X X = 0$ dọc theo một đường cong tích phân $\gamma$.
2. Đường cong tích phân của $X^L$ từ $x$ là $x \exp(tX)$. Vậy dòng gồm các phép tịnh tiến phải $x \mapsto x \exp(tX)$, và chúng là các phép đẳng cự. Vậy $X^L$ là một trường Killing. Độ dài của nó không đổi vì các phép tịnh tiến trái là các phép đẳng cự. Theo phần 1, đường cong $g \exp(tX)$ là một đường trắc địa. Nó có vận tốc $dL_g X$ tại $t = 0$.
:::

::: solution exr:rgeo-affine
Vì $\varphi$ bảo toàn liên thông, nó bảo toàn $D_t$ và phép vận chuyển song song: $d\varphi_{c(b)} \circ P_c = P_{\varphi \circ c} \circ d\varphi_{c(a)}$. Cho $q \in M$ và cho $c$ là một đường cong từ $p$ đến $q$. Khi đó $d\varphi_q = P_{\varphi \circ c} \circ d\varphi_p \circ P_c^{-1}$. Cả ba nhân tử đều bảo toàn tích trong, nên $d\varphi_q$ cũng vậy. Do đó $\varphi$ là một phép đẳng cự.

Ánh xạ $x \mapsto 2x$ của $\mathbb{R}^n$ bảo toàn liên thông, vì mọi $\Gamma^k_{ij}$ bằng $0$. Nó không phải là một phép đẳng cự.
:::

::: solution exr:rgeo-isometry-groups
Cho $\varphi$ là một phép đẳng cự. Trong mỗi trường hợp, ta tìm một ánh xạ $\psi$ có dạng đã cho với $\psi(p) = \varphi(p)$ và $d\psi_p = d\varphi_p$ tại một điểm $p$. Khi đó $\varphi = \psi$ theo @thm:rgeo-isometry-rigidity.

1. Lấy $p = 0$, $A = d\varphi_0 \in \mathrm{O}(n)$ và $b = \varphi(0)$.
2. Cho $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $T_pS^n$. Khi đó $p, e_1, \dots, e_n$ và $\varphi(p), d\varphi(e_1), \dots, d\varphi(e_n)$ là các cơ sở trực chuẩn của $\mathbb{R}^{n+1}$. Gọi $\psi$ là ánh xạ tuyến tính biến cơ sở thứ nhất thành cơ sở thứ hai.
3. Các cơ sở tương tự có $\langle p, p \rangle_* = -1$, $\langle e_i, e_j \rangle_* = \delta_{ij}$ và $\langle p, e_i \rangle_* = 0$ đối với dạng Lorentz, và ảnh của chúng cũng vậy. Do đó ánh xạ tuyến tính $\psi$ bảo toàn dạng này. Nó biến tập $\langle x, x \rangle_* = -1$ thành chính nó, và biến một điểm của tầng $\mathbb{H}^n$ thành một điểm của tầng này. Tầng này liên thông, nên $\psi$ biến nó thành chính nó.
:::

::: solution exr:rgeo-point-symmetry
1. Trên $S^n$, lấy $s_p(x) = 2 \langle p, x \rangle p - x$. Trên $\mathbb{CP}^n$ với $p = [z]$, $|z| = 1$, lấy $s_p([\zeta]) = [2 \langle z, \zeta \rangle_{\mathbb{C}} \, z - \zeta]$, với tích Hermite tuyến tính theo $\zeta$. Ánh xạ này là $1$ trên đường thẳng chứa $z$ và là $-1$ trên phần bù trực giao của đường thẳng đó, nên nó là unita và là một phép đẳng cự. Trong cả hai trường hợp, $p$ được cố định. Các vectơ tiếp xúc tại $p$ vuông góc với $p$, hoặc với $z$, và biến thành các vectơ đối của chúng. Theo @thm:rgeo-isometry-rigidity, chỉ có một ánh xạ như vậy.
2. Trên $S^n$, đó là các điểm $\pm p$, cả hai có số chiều $0$. Trên $\mathbb{CP}^n$, các điểm bất động là các đường thẳng nằm trong một trong hai không gian riêng: điểm $p$, và tập $\{[\zeta] : \zeta \perp z\} \cong \mathbb{CP}^{n-1}$ có số chiều $2n - 2$. Với $n = 1$, tập này là một điểm, tức là điểm đối tâm của $p$ trên mặt cầu.
3. Giả sử $I_v = (a, b)$ với $b < \infty$. Lấy $t_0 \in (0, b)$ với $2t_0 > b$, và $s = s_{\gamma(t_0)}$. Đường cong $t \mapsto s(\gamma_v(2t_0 - t))$ là một đường trắc địa. Tại $t_0$, nó có cùng điểm và cùng vận tốc với $\gamma_v$. Vậy hai đường này cùng nhau cho một đường trắc địa. Đường cong mới xác định khi $2t_0 - t \in (a, b)$, tức là với mọi $t$ từ $t_0$ đến $2t_0 - a$. Vì $a < 0$, số này lớn hơn $b$, và ta gặp mâu thuẫn. Với đầu $a$, lập luận cũng như vậy.
:::

::: solution exr:rgeo-euler
1. Trong @eq:lcc-koszul, mọi tích trong của các trường bất biến trái là hằng số, nên
$$ 2 \langle \nabla_X X, Y \rangle = \langle [X, X], Y \rangle - \langle [X, Y], X \rangle - \langle [X, Y], X \rangle = 2 \langle [Y, X], X \rangle . $$
2. Ta có $D_t \gamma' = \sum_i \omega_i' E_i + \sum_{i,j} \omega_i \omega_j \nabla_{E_i} E_j$. Tại một thời điểm cố định, tổng thứ hai là $\nabla_X X$ với trường bất biến trái $X = \sum \omega_i E_i$ có các hệ số này. Ta có $[E_1, X] = \omega_2 E_3 - \omega_3 E_2$. Vậy tích của $D_t \gamma'$ với $E_1$ là
$$ I_1 \omega_1' + \langle [E_1, X], X \rangle = I_1 \omega_1' + (I_3 - I_2) \, \omega_2 \omega_3 . $$
Biểu thức này bằng $0$ khi và chỉ khi phương trình thứ nhất đúng. Hai phương trình còn lại cũng như vậy, với các chỉ số được hoán vị vòng quanh.
3. Ta có $\sum I_i \omega_i \omega_i' = \omega_1 \omega_2 \omega_3 \big( (I_2 - I_3) + (I_3 - I_1) + (I_1 - I_2) \big) = 0$. Đây chính là việc tốc độ không đổi. Ta cũng có $\sum I_i^2 \omega_i \omega_i' = \omega_1 \omega_2 \omega_3 \big( I_1 (I_2 - I_3) + I_2 (I_3 - I_1) + I_3 (I_1 - I_2) \big) = 0$. Đường cong $\exp(tX)$ có các $\omega_i$ không đổi. Nó là một đường trắc địa khi và chỉ khi $\omega_2 \omega_3 = \omega_3 \omega_1 = \omega_1 \omega_2 = 0$, tức là khi $X$ là một bội của một trong các $E_i$. Khi các $I_i$ bằng nhau, mêtric là song bất biến, và mọi $\exp(tX)$ là đường trắc địa, như trong @prop:rgeo-lie-group.
:::

::: solution exr:rgeo-distance
1. Gọi $x(t)$ là các tọa độ chuẩn tắc của $c(t)$. Theo @thm:rgeo-locally-shortest, $d(p, c(t)) = |x(t)|$ với $|t|$ nhỏ. Vì $x(0) = 0$, ta có $|x(t)|/|t| \to |x'(0)|$. Các tọa độ này có $\partial_i = e_i$ tại $p$, nên giới hạn này là $|v|$. Vậy $d$ cho mọi độ dài, và với $\langle u, v \rangle = \frac14 (|u + v|^2 - |u - v|^2)$, nó cho mọi tích trong.
2. Trong tọa độ chuẩn tắc, $f = \frac12 |x|^2$, và hàm này trơn, với $df = 0$ tại $p$. Mọi $\Gamma^k_{ij}$ bằng $0$ tại $p$, nên $\operatorname{Hess} f(\partial_i, \partial_j) = \partial_i \partial_j f = \delta_{ij} = g_{ij}(0)$.
:::

::: solution exr:rgeo-ellipsoid-jacobi
1. Trước hết, các điểm nằm trên ellipsoid. Xét như một hàm của $\mu$,
$$ \frac{(\mu - u)(\mu - v)}{(\mu - a)(\mu - b)(\mu - c)} = \frac{x^2/a}{\mu - a} + \frac{y^2/b}{\mu - b} + \frac{z^2/c}{\mu - c} , $$
theo phép phân tích thành phân thức đơn giản. Nhân với $\mu$ và cho $\mu \to \infty$: tổng của ba tử số là $1$. Từ $\partial_u \log x^2 = -1/(a - u)$ ta được $\partial_u x = -\frac{x}{2(a - u)}$, $\partial_u y = \frac{y}{2(u - b)}$, $\partial_u z = \frac{z}{2(u - c)}$, và cũng như vậy khi thay $u$ bằng $v$. Vậy
$$ g_{uv} = \frac14 \Big( \frac{x^2}{(u - a)(v - a)} + \frac{y^2}{(u - b)(v - b)} + \frac{z^2}{(u - c)(v - c)} \Big) = \frac14 \sum_{a, b, c} \frac{a}{(a - b)(a - c)} = 0 . $$
Tổng này lần lượt có các số hạng của $a$, $b$ và $c$. Nó bằng $0$, vì tử số chung của nó là $a(b - c) - b(a - c) + c(a - b) = 0$. Với $g_{uu}$, nhân các phân thức đơn giản với $\mu$. Với $\frac{\mu}{\mu - a} = 1 + \frac{a}{\mu - a}$, vế phải trở thành $1 + \sum \frac{x^2}{\mu - a}$. Đạo hàm tại $\mu = u$ là $-\sum \frac{x^2}{(u - a)^2} = -4g_{uu}$. Ở vế trái, tại đó chỉ cần lấy đạo hàm của nhân tử $\mu - u$, và đạo hàm là
$$ \frac{u (u - v)}{(u - a)(u - b)(u - c)} . $$
Vậy $g_{uu} = (u - v) A(u)$. Tương tự, $g_{vv} = \frac{v(u - v)}{4(v - a)(v - b)(v - c)} = (u - v) B(v)$.
2. Đặt $P = (u - v) A u'$. Đường cong này là tới hạn đối với năng lượng, nên phương trình Euler-Lagrange cho $u$ là
$$ P' = \tfrac12 \, \partial_u g(\gamma', \gamma') = \tfrac12 \big( A u'^2 + B v'^2 \big) + \tfrac12 (u - v) A'(u) \, u'^2 . $$
Bây giờ $(u - v)^2 A u'^2 = P^2/A$, và
$$ \Big( \frac{P^2}{A} \Big)' = 2(u - v) u' P' - (u - v)^2 A' u'^3 = u' \, (u - v)(A u'^2 + B v'^2) = u' . $$
Trong bước cuối cùng, tốc độ là $1$. Vậy $u - P^2/A = \kappa$ không đổi. Tốc độ cũng cho $(u - v)^2 A u'^2 + (u - v)^2 B v'^2 = u - v$. Trừ đi $u - \kappa$ để được $(u - v)^2 B v'^2 = \kappa - v$.
3. Theo phần 2, $\sqrt{A} \, |u'| = \sqrt{u - \kappa}/(u - v)$ và $\sqrt{B} \, |v'| = \sqrt{\kappa - v}/(u - v)$. Dọc theo $\gamma$, ở nơi $u' \ne 0$ và $v' \ne 0$, chia đẳng thức thứ nhất cho $\sqrt{u - \kappa}$ và chia đẳng thức thứ hai cho $\sqrt{\kappa - v}$. Khi đó cả hai vế phải đều là $1/(u - v)$. Vậy $\int \sqrt{A/(u - \kappa)} \, du \mp \int \sqrt{B/(\kappa - v)} \, dv$ không đổi trên mỗi phần của $\gamma$ mà ở đó $u'$ và $v'$ không đổi dấu. Đây là một phương trình của đường cong, cho bởi hai tích phân theo một biến.
:::

::: solution exr:rgeo-all-closed
1. Ở ngoài các cực, $g$ trơn và xác định dương, vì $1 + h > 0$. Gần $r = 0$, dùng tọa độ cực của mặt phẳng. Ta có $g = dr^2 + \sin^2 r \, d\theta^2 + (2h + h^2) \, dr^2$. Hai số hạng đầu là mêtric tròn. Số $h(\cos r)$ là một hàm trơn của $r^2$ và triệt tiêu tại $r = 0$. Vậy $2h + h^2 = r^2 k(r^2)$ với một hàm trơn $k$, và $r^2 k \, dr^2 = k(r^2)(x \, dx + y \, dy)^2$ trơn. Tại $r = \pi$, điều tương tự đúng, vì $h(-1) = -h(1) = 0$.
2. Trường $\partial_\theta$ là một trường Killing, nên $c$ không đổi theo @prop:rgeo-killing-clairaut. Tốc độ cho $(1 + h)^2 r'^2 = 1 - c^2/\sin^2 r$. Với tọa độ mới $s$, $ds = (1 + h) \, dr$, đây là @ex:rgeo-revolution với $f = \sin r$. Vậy $r$ tăng và giảm giữa $r_0$ và $\pi - r_0$ với $\sin r_0 = |c|$.
3. Trên một phần mà ở đó $r$ tăng, $dt = \frac{(1 + h) \sin r}{\sqrt{\sin^2 r - c^2}} \, dr$. Vậy độ dài và độ thay đổi của $\theta$ là
$$ \int_{r_0}^{\pi - r_0} \frac{(1 + h(\cos r)) \sin r}{\sqrt{\sin^2 r - c^2}} \, dr , \qquad \int_{r_0}^{\pi - r_0} \frac{c \, (1 + h(\cos r))}{\sin r \sqrt{\sin^2 r - c^2}} \, dr . $$
Các số hạng có $h$ bằng $0$, vì $h(\cos r)$ đổi dấu qua $r \mapsto \pi - r$. Vậy cả hai tích phân đều giống như với $h = 0$. Trên mặt cầu tròn, chúng là $\pi$ và $\pm\pi$, tức là một nửa đường tròn lớn. Sau giá trị nhỏ nhất kế tiếp, độ dài là $2\pi$ và $\theta$ đã thay đổi $\pm 2\pi$, nên đường trắc địa khép kín. Với $c = 0$, đường trắc địa là một cặp kinh tuyến có độ dài $2 \int_0^\pi (1 + h) \, dr = 2\pi$. Với $|c| = 1$, nó là xích đạo.
4. Trong tọa độ $s$, độ cong là $K = -f_{ss}/f$ với $f_s = \cos r/(1 + h)$. Điều này cho
$$ K = \frac{1 + h(x) - x h'(x)}{(1 + h(x))^3} , \qquad x = \cos r . $$
Tại xích đạo, $x = 0$ và $K = 1$. Tại cực $x = 1$ ta có $h = 0$ và $h' = -1$, nên $K = 2$. Tại $x = -1$ ta được $K = 0$. Độ cong không phải là hằng số, nên mặt cầu này không tròn.
:::

::: solution exr:rgeo-twenty-pairs
1. Chương trình tìm được các độ dài sau. Lần chạy thông thường của `TestTwentyPairs` kiểm tra các cặp $1$ và $6$, còn với `GEODESICS_ALL=1`, nó kiểm tra cả hai mươi cặp.

| Các cặp | Thứ 1 | Thứ 2 | Thứ 3 | Thứ 4 | Thứ 5 |
| --- | --- | --- | --- | --- | --- |
| $1$ đến $5$ | $0.5638$ | $3.2154$ | $1.9075$ | $0.6881$ | $2.7925$ |
| $6$ đến $10$ | $1.5209$ | $0.5097$ | $2.9307$ | $1.4095$ | $3.6594$ |
| $11$ đến $15$ | $1.9337$ | $0.9761$ | $3.3523$ | $2.3852$ | $1.5979$ |
| $16$ đến $20$ | $3.1721$ | $2.0668$ | $0.5803$ | $3.1843$ | $1.8386$ |

Các tọa độ $\theta$ và $\theta - 2\pi$ thuộc về cùng một điểm. Phương pháp Newton trong các tọa độ chỉ tìm một trong hai, nên chương trình cần cả hai để đi vòng qua mỗi phía của ellipsoid. Trong cả hai mươi trường hợp, đường ngắn nhất mà nó tìm được đi đến $\theta$.
2. Đường cong mà nó tìm được là một đường trắc địa, sai khác sai số của các bước, nên độ dài của đường cong này là một cận trên của $d(p, q)$. Trong cả hai mươi trường hợp, nó ngắn hơn ảnh của đoạn thẳng trong các tọa độ. Chương trình không chứng minh rằng không có đường trắc địa nào khác ngắn hơn. Khi bắt đầu theo $24$ hướng, với các cặp $1$, $6$, $11$ và $16$, ta được cùng các độ dài đó. Đây là một dấu hiệu ủng hộ, không phải là một chứng minh.
:::

::: solution exr:rgeo-lean
Đạo hàm của $|v|^2$ là $2 \langle v, a \rangle = 0$, nên $|v|^2$ không đổi. Sau đó so sánh các căn bậc hai.

```lean
example {n : ℕ} (v a : ℝ → EuclideanSpace ℝ (Fin n)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (t : ℝ) : ‖v t‖ = ‖v 0‖ := by
  have hd : ∀ s, HasDerivAt (fun s => ‖v s‖ ^ 2) 0 s := fun s => by
    simpa [h s] using (hv s).norm_sq
  have e : ‖v t‖ ^ 2 = ‖v 0‖ ^ 2 :=
    is_const_of_deriv_eq_zero (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t 0
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp e
```
:::
