---
title: "Lời giải"
source: content/G8-riemannian-geometry/05-jacobi-fields/solutions.md
source_hash: "0a0dea1f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jac-opening
1. Nhiều nhất là $\varepsilon = \frac{\pi}{180} = 0.01745$, sau độ dài $\frac{\pi}{2}$.
2. Ta có $\sinh r = 100$, nên $r = 5.298$.
3. Đó là $f(r) = a \sin\frac{r}{a}$.
:::

::: answer chk:jac-equation
1. Đó là $J = \cos t \, E(t)$. Gọi $\sigma$ là đường tròn lớn với $\sigma'(0) = E(0)$. Trong mặt cầu lớn $S^2$ chứa $\gamma$ và $\sigma$, các đường tròn lớn xuất phát vuông góc với $\sigma$ đều gặp nhau tại hai cực của $\sigma$, ở $t = \pm\frac{\pi}{2}$.
2. Chỉ có $(t - a)\gamma'(t)$.
3. Phương trình trở thành $J'' - R(J, \gamma')\gamma' = 0$. Các nghiệm không đổi.
:::

::: answer chk:jac-dexp
1. Theo tỉ số $\frac{\sinh 2}{2} = 1.813$. Một vectơ song song với $v$ có độ dài không đổi.
2. Đó là $J(t) = t\gamma'(t)$, với $J(1) = \gamma'(1)$ có độ dài $|v|$.
3. Đó là $\frac{\pi}{\sqrt{k}}$ (với $n \ge 2$). Ở khoảng cách này $\mathrm{sn}_k = 0$, nên $d\exp_p$ không khả nghịch.
:::

::: answer chk:jac-conjugate
1. Các điểm $\gamma(\pi), \gamma(2\pi), \dots, \gamma(5\pi)$, mỗi điểm có bội $n - 1$.
2. Không. Đạo hàm của $\exp_p$ khả nghịch tại mỗi điểm của $B_\rho(0)$.
3. Một điểm, vì $c' = 0$ theo @eq:jac-envelope.
:::

::: answer chk:jac-growth
1. Khoảng cách là $0.01 \, (\frac{1}{2} - \frac{4}{6} \cdot \frac{1}{8}) = 0.00417$.
2. Ta có $|J(2)| \ge 6$, vì $|J|$ lồi với $|J(0)| = 0$.
3. Nó cho $(|J|^2)' > 0$ với $t > 0$ nhỏ. Trường $(1 - t)w$ trong $\mathbb{R}^n$ có một không điểm, nhưng $J(0) \ne 0$.
:::

::: answer chk:jac-volume
1. Ta có $U = \frac{1}{a} \cot\frac{t}{a}$ nhân với ma trận đơn vị, và $\theta = \big( a \sin\frac{t}{a} \big)^{n-1}$.
2. Hàm $\varphi = \theta^{1/(n-1)}$ lõm với $\varphi = t + O(t^2)$ gần $0$. Vậy nó nằm dưới tiếp tuyến $t$ của nó tại $0$.
3. Các trị riêng là số thực, nên $\operatorname{tr} U^2$ là một tổng các bình phương $\mu_a^2$. Với một phép quay góc $90^\circ$, ta có $\operatorname{tr} U^2 = -2$.
:::

::: answer chk:jac-cartan
1. Điều kiện là $\bar{K}(\varphi(q)) = K(q)$ với mọi $q \in B_\rho(p)$, với ánh xạ $\varphi$ của @eq:jac-cartan-map.
2. Có $n$ tham số cho $\bar{p}$ và $\frac{n(n-1)}{2}$ tham số cho $L$. Tổng là $\frac{n(n+1)}{2}$.
3. Ánh xạ $\varphi$ cần $(\exp_p)^{-1}$, và bước cuối cần mỗi vectơ tại $q$ là một $J(1)$ nào đó.
:::

::: answer chk:jac-killing
1. Phép quay thứ nhất cho $\gamma'$, sai khác một hằng số. Phép quay thứ hai, quanh $\gamma(0)$, cho $\sin t \, E(t)$ với trường song song đơn vị $E \perp \gamma'$.
2. Các điểm $\gamma(\frac{\pi}{2})$ và $\gamma(\frac{3\pi}{2})$ với bội $1$, và $\gamma(\pi)$ và $\gamma(2\pi)$ với bội $5$.
3. Ở đây $S_\nu$ là số $\frac{\cos\beta}{r}$. Nếu $\cos\beta > 0$, thì tiêu điểm ở $t = \frac{r}{\cos\beta}$, trên trục của đường tròn. Nếu không thì không có tiêu điểm nào.
:::

::: answer chk:jac-computing
1. Với $n$ chẵn, vì bội là $n - 1$.
2. Có. Bội $2n - 1$ là số lẻ.
3. Lấy $v = \nu$ và một cơ sở $E_a$ của $T_pS$, và bắt đầu với $A = 1$ và $B = -S_\nu$.
:::

## Bài tập

::: solution exr:jac-euclidean
Ta có $R = 0$ và các trường hằng là song song, nên $J'' = 0$ và $J(t) = u + tw$ với $u, w \in \mathbb{R}^n$. Với $\gamma(t) = p + tv$, lấy các đường thẳng $f(s, t) = p + su + t(v + sw)$.
:::

::: solution exr:jac-equator
Dọc theo xích đạo $K = \frac{1}{4}$, nên $f'' + \frac{1}{4} f = 0$ và $f = 2\sin\frac{t}{2}$. Không điểm đầu tiên ở $2\pi$, nơi xích đạo trở về điểm đầu của nó. Nói chung, không điểm ở $c\pi$. Nó đến sau nửa vòng khi và chỉ khi $c > 1$.
:::

::: solution exr:jac-tangential
Ta có $(f\gamma')'' = f''\gamma'$ và $R_\gamma(f\gamma') = 0$. Vậy phương trình là $f'' = 0$, và $f = \alpha + \beta t$. Nếu $f$ có hai không điểm, thì $f = 0$.
:::

::: solution exr:jac-product-conjugate
Gọi $s$ là độ dài của phần của $\gamma'$ tiếp xúc với $S^2$. Với $s = 0$, mọi trường Jacobi là hàm afin, và không có điểm liên hợp nào. Với $s > 0$, các trường của @ex:jac-product-density là $\frac{\sin st}{s} E_1$ và $tE_2$. Một tổ hợp chỉ triệt tiêu tại $t > 0$ nếu phần dọc theo $E_2$ bằng $0$ và $\sin st = 0$. Vậy các điểm liên hợp ở $t = \frac{k\pi}{s}$ với $k = 1, 2, \dots$, với bội $1$.
:::

::: solution exr:jac-wronskian
Liên thông ở đây là liên thông mêtric, nên
$$ \big( \langle J', V \rangle - \langle J, V' \rangle \big)' = \langle J'', V \rangle + \langle J', V' \rangle - \langle J', V' \rangle - \langle J, V'' \rangle = -\langle R_\gamma J, V \rangle + \langle J, R_\gamma V \rangle = 0 $$
theo @eq:jac-symmetric. Nếu $J$ và $V$ triệt tiêu tại cùng một điểm, thì hằng số bằng $0$, và $\langle J', V \rangle = \langle J, V' \rangle$ dọc theo toàn bộ $\gamma$.
:::

::: solution exr:jac-two-zeros
Theo @eq:jac-tangential, $\langle J, \gamma' \rangle$ là một hàm afin $\alpha + \beta t$. Nó có hai không điểm, nên nó bằng $0$.
:::

::: solution exr:jac-sphere-determinant
Đặt $r = |v| > 0$ và $\gamma(t) = \exp_p(tv/r)$. Đạo hàm biến $v/r$ thành $\gamma'(r)$. Theo @prop:jac-dexp và @prop:jac-constant, nó biến một vectơ đơn vị $w \perp v$ thành $\frac{\sin r}{r} E(r)$. Ảnh của các vectơ trong một cơ sở trực chuẩn vuông góc với nhau, nên định thức là $\pm\big( \frac{\sin r}{r} \big)^{n-1}$. Dấu là $+$ nếu cơ sở tại $\gamma(r)$ được chọn bằng phép vận chuyển song song. Với $n \ge 2$, nó bằng $0$ khi và chỉ khi $|v| = k\pi$ với $k = 1, 2, \dots$
:::

::: solution exr:jac-conjugate-symmetric
Cho $\gamma \colon [0, b] \to M$ đi từ $p$ đến $q$, và đặt $\bar{\gamma}(t) = \gamma(b - t)$. Với một trường $J$ dọc theo $\gamma$, đặt $\bar{J}(t) = J(b - t)$. Khi đó $\bar{J}'' (t) = J''(b - t)$. Số hạng $R(J, \gamma')\gamma'$ chứa nhân tử $\gamma'$ hai lần, nên việc đổi dấu của nó không có ảnh hưởng. Do đó $J \mapsto \bar{J}$ là một đẳng cấu từ các trường Jacobi dọc theo $\gamma$ triệt tiêu ở cả hai đầu mút đến các trường như vậy dọc theo $\bar{\gamma}$. Hai không gian có cùng số chiều.
:::

::: solution exr:jac-revolution
1. Đặt $e = \frac{1}{f} \partial_\theta$. Khi đó $\gamma' = \cos\psi \, \partial_r + \sin\psi \, e$, và $N = -\sin\psi \, \partial_r + \cos\psi \, e$ là một trường song song đơn vị vuông góc với $\gamma'$. Vậy $\partial_\theta = f \sin\psi \, \gamma' + f \cos\psi \, N$. Hệ số thứ nhất là hằng số $c$ của @eq:rgeo-clairaut, đúng như @eq:jac-tangential đòi hỏi. Hệ số thứ hai là $f r'$.
2. Theo phần 1, trường $f(r(t)) \, r'(t) \, N$ là một trường Jacobi. Nó triệt tiêu tại $t_1$ và $t_2$. Nó không phải là trường không, vì $f > 0$ và $r$ không phải là hằng.
:::

::: solution exr:jac-boundary-values
Ánh xạ $J \mapsto (J(0), J(b))$ từ không gian các trường Jacobi đến $T_{\gamma(0)}M \times T_{\gamma(b)}M$ là tuyến tính, và cả hai không gian có số chiều $2n$. Một trường trong hạt nhân của nó triệt tiêu ở cả hai đầu mút, nên bằng $0$, vì hai đầu mút không liên hợp với nhau. Vậy ánh xạ là song ánh.

Trên một đường tròn lớn với $b = \pi$, mỗi trường Jacobi với $J(0) = 0$ có $J(\pi) = \beta\pi\gamma'(\pi)$. Với $w \perp \gamma'(\pi)$, $w \ne 0$, không có trường nào có $u = 0$. Với $w = 0$, có các trường $\sin t \, E$ với mọi trường song song $E \perp \gamma'$.
:::

::: solution exr:jac-cpn-ball
Theo @ex:rgeo-cpn, $\exp_p$ là một vi phôi trên hình cầu bán kính $\frac{\pi}{2}$. Mật độ trong @eq:jac-cpn như nhau với mọi hướng. Vậy theo @eq:jac-polar-volume, thể tích là
$$ \mathrm{vol}(S^{2n-1}) \int_0^r \sin^{2n-1} t \cos t \, dt = \frac{2\pi^n}{(n-1)!} \cdot \frac{\sin^{2n} r}{2n} = \frac{\pi^n}{n!} \sin^{2n} r . $$
Với $r = \frac{\pi}{2}$, đây là $\frac{\pi^n}{n!}$, thể tích của toàn bộ $\mathbb{C}P^n$. Phần nằm ngoài hình cầu là một $\mathbb{C}P^{n-1}$, một tập có thể tích $0$.
:::

::: solution exr:jac-linear-growth
Lấy $dx^2 + f(x)^2 dy^2$ trên $\mathbb{R}^2$ với $f(x) = 1 + x^4$. Khi đó $K = -\frac{f''}{f} = -\frac{12x^2}{1 + x^4} \le 0$, và $K = 0$ chỉ khi $x = 0$. Đặt $\gamma(t) = (0, t)$. Đây là một đường trắc địa có tốc độ đơn vị, vì $f(0) = 1$ và $f'(0) = 0$. Dọc theo nó $K = 0$, nên $J'' = 0$ và $J = tE$ với một trường song song $E$. Do đó $|J(t)| = t \, |J'(0)|$. Mỗi tập mở quanh một điểm của $\gamma$ chứa những điểm có $K < 0$.
:::

::: solution exr:jac-biinvariant
1. Với các trường bất biến trái, $R(X, Y)Z = -\frac{1}{4} [[X, Y], Z]$ (@exr:lcc-lie-group với $c = \frac{1}{2}$). Vậy $R_\gamma Y = -\frac{1}{4} [[Y, X], X] = -\frac{1}{4} [X, [X, Y]]$. Ma trận này trong một khung bất biến trái là hằng. Một trường có các thành phần $y(t)$ trong khung này có đạo hàm $y' + \frac{1}{2} (\operatorname{ad} X) y$. Vậy các trường song song là $e^{-\frac{t}{2} \operatorname{ad} X} y_0$. Ma trận mũ này giao hoán với $(\operatorname{ad} X)^2$, nên $R_\gamma$ là cùng ma trận hằng đó trong một khung song song.
2. Ánh xạ $\operatorname{ad} X$ phản đối xứng. Vậy các trị riêng của nó là $0$ và các cặp $\pm i\lambda_j$ với $\lambda_j > 0$, và mỗi cặp cho một mặt phẳng trong đại số Lie mà trên đó $R_\gamma = \frac{1}{4} \lambda_j^2$. Các trường Jacobi với $J(0) = 0$ là các tổng của hai loại trường. Loại thứ nhất là $\sin(\frac{1}{2} \lambda_j t) E$ với $E$ song song trong một trong các mặt phẳng này, và loại thứ hai là $tE$ với $E$ trong hạt nhân. Vậy các điểm liên hợp ở $t = \frac{2\pi k}{\lambda_j}$ với $k = 1, 2, \dots$ Bội bằng hai lần số các $j$ với $\lambda_j t \in 2\pi\mathbb{Z}$, nên nó chẵn.
3. Với mặt cầu đơn vị $S^3$, ta có $K = 1 = \frac{1}{4} |[X, Y]|^2$ với $X, Y$ trực chuẩn (@prop:rcur-biinvariant). Vậy $\lambda = 2$, và các điểm liên hợp ở $k\pi$ với bội $2$.
:::

::: solution exr:jac-hypersurface-focal
1. Theo @eq:jac-centres, các tiêu điểm ở $t = \frac{1}{\kappa_i}$ với các $\kappa_i$ dương. Số nhỏ nhất trong các số này ứng với $\kappa_i$ lớn nhất, tức là $\kappa$.
2. Cho $x(s)$ là một đường cong trong $S$ với $x(0) = p$ và $x'(0) = X$, và đặt $h(s) = |x(s) - q|^2$. Khi đó $h'(0) = -2t \langle X, \nu \rangle = 0$ và
$$ h''(0) = 2|X|^2 + 2 \langle x''(0), p - q \rangle = 2|X|^2 - 2t \langle x''(0), \nu \rangle = 2 \big( |X|^2 - t \langle S_\nu X, X \rangle \big) , $$
vì phần pháp tuyến của $x''(0)$ là $\mathrm{II}(X, X)$. Vậy $p$ là một điểm tới hạn của $|x - q|^2$ trên $S$ với đạo hàm cấp hai $2(1 - t\kappa_i)$ theo hướng $e_i$. Đạo hàm này dương theo mọi hướng với $\kappa > 0$ và $t < \frac{1}{\kappa}$, và cả với $\kappa \le 0$ và mọi $t > 0$. Khi đó $p$ là một cực tiểu địa phương ngặt. Với $t > \frac{1}{\kappa} > 0$, nó âm theo hướng của vectơ riêng ứng với $\kappa$.
:::

::: solution exr:jac-four-cusps
1. Cho $p$ là đầu mút của trục thứ nhất, và đo $\alpha$ từ trục thứ hai. Các phép phản xạ qua hai mặt phẳng tọa độ chứa trục thứ nhất là các phép đẳng cự của $E$ cố định $p$. Chúng biến đường trắc địa thành đường trắc địa và điểm liên hợp thành điểm liên hợp. Vậy $\rho(-\alpha) = \rho(\alpha)$ và $\rho(\pi - \alpha) = \rho(\alpha)$. Đạo hàm của phương trình thứ nhất tại $0$ và $\pi$, và của phương trình thứ hai tại $\pm\frac{\pi}{2}$, cho $\rho' = 0$ tại các hướng đó.

    Gần mỗi hướng này, $\rho'$ là một hàm lẻ. Hàm $\rho$ giải tích và không phải là hằng, nên $\rho'$ đổi dấu ở đó. Theo định lý, đây là tất cả các điểm lùi.
2. Phép thử `TestCusps` tìm thấy bốn điểm lùi trong mỗi trường hợp, với $180$ hướng. Với các bán trục $1, 1.2, 1.5$, các giá trị của $\rho$ đi từ $3.12016$ đến $4.56143$ tại $(1, 0, 0)$, từ $2.88773$ đến $4.75553$ tại $(0, 1.2, 0)$ và từ $3.57073$ đến $4.41406$ tại $(0, 0, 1.5)$. Các điểm khác là $(0.7821, 0.5127, 0.6804)$, $(-0.1621, 0.4249, 1.3816)$ và $(0.6442, 0, 1.1473)$ trên ellipsoid này, và một điểm trên mỗi ellipsoid $2, 1.5, 1$ và $1, 1.1, 3$.
3. Khoảng các giá trị của $\rho$ co lại thành một điểm. Điểm rốn là $(0.59330, 0, 1.20748)$. Tại $(0.6442, 0, 1.1473)$, các giá trị đi từ $3.76254$ đến $4.03088$, và tại điểm gần hơn $(0.5972, 0.0072, 1.2031)$ thì từ $3.94474$ đến $3.97905$. Vẫn có bốn điểm lùi, trên một đường cong ngày càng nhỏ. Tại điểm rốn, mọi độ dài là $3.96636$, và đường cong chỉ còn là điểm đối diện.
:::

::: solution exr:jac-analytic
1. Cho $c \colon [0, 1] \to M$ là một đường cong từ $p \in U$. Theo @lem:rgeo-uniformly-normal và tính compact, có một $\rho > 0$ sao cho $\exp$ là một vi phôi từ hình cầu bán kính $\rho$ lên $B_\rho(c(s))$ với mỗi $s$.

    *Một bước.* Cho $\psi$ là một phép đẳng cự từ một lân cận của $c(s)$ đến một tập mở của $M'$. Đặt $\varphi_s = \exp_{\psi(c(s))} \circ \, d\psi \circ (\exp_{c(s)})^{-1}$ trên $B_\rho(c(s))$. Theo @eq:rgeo-exp-isometry, $\varphi_s = \psi$ gần $c(s)$. Dạng $\varphi_s^* g' - g$ giải tích trên hình cầu và triệt tiêu gần tâm của nó. Hình cầu liên thông, nên dạng này bằng $0$, và $\varphi_s$ là một phép đẳng cự địa phương trên toàn bộ hình cầu.

    *Dọc theo một đường cong.* Chọn $0 = s_0 < \dots < s_k = 1$ với $c([s_i, s_{i+1}]) \subset B_\rho(c(s_i))$. Bắt đầu với $\psi = \varphi$ tại $s_0$. Trong bước tại $s_{i+1}$, lấy $\psi$ là ánh xạ $\varphi_{s_i}$ gần $c(s_{i+1})$. Kết quả là một phép đẳng cự địa phương gần mỗi điểm $c(s)$. Theo @thm:rgeo-isometry-rigidity, nó không phụ thuộc vào cách chia: tập các $s$ mà hai kết quả trùng nhau gần $c(s)$ vừa mở vừa đóng.

    *Không phụ thuộc vào đường cong.* Nếu một đường cong $\tilde{c}$ có cùng hai đầu mút nằm gần $c$, thì ta cũng có $\tilde{c}([s_i, s_{i+1}]) \subset B_\rho(c(s_i))$. Các ánh xạ $\varphi_{s_i}$ và $\varphi_{s_{i+1}}$ trùng nhau gần $\tilde{c}(s_{i+1})$, theo tính cứng trên phần của giao hai hình cầu của chúng nối được với $c(s_{i+1})$. Vậy $\tilde{c}$ cho cùng kết quả ở điểm cuối. Do đó một phép đồng luân cố định hai đầu mút không làm đổi kết quả. Vì $M$ đơn liên, $\Phi(c(1)) = \varphi_{s_k}(c(1))$ chỉ phụ thuộc vào $c(1)$. Đây là một phép đẳng cự địa phương, và $\Phi = \varphi$ trên $U$, nhờ các đường cong trong $U$.
2. Phần 1 với $\varphi^{-1}$ cho một phép đẳng cự địa phương $\Psi \colon M' \to M$. Ánh xạ $\Psi \circ \Phi$ là ánh xạ đồng nhất trên $U$, nên theo tính cứng, nó là ánh xạ đồng nhất của $M$. Tương tự, $\Phi \circ \Psi$ là ánh xạ đồng nhất. Không có điều kiện trên $M'$ thì điều này sai: với mặt phẳng $M$ và một xuyến phẳng $M'$, ánh xạ $\Phi$ là phép chiếu, và phép chiếu không đơn ánh.
3. Cho $M = S^2$, và cho $M'$ là $S^2$ với một mêtric được thay đổi trong một đĩa nhỏ, sao cho $K$ không phải là hằng. Ánh xạ đồng nhất của một tập mở nằm ngoài đĩa là một phép đẳng cự. Một phép đẳng cự địa phương $\Phi \colon M \to M'$ sẽ có ảnh vừa mở vừa compact. Vậy $\Phi$ sẽ là toàn ánh, và $M'$ sẽ có $K = 1$ ở mọi nơi. Thay vào đó, Ambrose giả sử rằng $\varphi$ có một tính chất như @eq:jac-cartan dọc theo mọi đường trắc địa gấp khúc từ $p$. Cụ thể, các phép vận chuyển song song dọc theo các đường trắc địa gấp khúc tương ứng biến $R$ thành $R'$.
:::

::: solution exr:jac-hundred
Phép thử `TestHundred` dùng các điểm `Point(p, q)` với $\cos p = 1 - \frac{2i - 1}{100}$ và $q = 2\pi i\sqrt{2}$, và góc $2\pi i\sqrt{3}$ của hướng, với $i = 1, \dots, 100$. Độ dài nhỏ nhất là $2.85839$, lớn nhất là $4.84296$, và trung bình là $3.89149$. Khi bước giảm một nửa, không độ dài nào thay đổi quá $10^{-8}$.

Trên ellipsoid này, $K$ đi từ $\frac{a^2}{b^2 c^2} = 0.30864$ đến $\frac{c^2}{a^2 b^2} = 1.56250$. Các số $\pi/\sqrt{K}$ là $5.65487$ và $2.51327$, và mọi độ dài nằm giữa hai số này. Điều này luôn đúng. Chẳng hạn, cho $K \le k$, cho $f$ là nghiệm của @eq:jac-surface với không điểm đầu tiên $t_0$, và đặt $g = \mathrm{sn}_k$. Khi đó $(f'g - fg')' = (k - K)fg \ge 0$ chừng nào $f, g \ge 0$. Nếu $t_0 < \frac{\pi}{\sqrt{k}}$, thì $f'(t_0) g(t_0) \ge 0$. Nhưng $f'(t_0) < 0$ và $g(t_0) > 0$. Cận kia có được khi đổi vai trò của $f$ và $g$.
:::

::: solution exr:jac-lean
Quy tắc tích cho $(-kf)g + f'g' - \big( f'g' + f(-kg) \big)$, và `ring` cho thấy biểu thức này bằng $0$.

```lean
example (k f g f' g' : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hf' : ∀ t, HasDerivAt f' (-k t * f t) t) (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (-k t * g t) t) (t : ℝ) :
    HasDerivAt (fun s => f' s * g s - f s * g' s) 0 t :=
  (((hf' t).mul (hg t)).sub ((hf t).mul (hg' t))).congr_deriv (by ring)
```
:::
