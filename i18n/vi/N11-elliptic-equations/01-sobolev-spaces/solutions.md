---
title: "Lời giải"
source: content/N11-elliptic-equations/01-sobolev-spaces/solutions.md
source_hash: "d1d30090"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:esb-opening
1. Không. $v_k \to 0$ trong $L^2$, nhưng $v_k' = \cos kx$ có $\int_{-1}^1 \cos^2 kx \, dx \to 1$. Vậy giới hạn duy nhất có thể có là $0$, mà các chuẩn không tiến tới $0$.
2. Thông lượng $a u'$ như nhau ở hai bên, nên $3 T = 4 - T$ với nhiệt độ $T$ tại chỗ nối. Do đó $T = 1$.
3. $g = \mathbf{1}_{(0, 1)}$, vì $\int_0^1 x \varphi' \, dx = -\int_0^1 \varphi \, dx$.
:::

::: answer chk:esb-weak
1. Hàm thứ nhất có: $g = \frac12 |x|^{-1/2} \operatorname{sgn} x$ khả tích, và các số hạng biên tại $\pm\varepsilon$ tiến tới $0$. Hàm thứ hai không có: ngoài $0$, đạo hàm sẽ phải là $-\frac12 |x|^{-3/2} \operatorname{sgn} x$, và hàm này không khả tích địa phương tại $0$.
2. $\partial_2 u = 0$ tồn tại, và $\partial_1 \partial_2 u = 0$ cũng vậy. Đạo hàm $\partial_1 u$ không tồn tại, vì có bước nhảy.
3. Để có $g = 0$ hầu khắp nơi trên $(0, 1)$. Nếu tập Cantor có độ đo dương thì $g$ có thể khác $0$ ở đó.
:::

::: answer chk:esb-spaces
1. Với mọi $p \le \infty$, vì gradient có độ dài $1$. Có: với $x \ne 0$, các đạo hàm cấp hai không vượt quá $\frac{C}{|x|}$, hàm này khả tích trong $\mathbb{R}^3$, và các số hạng biên trên các mặt cầu nhỏ tiến tới $0$.
2. Các đạo hàm cấp hai có cỡ $|x|^{-a - 2}$, hàm này khả tích gần $0$ trong $\mathbb{R}^3$ khi và chỉ khi $a < 1$.
3. Theo tính compact yếu, một dãy con của $\nabla u_j$ hội tụ yếu trong $L^2(U)$ tới một $g$ nào đó. Lấy giới hạn trong @eq:esb-weak-derivative: $\nabla u = g$.
:::

::: answer chk:esb-density
1. Có đối với $L^p(U)$. Không đối với $W^{1,p}(0, 1)$: với một hàm thử, $|\varphi(x)| \le \lVert \varphi' \rVert_{L^1}$. Nếu $\varphi_j \to 1$ trong $W^{1,p}(0, 1)$ thì $\varphi_j' \to 0$, nên $\varphi_j \to 0$ đều.
2. Trong sự hội tụ của các hàm được làm trơn trong $L^p$ (@prop:lsp-mollify).
3. Có. $\zeta_j \ge 0$ và $\rho_\varepsilon \ge 0$, nên mỗi $w_j \ge 0$.
:::

::: answer chk:esb-calculus
1. $2u \nabla u$. Nếu $u$ bị chặn thì hàm này thuộc $L^2(U)$. Nói chung hàm này chỉ thuộc $L^1(U)$.
2. $\cos x$ khi $0 < x < \pi$ và $0$ khi $-\pi < x < 0$.
3. $\nabla u \cdot \nabla u_- = -|\nabla u_-|^2$ hầu khắp nơi, nên $\int_U |\nabla u_-|^2 \, dx \le 0$ và $\nabla u_- = 0$.
:::

::: answer chk:esb-domains
1. Với $y_1 = \frac{x_1 - x_2}{\sqrt2}$ và $y_2 = \frac{x_1 + x_2}{\sqrt2}$, hình vuông là $\{ y_2 > |y_1| \}$ gần $0$. Vậy $\psi(y_1) = |y_1|$.
2. $\nu = \frac{(m \operatorname{sgn} y', -1)}{\sqrt{1 + m^2}}$ và $dS = \sqrt{1 + m^2} \, dy'$, với $y' \ne 0$.
3. $Rw(y) = |y_n|$, hàm này không thuộc lớp $C^1$.
:::

::: answer chk:esb-traces
1. $\partial U = \{0, 1\}$ với độ đo đếm, và $Tu = (u(0), u(1))$ với hàm liên tục trong lớp của $u$. Công thức là $\int_0^1 u v' \, dx = -\int_0^1 v u' \, dx + u(1) v(1) - u(0) v(0)$.
2. Cho $u_\delta = 1$ tại các điểm có khoảng cách tới $\partial U$ nhỏ hơn $\delta$ và $u_\delta = 0$ ở nơi khác. Chuẩn trong $L^p(U)$ tiến tới $0$ cùng với $\delta$, nhưng các giá trị biên bằng $1$.
3. Vế trái là $n \omega_n r^{n - 1}$ và vế phải là $C \omega_n r^n$. Vậy $C \ge \frac nr$, và số này tiến tới $\infty$ khi $r \to 0$.
:::

::: answer chk:esb-energy-space
1. $1 - |x|$ thì có, theo @prop:esb-zero-boundary. Với $\sqrt{1 - |x|}$, bình phương của gradient là $\frac{1}{4(1 - |x|)}$, hàm này không khả tích. Vậy nó thậm chí không thuộc $H^1(B_1)$.
2. Lấy các hàm thử $\psi_j \to u$. Khi đó $(\psi_j)_+ \to u_+ = u$ theo phần 1 của @prop:esb-zero-rules. Các hàm này có giá compact, và phép làm trơn với bán kính nhỏ cho $\varphi_j \ge 0$.
3. Không. Khi số chiều là $1$, hội tụ trong $H^1$ kéo theo hội tụ đều, như trong @exr:esb-product. Vậy các hàm trong $H_0^1(U)$ có giới hạn $0$ tại điểm $0$. Hàm $1 - |x|$ có giới hạn $1$ ở đó.
:::

::: answer chk:esb-computing
1. $\cos^2 \theta = \frac12 + \frac12 \cos 2\theta$, nên $E = \pi \cdot 2 \cdot \frac14 = \frac\pi2$.
2. Không, vì $\sum_k k \cdot k^{-2} = \infty$. Với hàm thứ hai, $\sum_k \frac{1}{k \log^2(k + 1)} < \infty$, nên nó là một vết.
3. Các số gia $0.40$ và $0.20$ có tỉ số $\frac12$. Tổng của phần còn lại là $0.10 + 0.05 + \dots = 0.20$, nên giới hạn vào khoảng $3.80$.
:::

## Bài tập

::: solution exr:esb-positive-part
Với một hàm thử $\varphi$ ta có $\int_0^\infty x \varphi' \, dx = -\int_0^\infty \varphi \, dx$. Vậy đạo hàm yếu là $\mathbf{1}_{(0, \infty)}$. Nếu $g$ là một đạo hàm yếu của hàm bậc thang thì $\int g \varphi \, dx = -\int_0^\infty \varphi' \, dx = \varphi(0)$. Các hàm thử bằng $0$ gần $0$ cho thấy $g = 0$ hầu khắp nơi, nên $\varphi(0) = 0$ với mọi $\varphi$. Điều này sai.
:::

::: solution exr:esb-power-line
Với $a = 0$ và với $a > \frac12$. Khi $a \ne 0$, đạo hàm cổ điển $a |x|^{a - 1} \operatorname{sgn} x$ là ứng viên duy nhất, và bình phương của nó khả tích tại $0$ khi và chỉ khi $2a - 2 > -1$. Khi $a > \frac12$, hàm liên tục với giá trị $0$ tại $0$. Tích phân từng phần ở hai bên $0$ cho thấy ứng viên đó là đạo hàm yếu.
:::

::: solution exr:esb-hat
$\int u^2 \, dx = 2 \int_0^h (1 - \frac xh)^2 \, dx = \frac{2h}{3}$, và $|u'| = \frac1h$ trên một khoảng độ dài $2h$, nên $\int u'^2 \, dx = \frac2h$. Khi $h \to 0$, hàm tiến tới $0$ trong $L^2$, còn năng lượng của nó tiến tới $\infty$. Trên đường thẳng, một đỉnh hẹp có chiều cao $1$ rất tốn năng lượng.
:::

::: solution exr:esb-direction
Với $r = |x|$ ta có $\partial_i v_j = \frac{\delta_{ij}}{r} - \frac{x_i x_j}{r^3}$. Tổng các bình phương là $\frac{n}{r^2} - \frac{2}{r^2} + \frac{1}{r^2} = \frac{n - 1}{r^2}$.

Theo @prop:cvar-power-integrable, $r^{-p}$ khả tích trên $B_1$ khi và chỉ khi $p < n$. Nếu mọi thành phần đều thuộc $W^{1,p}(B_1)$ thì gradient cổ điển ngoài $0$ là gradient yếu, nên $p < n$. Nhờ một phép quay, điều này đúng ngay khi chỉ một thành phần thuộc không gian đó. Ngược lại, cho $p < n$. Như trong @prop:esb-powers, tích phân trên mặt cầu $|x| = \varepsilon$ không vượt quá $C \varepsilon^{n - 1}$, vì $|v| = 1$. Nó tiến tới $0$, vì $n \ge 2$.
:::

::: solution exr:esb-constant
Trên mỗi hình cầu $B \Subset U$, các hằng số $u_\varepsilon$ hội tụ trong $L^1(B)$, nên giới hạn $u$ của chúng bằng hằng số hầu khắp nơi trên $B$. Gọi hằng số này là $c(B)$. Nếu hai hình cầu giao nhau thì giao của chúng có độ đo dương, nên hai hằng số bằng nhau. Cố định một hình cầu $B_0$. Cho $V$ là hợp của mọi hình cầu $B \Subset U$ với $c(B) = c(B_0)$, và $W$ là hợp của các hình cầu còn lại. Cả hai đều mở, chúng rời nhau, và hợp của chúng là $U$. Vì $U$ liên thông và $V$ khác rỗng nên $W$ rỗng. Có thể phủ $U$ bằng đếm được hình cầu trong số đó, nên $u = c(B_0)$ hầu khắp nơi.
:::

::: solution exr:esb-product
*Phần 1.* Với một hàm thử, $\varphi(x)^2 = 2 \int_{-\infty}^x \varphi \varphi' \, dy \le \int (\varphi^2 + \varphi'^2) \, dy$. Theo @prop:esb-local-approximation, các hàm thử trù mật trong $H^1(\mathbb{R})$. Cho $\varphi_j \to u$. Khi đó $(\varphi_j)$ hội tụ đều, và hội tụ tới $u$ hầu khắp nơi, nên bất đẳng thức này đúng cho $u$. Vậy các hàm của $H^1(\mathbb{R})$ bị chặn, và @prop:esb-chain cho kết quả về tích.

*Phần 2.* Đặt $s = \log \frac{e}{r}$, nên $r \, \partial_r s = -1$. Với $0 < b < 1$ và $w = s^b$ gần $0$, năng lượng trong $B_{1/2}$ là
$$ 2\pi \int_0^{1/2} b^2 s^{2b - 2} \, \frac{dr}{r} = 2\pi b^2 \int_{\log 2e}^\infty s^{2b - 2} \, ds , $$
và nó hữu hạn khi và chỉ khi $b < \frac12$. Với $u$ ta có $b = \frac13$, và số hạng biên trên $|x| = \varepsilon$ tiến tới $0$, nên $u \in H^1(\mathbb{R}^2)$. Với $u^2$ ta có $b = \frac23$ gần $0$, và năng lượng là vô hạn.
:::

::: solution exr:esb-interval
Đặt $w(x) = \int_a^x u' \, dy$. Vì $u' \in L^p(a, b) \subseteq L^1(a, b)$ nên $w$ liên tục tuyệt đối với $w' = u'$ hầu khắp nơi (@thm:ldiff-ftc). Với một hàm thử $\varphi$, định lý Fubini cho
$$ \int_a^b w \varphi' \, dx = \int_a^b u'(y) \int_y^b \varphi'(x) \, dx \, dy = -\int_a^b u' \varphi \, dy . $$
Vậy $u - w$ có đạo hàm yếu $0$, và $u - w = c$ hầu khắp nơi (@prop:esb-constant). Đặt $\tilde u = w + c$. Bất đẳng thức Hölder cho $|\tilde u(x) - \tilde u(y)| \le \int_y^x |u'| \, dz \le |x - y|^{1 - 1/p} \lVert u' \rVert_{L^p(a, b)}$ khi $y < x$.

Với chiều ngược lại, $w(x) = w(a) + \int_a^x w' \, dy$ theo @thm:ldiff-ftc, và phép tính trên cho thấy $w'$ là đạo hàm yếu.
:::

::: solution exr:esb-indicator
Cho $g$ là một đạo hàm yếu $\partial_i \mathbf{1}_{B_1}$ trên $B_2$. Trên $B_1$ và trên $B_2 \setminus \bar B_1$, hàm là hằng số, nên $g = 0$ ở đó. Mặt cầu là một tập không, nên $g = 0$ hầu khắp nơi trên $B_2$ với mỗi $i$. Theo @prop:esb-constant, $\mathbf{1}_{B_1}$ bằng hằng số hầu khắp nơi trên $B_2$, và điều này sai. Trên $U = B_2 \setminus \partial B_1$, hàm là hằng số trên mỗi thành phần liên thông, nên nó thuộc $W^{1,p}(U)$ với gradient $0$.
:::

::: solution exr:esb-one
Giả sử có các hàm thử $\varphi_j$ trên $U$ hội tụ tới $1$ trong $W^{1,p}(U)$. Thác triển bằng $0$, chúng hội tụ trong $W^{1,p}(\mathbb{R}^n)$ tới $\mathbf{1}_U$, và các gradient của chúng hội tụ tới $0$. Vậy $\nabla \mathbf{1}_U = 0$ trên $\mathbb{R}^n$. Theo @prop:esb-constant, $\mathbf{1}_U$ bằng hằng số hầu khắp nơi. Nhưng nó bằng $1$ trên $U$ và bằng $0$ ngoài một tập bị chặn.
:::

::: solution exr:esb-lines
*Từ các đường thẳng tới đạo hàm yếu.* Cho $\varphi$ là một hàm thử. Trên hầu hết mọi đường thẳng song song với $e_i$, hàm $\tilde u \varphi$ liên tục tuyệt đối trên các khoảng compact trong $U$. Có hữu hạn khoảng như vậy phủ giá của $\varphi$ trên đường thẳng, và $\varphi$ bằng $0$ gần các đầu mút của chúng. Vậy $\int \tilde u \, \partial_i \varphi \, dx_i = -\int \partial_i \tilde u \, \varphi \, dx_i$. Lấy tích phân theo các đường thẳng bằng định lý Fubini.

*Từ đạo hàm yếu tới các đường thẳng.* Theo @thm:esb-meyers-serrin có các hàm trơn $u_j \to u$ trong $W^{1,p}(U)$ với $\lVert u_{j+1} - u_j \rVert_{W^{1,p}(U)} \le 2^{-j}$. Đặt $v_j = u_{j+1} - u_j$, và cho $Q$ là một hộp đóng trong $U$. Theo bất đẳng thức Hölder, $\sum_j \int_Q (|v_j| + |\partial_i v_j|) \, dx < \infty$. Vậy trên hầu hết mọi đường thẳng $\ell$ song song với $e_i$ ta có $\sum_j \int_{\ell \cap Q} (|v_j| + |\partial_i v_j|) \, dx_i < \infty$. Trên một khoảng $I$, một hàm $v$ lớp $C^1$ thỏa mãn $\max |v| \le \frac{1}{|I|} \int_I |v| + \int_I |v'|$. Do đó trên một đường thẳng như vậy, $u_j$ hội tụ đều trên $\ell \cap Q$, và $\partial_i u_j$ hội tụ trong $L^1(\ell \cap Q)$. Giới hạn liên tục tuyệt đối, và đạo hàm của nó là giới hạn của $\partial_i u_j$.

Đặt $\tilde u(x) = \lim u_j(x)$ ở nơi giới hạn tồn tại, và $\tilde u(x) = 0$ ở nơi khác. Khi đó $\tilde u = u$ hầu khắp nơi. Có đếm được hộp $Q$ với đỉnh hữu tỉ mà các phần trong của chúng phủ $U$, và mỗi khoảng compact trong $U$ trên một đường thẳng được phủ bởi hữu hạn hộp trong số đó. Vậy trên hầu hết mọi đường thẳng, $\tilde u$ liên tục tuyệt đối trên mỗi khoảng compact trong $U$. Với hầu hết mọi $x$, đạo hàm riêng của nó là giới hạn của $\partial_i u_j(x)$ dọc theo một dãy con, giới hạn này là $\partial_i u(x)$ và thuộc $L^p(U)$.
:::

::: solution exr:esb-max
*Phần 1.* $\max(u, v) = v + (u - v)_+$ và $\min(u, v) = u - (u - v)_+$. Theo @lem:esb-truncation, $\nabla \max(u, v)$ là $\nabla u$ trên $\{ u > v \}$ và $\nabla v$ trên $\{ u \le v \}$, còn $\nabla \min(u, v)$ lần lượt là $\nabla v$ và $\nabla u$ trên hai tập này. Trên $\{ u = v \}$, hai gradient bằng nhau hầu khắp nơi.

*Phần 2.* Với $u \in C_c^\infty(\mathbb{R}^n)$, hàm $u_+$ liên tục trên $\bar U$, nên vết của nó là $(u|_{\partial U})_+$. Cho các $u_j$ như vậy với $u_j \to u$ trong $W^{1,p}(U)$. Khi đó $(u_j)_+ \to u_+$ theo @prop:esb-zero-rules, nên $T((u_j)_+) \to T(u_+)$. Ngoài ra $(Tu_j)_+ \to (Tu)_+$ trong $L^p(\partial U)$, vì $|s_+ - t_+| \le |s - t|$. Vậy $T(u_+) = (Tu)_+$. Thay $u$ bằng $u - v$ và dùng @thm:esb-trace-kernel: $(u - v)_+ \in W_0^{1,p}(U)$ khi và chỉ khi $(Tu - Tv)_+ = 0$.
:::

::: solution exr:esb-second-reflection
Cho $u$ là thu hẹp của một hàm trong $C_c^\infty(\mathbb{R}^n)$. Tại $x_n = 0$, các giá trị khớp nhau, vì $3 - 2 = 1$, và các đạo hàm theo $x_n$ cũng vậy, vì $-3 + 2 \cdot 2 = 1$. Các đạo hàm theo những hướng khác cũng khớp nhau. Vậy $Eu$ thuộc lớp $C^1$. Các đạo hàm cấp một của nó là hàm Lipschitz, có đạo hàm cổ điển ngoài $\{ x_n = 0 \}$. Theo @prop:esb-lipschitz, đây là các đạo hàm yếu cấp hai. Với các phép thế $x_n \to -x_n$ và $x_n \to -2x_n$, mỗi đạo hàm tới cấp $2$ có chuẩn trên nửa không gian dưới không vượt quá $C \lVert u \rVert_{W^{2,p}(\mathbb{R}^n_+)}$. Các thu hẹp này trù mật trong $W^{2,p}(\mathbb{R}^n_+)$, nhờ một hàm cắt ở nơi $|x|$ lớn và một phép tịnh tiến như trong @thm:esb-density-boundary. Vậy $E$ bị chặn trên toàn không gian.

Phép phản xạ đơn giản có đạo hàm $-\partial_n u$ theo $x_n$ ở dưới mặt phẳng. Đạo hàm này có bước nhảy trừ khi $\partial_n u = 0$ trên mặt phẳng, nên không có đạo hàm yếu cấp hai theo $x_n$.
:::

::: solution exr:esb-point-capacity
Đặt $f = \log \log \frac{e}{|x|}$ trên $B_1$ và $f = 0$ ở ngoài. Với $s = \log \frac er$, năng lượng của $f$ là $n \omega_n \int_0^1 r^{n - 3} s^{-2} \, dr$, hữu hạn khi $n \ge 2$, và như trong @ex:esb-loglog, $f \in H^1(\mathbb{R}^n)$. Hàm $\xi_k = \min((f - k)_+, 1)$ nhận giá trị trong $[0, 1]$, bằng $1$ gần $0$, và bằng $0$ ngoài hình cầu trên đó $f > k$. Bán kính của hình cầu này tiến tới $0$ khi $k \to \infty$. Theo @lem:esb-truncation
$$ \int |\nabla \xi_k|^2 \, dx \le \int_{\{f > k\}} |\nabla f|^2 \, dx \to 0 . $$
Cho $\varphi$ là một hàm thử trên $U$, và đặt $\psi_k = (1 - \xi_k) \varphi$. Khi đó $\varphi - \psi_k = \xi_k \varphi$ và $\nabla (\xi_k \varphi) = \xi_k \nabla \varphi + \varphi \nabla \xi_k$ đều tiến tới $0$ trong $L^2(U)$. Hàm $\psi_k$ bằng $0$ gần $0$ và có giá compact, nên một hàm làm trơn với bán kính nhỏ cho một hàm thử trên $U \setminus \{0\}$ gần với $\psi_k$. Do đó mỗi hàm thử trên $U$ thuộc bao đóng của $C_c^\infty(U \setminus \{0\})$, và hai bao đóng bằng nhau.

Khi $n = 1$, điều này sai. Theo @exr:esb-product, hội tụ trong $H^1$ kéo theo hội tụ đều, nên một giới hạn của các hàm triệt tiêu tại $0$ cũng triệt tiêu tại $0$.
:::

::: solution exr:esb-half-cutoff
*Phần 1.* $u$ có các đạo hàm cấp một mà ta có thể tính dưới dấu tích phân, và $\hat u(\xi, 0) = \hat g(\xi)$. Với $s = t m$, và vì $1 + 4\pi^2 |\xi|^2 \le 4\pi^2 m^2$,
$$ \int_0^\infty (1 + 4\pi^2 |\xi|^2) \, \chi(tm)^2 \, dt \le 4\pi^2 m A , \qquad \int_0^\infty m^2 \chi'(tm)^2 \, dt = m B . $$
Nhân với $|\hat g|^2$ rồi lấy tích phân theo $\xi$. Định lý Plancherel cho điều cần chứng minh.

*Phần 2.* Vì $\chi$ và $\chi'$ thuộc $L^2$ nên hàm $\chi^2$ có đạo hàm khả tích và tiến tới $0$. Vậy
$$ 4\pi^2 A + B \ge -2 \int_0^\infty 2\pi \chi \chi' \, ds = 2\pi \, \chi(0)^2 = 2\pi . $$
Dấu bằng xảy ra khi $\chi' = -2\pi \chi$, tức là $\chi(s) = e^{-2\pi s}$. Vậy có thể thay hằng số $5$ trong @prop:esb-half-trace bằng $\sqrt{2\pi} = 2.51$.
:::

::: solution exr:esb-gagliardo
*Phần 1.* Cho $h > 0$. Đường đi qua độ cao $h$ cho
$$ |g(x + h) - g(x)| \le \int_0^h |\partial_t u(x, s)| \, ds + \int_0^h |\partial_x u(x + s, h)| \, ds + \int_0^h |\partial_t u(x + h, s)| \, ds . $$
Cho $F(s)$ và $G(s)$ là các chuẩn của $\partial_t u(\cdot, s)$ và $\partial_x u(\cdot, s)$ trong $L^p(\mathbb{R})$. Theo bất đẳng thức Minkowski cho tích phân
$$ \frac1h \lVert g(\cdot + h) - g \rVert_{L^p} \le \frac2h \int_0^h F(s) \, ds + G(h) = 2 \int_0^1 F(h\sigma) \, d\sigma + G(h) . $$
Lấy chuẩn trong $L^p(0, \infty)$ theo biến $h$. Lại theo bất đẳng thức Minkowski, số hạng thứ nhất cho không quá $2 \int_0^1 \sigma^{-1/p} \, d\sigma \, \lVert F \rVert_{L^p} = \frac{2p}{p - 1} \lVert F \rVert_{L^p}$. Đây là bất đẳng thức Hardy của @exr:bop-hardy với $p$ tổng quát. Tích phân kép bằng $2 \int_0^\infty h^{-p} \lVert g(\cdot + h) - g \rVert_{L^p}^p \, dh$, từ đó suy ra điều cần chứng minh.

*Phần 2.* Chọn $g_j \in C_c^\infty(\mathbb{R})$ với $g = \sum_j g_j$ trong $L^1(\mathbb{R})$ và $\lVert g_j \rVert_{L^1} \le 2^{-j}$ khi $j \ge 2$. Chọn $h_j \in (0, 1]$ với $h_j \lVert g_j' \rVert_{L^1} \le 2^{-j}$, và đặt $u_j(x, t) = g_j(x) (1 - t/h_j)_+$. Khi đó
$$ \lVert u_j \rVert_{L^1} = \tfrac{h_j}{2} \lVert g_j \rVert_{L^1} , \qquad \lVert \partial_x u_j \rVert_{L^1} = \tfrac{h_j}{2} \lVert g_j' \rVert_{L^1} , \qquad \lVert \partial_t u_j \rVert_{L^1} = \lVert g_j \rVert_{L^1} . $$
Vậy $\sum_j u_j$ hội tụ trong $W^{1,1}(\mathbb{R}^2_+)$, và vết của tổng là $\sum_j g_j = g$. Khi $p = 1$, mọi hàm trong $L^1$ đều là vết, còn khi $p > 1$ thì không như vậy.
:::

::: solution exr:esb-h-equals-w
*Phần 1.* Hàm $w_j - \zeta_j u$ bằng $0$ ngoài một tập con compact của $U$, nên nó thuộc $W_0^{k,p}(U)$ theo @prop:esb-local-approximation. Tổng các chuẩn của những hàm này không vượt quá $\delta$, nên chuỗi của chúng hội tụ trong $W^{k,p}(U)$. Tổng là $v - u$, và $W_0^{k,p}(U)$ là đóng.

*Phần 2.* Nếu $u$ liên tục thì $\zeta_j u$ liên tục và có giá compact. Vậy có thể chọn $\varepsilon_j$ sao cho còn có $|w_j - \zeta_j u| \le 2^{-j} \delta$ ở mọi nơi. Ngoài $\bar U_m$, mọi số hạng với $V_j \subseteq U_m$ bằng $0$, tức là mọi số hạng với $j \le m - 1$. Do đó $|v - u| \le \sum_{j \ge m} 2^{-j} \delta = 2^{1 - m} \delta$ ngoài $\bar U_m$. Với mỗi $m$, các điểm của $U$ đủ gần $\partial U$, và các điểm có $|x|$ lớn, đều nằm ngoài $\bar U_m$. Vậy $|v - u| \to 0$ ở đó.

*Phần 3.* Cho $v$ là hàm của phần 2 với $k = 1$, và đặt $v = u$ trên $\partial U$. Theo phần 2, $v - u$ liên tục trên $\bar U$, nên $v$ cũng vậy.
:::

::: solution exr:esb-compute-powers
Với `PowerEnergy` trong `examples/N11/sobolev`:

| $a$ | $\varepsilon = 10^{-2}$ | $\varepsilon = 10^{-4}$ | $\varepsilon = 10^{-6}$ |
| --- | --- | --- | --- |
| $0.4$ | $6.05$ | $8.46$ | $9.42$ |
| $0.5$ | $14.47$ | $28.94$ | $43.40$ |
| $0.6$ | $34.20$ | $120.10$ | $335.87$ |

Với $a = 0.4$, năng lượng tiến tới $\frac{4\pi a^2}{1 - 2a} = 10.05$. Với $a = 0.5$, nó bằng $\pi \log \frac1\varepsilon$ và tăng cùng một lượng ở mỗi bước. Với $a = 0.6$, nó tăng như $\varepsilon^{-0.2}$, về cuối, mỗi bước nhân nó với khoảng $10^{0.4} = 2.51$. Với $a = 0.4$, phần còn thiếu là $\varepsilon^{0.2}$ của toàn bộ, nên $1$ phần trăm cần $\varepsilon = 10^{-10}$.
:::

::: solution exr:esb-lean-abs
Trên $(-1, 0)$ ta có $|x| = -x$ và trên $(0, 1)$ ta có $|x| = x$. Lấy tích phân từng phần trên mỗi nửa. Các số hạng biên bằng $0$.

```lean
import Mathlib

open MeasureTheory

theorem abs_weak_deriv {φ : ℝ → ℝ} (hd : Differentiable ℝ φ)
    (hc : Continuous (deriv φ)) (hl : φ (-1) = 0) (hr : φ 1 = 0) :
    ∫ x in (-1 : ℝ)..1, |x| * deriv φ x
      = -∫ x in (-1 : ℝ)..1, (SignType.sign x : ℝ) * φ x := by
  have parts : ∀ a b : ℝ, ∫ x in a..b, x * deriv φ x
      = b * φ b - a * φ a - ∫ x in a..b, φ x := fun a b => by
    simpa using intervalIntegral.integral_mul_deriv_eq_deriv_mul
      (u := fun x => x) (u' := fun _ => 1) (fun x _ => hasDerivAt_id' x)
      (fun x _ => (hd x).hasDerivAt) (by simp) (hc.intervalIntegrable a b)
  have h0 : ∀ᵐ x : ℝ, x ≠ 0 := by simp [ae_iff]
  have hL : ∀ᵐ x : ℝ, x ∈ Set.uIoc (-1 : ℝ) 0 → x < 0 := by
    filter_upwards [h0] with x hx hm
    rw [Set.uIoc_of_le (by norm_num)] at hm
    exact lt_of_le_of_ne hm.2 hx
  have hR : ∀ x : ℝ, x ∈ Set.uIoc (0 : ℝ) 1 → 0 < x := fun x hm => by
    rw [Set.uIoc_of_le (by norm_num)] at hm
    exact hm.1
  have a1 : ∫ x in (-1 : ℝ)..0, |x| * deriv φ x = ∫ x in (-1 : ℝ)..0, φ x := by
    rw [intervalIntegral.integral_congr_ae (g := fun x => -(x * deriv φ x))
      (by filter_upwards [hL] with x hx hm; simp [abs_of_neg (hx hm)]),
      intervalIntegral.integral_neg, parts]
    simp [hl]
  have a2 : ∫ x in (0 : ℝ)..1, |x| * deriv φ x = -∫ x in (0 : ℝ)..1, φ x := by
    rw [intervalIntegral.integral_congr_ae (g := fun x => x * deriv φ x)
      (.of_forall fun x hm => by simp [abs_of_pos (hR x hm)]), parts]
    simp [hr]
  have b1 : ∀ᵐ x : ℝ, x ∈ Set.uIoc (-1 : ℝ) 0 →
      (SignType.sign x : ℝ) * φ x = -φ x := by
    filter_upwards [hL] with x hx hm
    simp [sign_neg (hx hm)]
  have b2 : ∀ᵐ x : ℝ, x ∈ Set.uIoc (0 : ℝ) 1 →
      (SignType.sign x : ℝ) * φ x = φ x :=
    .of_forall fun x hm => by simp [sign_pos (hR x hm)]
  have hφ : ∀ a b : ℝ, IntervalIntegrable φ volume a b :=
    hd.continuous.intervalIntegrable
  have hs : ∀ a b : ℝ, IntervalIntegrable
      (fun x => (SignType.sign x : ℝ) * φ x) volume a b := fun a b => by
    refine (hφ a b).mono_fun ?_ (.of_forall fun x => ?_)
    · exact ((measurable_from_top (f := fun s : SignType => (s : ℝ))).comp
        measurable_sign).aestronglyMeasurable.mul
        hd.continuous.aestronglyMeasurable
    · rcases lt_trichotomy x 0 with h | h | h <;> simp [h]
  have ha : ∀ a b : ℝ, IntervalIntegrable
      (fun x => |x| * deriv φ x) volume a b := fun a b =>
    (continuous_abs.mul hc).intervalIntegrable a b
  rw [← intervalIntegral.integral_add_adjacent_intervals
      (ha (-1) 0) (ha 0 1),
    ← intervalIntegral.integral_add_adjacent_intervals
      (hs (-1) 0) (hs 0 1),
    a1, a2, intervalIntegral.integral_congr_ae b1,
    intervalIntegral.integral_congr_ae b2, intervalIntegral.integral_neg]
  ring
```
:::
