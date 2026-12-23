---
title: "Lời giải"
source: content/G8-riemannian-geometry/07-second-variation/solutions.md
source_hash: "363a1194"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:svar-opening
1. Với $L = 2$, hệ số là $\frac12 (\frac{\pi^2}{4} - 1) = 0.7337$, và với $L = 2\pi$, nó là $\frac{\pi}{2} (\frac14 - 1) = -1.1781$.
2. Cùng phép tính đó cho $\frac{\varepsilon^2 L}{4} \big( \frac{4\pi^2}{L^2} - 1 \big)$. Phép đẩy làm cung ngắn đi khi $L > 2\pi$.
3. Độ dài là $\int_0^L \sqrt{1 + u'^2} \, dt = L + \frac{\varepsilon^2 \pi^2}{4L} + O(\varepsilon^4)$. Không có số hạng âm nào.
:::

::: answer chk:svar-second
1. Ở đây $R = 0$ và $I(V, V) = \int_0^L \frac{\pi^2}{L^2} \cos^2 \frac{\pi t}{L} \, dt = \frac{\pi^2}{2L}$, và $\ell = 1$.
2. Ta có $V^\perp = 0$, nên biến phân bậc hai của độ dài bằng $0$. Với năng lượng, nó là $I(V, V) = \ell^2 \int_a^b \varphi'^2 \, dt$, trong đó $\ell$ là tốc độ.
3. Đường tròn $A$ hoàn toàn trắc địa, và $V$ bằng $0$ tại đầu mút $b$. Vậy các số hạng ở hai đầu mút bằng $0$, và biến phân bậc hai là $\int_0^b \big( \frac{\pi^2}{4b^2} \sin^2 \frac{\pi t}{2b} - \cos^2 \frac{\pi t}{2b} \big) dt = \frac{b}{2} \big( \frac{\pi^2}{4b^2} - 1 \big)$. Nó âm với $b > \frac{\pi}{2}$, tức là khi vượt quá cực của $A$.
:::

::: answer chk:svar-jacobi
1. Ta có $w = tE$ và $J = tE$. Vậy $I(V, V) = \int_0^1 4t^2 \, dt = \frac43$ và $I(J, J) = 1$.
2. Không. Điểm liên hợp đầu tiên nằm ở độ dài $\frac{\pi}{2} = 1.5708 < 1.6$ (@ex:jac-cpn), nên @thm:svar-jacobi áp dụng được.
3. Câu thứ nhất: có, như trên mặt trụ. Câu thứ hai: không. Không có điểm liên hợp nào (@prop:jac-nonpositive), nên theo @prop:svar-near, nó ngắn nhất so với các đường cong ở gần.
:::

::: answer chk:svar-index
1. Trong $\mathbb{R}^n$, chỉ số là $0$. Trong $S^2 \times \mathbb{R}$, các điểm liên hợp nằm tại $\pi$, $2\pi$ và $3\pi < 10$. Mỗi điểm có bội $1$, vì hướng của $\mathbb{R}$ cho các trường $tE$ không có không điểm nào khác. Vậy chỉ số là $3$.
2. Điểm liên hợp duy nhất ở bên trong nằm tại $\pi$, nên chỉ số là $3$. Điểm cuối liên hợp với bội $3$, và đó là số chiều của không gian null.
3. Trong bước ở bên trái $t_*$, với $t_* = b$: chỉ số tại $t_*$ giống như ngay trước đó. Không gian null tại $t_*$ chỉ được tính với $t > t_*$.
:::

::: answer chk:svar-cut
1. Với mỗi $\xi$, $c(\xi) = \infty$, và $\operatorname{Cut}(p) = \emptyset$, vì mọi đường trắc địa đều ngắn nhất.
2. Đó là các đoạn thẳng từ $0$ đến $(\frac12, 0)$ và đến $(-\frac12, 0)$. Chúng hợp thành đường tròn $x_2 = 0$, một đường trắc địa đóng có độ dài $1$.
3. Mỗi điểm cắt của $p$ liên hợp với $p$ dọc theo mỗi đường trắc địa ngắn nhất, nên giả thiết không thỏa mãn. Cũng có nhiều hơn hai đường trắc địa ngắn nhất.
:::

::: answer chk:svar-bonnet-myers
1. Từ $3k = 12$ ta được $k = 4$, và $\operatorname{diam} M \le \frac{\pi}{2}$.
2. Với $n = 1$ ta có $\operatorname{Ric} = 0$, nên @eq:svar-ric-bound đúng với mọi $k$. Nhưng $\mathbb{R}$ đầy đủ và không compact.
3. Không có $k > 0$ nào thỏa mãn @eq:svar-ric-bound, vì $\operatorname{Ric}(v, v) = 0$ với $v$ theo hướng của $\mathbb{R}$.
:::

::: answer chk:svar-sharp
1. Ở đây $\operatorname{Ric} = \frac14 g$ và $n = 4$, nên $k = \frac{1}{12}$. Cận là $\pi \sqrt{12} = 10.883$, và đường kính là $2\pi \sqrt2 = 8.886$.
2. Trên các vectơ đơn vị, giá trị nhỏ nhất của $\operatorname{Ric}$ là $1$, trên nhân tử $S^2$. Vì $n = 5$, số $k$ lớn nhất có thể lấy là $\frac14$.
3. Nhóm này giao hoán, nên tâm của nó là toàn bộ xuyến, và tâm này vô hạn.
:::

::: answer chk:svar-synge
1. Ta có $K = 0$, nên $I(E, E) = 0$. Các vòng kín song song đều có cùng độ dài.
2. Trên $S^n$, nó là ánh xạ đồng nhất: các vectơ hằng của $\mathbb{R}^{n+1}$ vuông góc với mặt phẳng của đường tròn là các trường song song. Đường trắc địa đóng ngắn nhất của $\mathbb{R}P^n$ nâng lên thành một nửa đường tròn từ $x$ đến $-x$. Vectơ $e$ tại $-x$ và vectơ $-e$ tại $x$ có cùng ảnh. Vậy $Q = -1$.
3. Không, theo @thm:svar-frankel, nếu các mặt compact và nhúng và $M$ liên thông: $2 + 2 \ge 4$.
:::

::: answer chk:svar-computing
1. Trường tăng tuyến tính từ $0$ đến $1$ rồi giảm về $0$. Vậy $\int |V'|^2 \, dt = \frac{4}{L}$ và $\int |V|^2 \, dt = \frac{L}{3}$. Do đó $I(V, V) = \frac{4}{L} - \frac{L}{3} < 0$ với $L > 2\sqrt3 = 3.4641$. Ngưỡng đúng là $\pi$.
2. Mọi đường trắc địa từ $p$ gặp nhau tại $-p$ sau độ dài $\pi$. Vậy $F(\alpha, \pi) = F(\beta, \pi)$ với mọi $\beta$. Nghiệm không cô lập, và tại đó đạo hàm theo hướng $\beta$ bằng $0$. Các phương trình của phương pháp Newton không có nghiệm duy nhất.
3. Điểm khởi đầu ở xa đường trắc địa ngắn hơn. Phương pháp Newton có thể thất bại, hoặc nó có thể tìm được một đường trắc địa khác không ngắn hơn. Khi đó chương trình không thấy đường trắc địa ngắn hơn nào, và $c$ tìm được quá lớn.
:::

## Bài tập

::: solution exr:svar-length-four
Theo @eq:svar-sphere-length, độ thay đổi là $\big( \frac{\pi^2}{16} - 1 \big) \varepsilon^2 = -0.383150 \cdot 0.01 = -0.003832$. Độ thay đổi đúng là $3.996175 - 4 = -0.003825$. Hiệu $7 \cdot 10^{-6}$ có cỡ $\varepsilon^4 = 10^{-4}$, nhân với một hằng số nhỏ.
:::

::: solution exr:svar-sphere-radius
Mọi độ cong thiết diện đều là $\frac{1}{r^2}$, nên $\operatorname{Ric}(v, v) = \frac{n-1}{r^2} |v|^2$ và $k = \frac{1}{r^2}$. Cận là $\pi r$. Đây là khoảng cách giữa hai điểm đối nhau, nên nó bằng đường kính.
:::

::: solution exr:svar-index-seven
Ở đây $n - 1 = 3$. Các điểm liên hợp ở bên trong nằm tại $\pi$ và $2\pi$, vì $2\pi < 7 < 3\pi$. Vậy chỉ số là $6$. Muốn chỉ số ít nhất là $10$ thì cần bốn điểm liên hợp ở bên trong, nên $L > 4\pi = 12.566$. Khi đó chỉ số ít nhất là $12$. Với $3\pi < L \le 4\pi$, chỉ số là $9$.
:::

::: solution exr:svar-which
Các nhóm $\pi_1(S^1 \times S^3) \cong \mathbb{Z}$ và $\pi_1(T^3) \cong \mathbb{Z}^3$ là vô hạn. Vậy theo @cor:svar-betti, hai đa tạp compact này không có mêtric nào như vậy. Tích của các mêtric tròn trên $S^2 \times S^2$ có $\operatorname{Ric} = g$ (@ex:rcur-einstein-product).
:::

::: solution exr:svar-surface
1. Trường $V$ vuông góc với $\gamma'$, $\ell = 1$, và hai đầu mút cố định. Ta có $V' = f'E$, và $\langle R_\gamma V, V \rangle = f^2 K$, vì $E, \gamma'$ là một cơ sở trực chuẩn của mặt phẳng tiếp xúc. Vậy @eq:svar-length cho khẳng định.
2. Các trường Jacobi dọc theo xích đạo với $J(0) = 0$ là các bội của $\sin\frac{t}{c} \, E$ (@ex:jac-spheroid). Điểm liên hợp đầu tiên nằm ở độ dài $c\pi$. Vậy một cung ngắn nhất so với các đường cong ở gần khi độ dài nhỏ hơn $c\pi$ (@prop:svar-near), và không ngắn nhất khi độ dài lớn hơn $c\pi$ (@thm:svar-jacobi).

    Với $c < 1$, nửa xích đạo có độ dài $\pi > c\pi$, nên nó không ngắn nhất. Với $c \ge 1$, nó ngắn nhất. Thật vậy, ánh xạ $(x, y, z) \mapsto (x, y, \frac{z}{c})$ từ ellipsoid tròn xoay đến mặt cầu không làm cho đường cong nào dài hơn. Vậy khoảng cách giữa hai điểm đối diện của xích đạo ít nhất là khoảng cách $\pi$ của chúng trên mặt cầu. Vậy câu trả lời là $c < 1$.
:::

::: solution exr:svar-cut-examples
*Mặt trụ.* Lấy các đường tròn có độ dài $2\pi$ và $p = (0, 0)$, với một góc $\theta$ và một độ cao $h$. Khoảng cách từ $p$ đến $(\theta, h)$ với $|\theta| \le \pi$ là $\sqrt{\theta^2 + h^2}$. Đường trắc địa $t(\cos\beta, \sin\beta)$ ngắn nhất đúng khi $t|\cos\beta| \le \pi$. Vậy $\operatorname{Cut}(p)$ là đường thẳng $\theta = \pi$ đối diện với $p$, và $c = \infty$ theo hai hướng thẳng đứng. Phần còn lại là dải $(-\pi, \pi) \times \mathbb{R}$, và nó vi phôi với $\mathbb{R}^2$.

*Mặt phẳng xạ ảnh.* Các đường trắc địa là ảnh của các đường tròn lớn. Với một điểm ở góc $t \le \pi$ so với $x$ trên mặt cầu, khoảng cách giữa hai ảnh là $\min(t, \pi - t)$. Vậy $c = \frac{\pi}{2}$ theo mọi hướng. Quỹ tích cắt là ảnh của đường tròn lớn vuông góc với $x$, một đường thẳng xạ ảnh. Phần còn lại là ảnh của một nửa mặt cầu mở, tức là một đĩa mở.
:::

::: solution exr:svar-cut-symmetric
Đặt $\ell = c(\xi)$, $\gamma = \gamma_\xi$ và $q = \gamma(\ell)$, và gọi $\sigma(t) = \gamma(\ell - t)$ là đường trắc địa đi ngược lại từ $q$. Đường trắc địa $\gamma$ ngắn nhất từ $p$ đến $q$, nên $\sigma$ ngắn nhất từ $q$ đến $p$. Vậy khoảng cách cắt của nó ít nhất là $\ell$. Theo phần 1 của @thm:svar-cut-characterization, có hai trường hợp.

- Điểm $q$ liên hợp với $p$ dọc theo $\gamma$. Khi đó $p$ liên hợp với $q$ dọc theo $\sigma$ (@exr:jac-conjugate-symmetric).
- Có một đường trắc địa ngắn nhất khác từ $p$ đến $q$. Đi ngược lại, đó là một đường trắc địa có độ dài $\ell$ từ $q$ đến $p$ và khác $\sigma$.

Trong cả hai trường hợp, phần 2 của định lý, áp dụng tại $q$, cho thấy khoảng cách cắt dọc theo $\sigma$ không quá $\ell$. Vậy nó bằng $\ell$, và $p = \sigma(\ell)$ là điểm cắt.
:::

::: solution exr:svar-quotients
Cho $M = S^n/\Gamma$ với mêtric làm cho $\pi \colon S^n \to M$ trở thành một phép đẳng cự địa phương. Nó có $K = 1$, nên $\operatorname{diam} M \le \pi$. Vì $M$ compact, có $x, y \in S^n$ với $d(\pi(x), \pi(y)) = \operatorname{diam} M$. Hình chiếu của một đường cong ngắn nhất từ $x$ đến $\tau y$ có cùng độ dài, với mỗi $\tau \in \Gamma$. Vậy $d(x, \tau y) \ge \operatorname{diam} M$.

Giả sử $\operatorname{diam} M = \pi$. Khi đó $d(x, \tau y) = \pi$, nên $\tau y = -x$ với mỗi $\tau \in \Gamma$. Với $\tau = 1$, điều này cho $y = -x$. Vậy $\tau y = y$ với mọi $\tau$, và $\Gamma$ chỉ có một phần tử. Đây là một mâu thuẫn. Do đó $\operatorname{diam} M < \pi$.
:::

::: solution exr:svar-two-closed
Gọi $\alpha$ và $\beta$ là các đường trắc địa đóng, và giả sử các ảnh của chúng rời nhau. Các ảnh compact, nên có một cặp $p = \alpha(u)$, $q = \beta(v)$ có khoảng cách nhỏ nhất $\ell > 0$. Cho $\gamma \colon [0, \ell] \to M$ là một đường trắc địa ngắn nhất có tốc độ đơn vị từ $p$ đến $q$ (@thm:hori-hopf-rinow).

Gọi $A$ là ảnh của một đoạn ngắn của $\alpha$ quanh $u$, và $B$ là ảnh của một đoạn ngắn của $\beta$ quanh $v$. Đây là các đường cong nhúng và hoàn toàn trắc địa. Không đường cong nào từ $A$ đến $B$ ngắn hơn $\ell$. Vậy $\gamma$ vuông góc với cả hai (@cor:rgeo-perpendicular). Cho $E$ là một trường đơn vị song song dọc theo $\gamma$ với $E \perp \gamma'$. Số chiều là $2$, nên $E(0)$ tiếp xúc với $A$ và $E(\ell)$ tiếp xúc với $B$. Do đó với $s$ nhỏ, các đường cong $c_s(t) = \exp(sE(t))$ đi từ $A$ đến $B$. Như trong chứng minh của @thm:svar-frankel, biến phân bậc nhất của độ dài bằng $0$ và biến phân bậc hai là $-\int_0^\ell K \, dt < 0$. Vậy $c_s$ ngắn hơn $\ell$ với $s \ne 0$ nhỏ. Đây là một mâu thuẫn.
:::

::: solution exr:svar-ricci-decay
Giả sử $M$ không compact. Theo @prop:hori-ray, có một tia $\gamma$ từ $p$, tức là một đường trắc địa có tốc độ đơn vị với $d(\gamma(s), \gamma(t)) = |s - t|$. Vậy điểm $\gamma(t)$ có khoảng cách $t$ đến $p$.

Chọn $\alpha > 0$ với $\alpha^2 + \frac14 < c$. Đặt $a = r_0$, $b = a e^{\pi/\alpha}$ và $f(t) = \sqrt{t} \sin(\alpha \log\frac{t}{a})$. Khi đó $f(a) = f(b) = 0$. Hàm $f$ là phần ảo của $\sqrt{a}$ nhân với $\sqrt{t/a} \, e^{i\alpha \log(t/a)} = (t/a)^\mu$ với $\mu = \frac12 + i\alpha$, và $\mu(\mu - 1) = -(\alpha^2 + \frac14)$. Vậy
$$ f'' = -\Big( \alpha^2 + \frac14 \Big) \frac{f}{t^2} . $$
Cho $E_2, \dots, E_n$ là các trường song song dọc theo $\gamma$ tạo thành một cơ sở trực chuẩn của $\gamma'(t)^\perp$. Trên $[a, b]$, tích phân từng phần cho
$$ \sum_{i=2}^{n} I(fE_i, fE_i) = \int_a^b \big( (n-1) f'^2 - \operatorname{Ric}(\gamma', \gamma') f^2 \big) dt \le (n-1) \int_a^b \Big( \alpha^2 + \frac14 - c \Big) \frac{f^2}{t^2} \, dt < 0 . $$
Vậy có một $I(fE_i, fE_i)$ âm. Theo @cor:svar-minimum, $\gamma$ không ngắn nhất từ $\gamma(a)$ đến $\gamma(b)$. Điều này mâu thuẫn với việc $\gamma$ là một tia.

*Số $\frac14$ không đủ.* Mặt paraboloid của @ex:svar-paraboloid không compact, và $n = 2$, nên $\operatorname{Ric} = Kg$. Điểm thấp nhất $p$ của nó có khoảng cách $s$ đến các điểm ở khoảng cách $r$ đến trục. Ta có $s^2 K \ge \frac14$ đúng khi $2s \ge 1 + r^2$, tức là
$$ \operatorname{arsinh} r \ge 1 + r^2 - r\sqrt{1 + r^2} . $$
Vế phải là $\sqrt{1 + r^2} \, (\sqrt{1 + r^2} - r) = \frac{\sqrt{1 + r^2}}{\sqrt{1 + r^2} + r} \le 1$. Vậy điều kiện của bài tập đúng với $c = \frac14$ tại mọi điểm có $r \ge \sinh 1$.
:::

::: solution exr:svar-weinstein
Giả sử $\varphi$ không có điểm bất động. Hàm $x \mapsto d(x, \varphi(x))$ liên tục trên $M$ compact. Vậy nó có một giá trị nhỏ nhất $\ell > 0$, tại một điểm $p$. Cho $\gamma \colon [0, \ell] \to M$ là một đường trắc địa ngắn nhất có tốc độ đơn vị từ $p$ đến $\varphi(p)$.

*Vận tốc.* Ta chứng minh rằng $d\varphi_p \gamma'(0) = \gamma'(\ell)$. Cho $x = \gamma(t)$ với $0 < t < \ell$. Đi dọc theo $\gamma$ từ $x$ đến $\varphi(p)$, rồi dọc theo $\varphi \circ \gamma$ đến $\varphi(x)$. Đường này có độ dài $(\ell - t) + t = \ell$. Vì $d(x, \varphi(x)) \ge \ell$, nó là một đường cong ngắn nhất. Vậy nó không có chỗ gãy tại $\varphi(p)$ (@cor:rgeo-shortest-is-geodesic). Đó là điều cần chứng minh.

*Một trường song song.* Gọi $P \colon T_pM \to T_{\varphi(p)}M$ là phép vận chuyển song song dọc theo $\gamma$. Ánh xạ $A = P^{-1} \circ d\varphi_p$ là một ánh xạ trực giao của $T_pM$. Cả $P$ và $d\varphi_p$ đều bảo toàn định hướng, nên $\det A = 1$. Theo bước thứ nhất, $A\gamma'(0) = \gamma'(0)$. Vậy $A$ biến $\gamma'(0)^\perp$ thành chính nó với định thức $1$. Không gian này có số chiều lẻ $n - 1$. Nếu $1$ không phải là một trị riêng trên đó, thì định thức sẽ là $(-1)^{n-1} = -1$, như trong chứng minh của @thm:svar-synge. Vậy có một vectơ đơn vị $e \perp \gamma'(0)$ với $Ae = e$. Trường song song $E$ với $E(0) = e$ có $E(\ell) = Pe = d\varphi_p e$.

*Các đường cong ngắn hơn.* Đặt $c_s(t) = \exp(sE(t))$ và $x_s = \exp_p(se)$. Khi đó $c_s$ đi từ $x_s$ đến $\exp(s \, d\varphi_p e) = \varphi(x_s)$. Biến phân bậc nhất của độ dài bằng $0$, vì $E \perp \gamma'$, và $Z = 0$. Theo @eq:svar-length, biến phân bậc hai là $-\int_0^\ell K(E, \gamma') \, dt < 0$. Vậy $d(x_s, \varphi(x_s)) < \ell$ với $s \ne 0$ nhỏ. Đây là một mâu thuẫn.

*Định lý Synge.* Cho $M$ compact, liên thông và được định hướng, với $K > 0$ và $n$ chẵn. Phủ phổ dụng $\tilde{M}$ của nó với mêtric của @prop:rmet-covering-metric là compact, như trong chứng minh của @cor:svar-finite-group. Nó được định hướng bởi nâng của định hướng, và nó có $K > 0$. Một phép biến đổi phủ $\tau$ là một phép đẳng cự của $\tilde{M}$. Nó bảo toàn định hướng, vì phép chiếu bảo toàn định hướng và không đổi khi hợp với $\tau$. Vậy $\tau$ có một điểm bất động, và do đó $\tau = 1$. Theo @thm:covr-deck-group, $\pi_1(M)$ tầm thường.
:::

::: solution exr:svar-minimal
Gọi $A$ và $B$ là các siêu mặt, và giả sử $A \cap B = \emptyset$. Như trong chứng minh của @thm:svar-frankel, có một đường trắc địa ngắn nhất $\gamma \colon [0, \ell] \to M$ có tốc độ đơn vị từ $p \in A$ đến $q \in B$ với $\ell = d(A, B) > 0$. Nó vuông góc với $A$ và $B$. Vậy $T_pA = \gamma'(0)^\perp$ và $T_qB = \gamma'(\ell)^\perp$. Cho $E_2, \dots, E_n$ là các trường song song dọc theo $\gamma$ tạo thành một cơ sở trực chuẩn của $\gamma'(t)^\perp$. Khi đó mọi $E_i(0)$ tiếp xúc với $A$ và mọi $E_i(\ell)$ tiếp xúc với $B$.

*Các biến phân.* Cố định $i$. Chọn một đường cong trong $A$ có vận tốc $E_i(0)$ tại $s = 0$, và một đường cong trong $B$ có vận tốc $E_i(\ell)$. Với $s$ nhỏ, viết chúng thành $\exp_p(u(s))$ và $\exp_q(w(s))$. Gọi $P_t$ là phép vận chuyển song song dọc theo $\gamma$ đến $\gamma(t)$, và đặt
$$ f(s, t) = \exp_{\gamma(t)} \Big( sE_i(t) + \Big(1 - \frac{t}{\ell}\Big) P_t\big( u(s) - sE_i(0) \big) + \frac{t}{\ell} P_t\big( w(s) - sE_i(\ell) \big) \Big) . $$
Các đường cong $c_s = f(s, \cdot)$ đi từ $A$ đến $B$. Các vectơ $u(s) - sE_i(0)$ và $w(s) - sE_i(\ell)$ có đạo hàm $0$ tại $s = 0$, nên trường biến phân là $E_i$.

*Tổng.* Ta có $L(c_s) \ge \ell = L(c_0)$. Vậy biến phân bậc hai của độ dài không âm. Theo @eq:svar-length và @eq:svar-ends, nó là
$$ -\int_0^\ell K(E_i, \gamma') \, dt + \langle \mathrm{II}_B(E_i, E_i), \gamma' \rangle(\ell) - \langle \mathrm{II}_A(E_i, E_i), \gamma' \rangle(0) \ge 0 . $$
Tổng của $\mathrm{II}_B(E_i, E_i)$ theo $i$ là vectơ độ cong trung bình của $B$ tại $q$, và vectơ này bằng $0$. Điều đó cũng đúng với $A$ tại $p$. Vậy tổng theo $i$ là $-\int_0^\ell \operatorname{Ric}(\gamma', \gamma') \, dt \ge 0$. Điều này mâu thuẫn với $\operatorname{Ric} > 0$.
:::

::: solution exr:svar-cpn-index
Theo @ex:jac-cpn, có một cơ sở của các trường Jacobi pháp tuyến với $J(0) = 0$ mà các giá trị của chúng trực giao với nhau tại mỗi thời điểm. Một trường có độ dài $\frac12 |\sin 2t|$ và hai trường có độ dài $|\sin t|$. Vậy một tổ hợp triệt tiêu tại một thời điểm $t > 0$ đúng khi mỗi trường trong đó triệt tiêu.

- Tại $t = \frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}, \dots$, chỉ trường thứ nhất triệt tiêu. Bội là $1$.
- Tại $t = \pi, 2\pi, \dots$, cả ba trường triệt tiêu. Bội là $3$.

Theo @thm:svar-morse-index, chỉ số của một đường trắc địa có độ dài $L$ là
$$ \#\{j \ge 1 : j\tfrac{\pi}{2} < L\} + 2 \cdot \#\{j \ge 1 : j\pi < L\} . $$
Với $L = 2$, chỉ $\frac{\pi}{2} = 1.571$ ở bên trong, và chỉ số là $1$. Với $L = 4$, các điểm tại $\frac{\pi}{2}$ và $\pi = 3.142$ ở bên trong, còn $\frac{3\pi}{2} = 4.712$ thì không. Chỉ số là $1 + 3 = 4$. Chương trình tìm được cùng các số này.
:::

::: solution exr:svar-cut-topology
Theo @thm:svar-cut-domain, $c$ hữu hạn, và theo @lem:svar-cut-continuous, nó liên tục. Gọi $e$ là thu hẹp của $\exp_p$ lên $\bar\Omega_p$.

1. Ánh xạ $S_p \to M$, $\xi \mapsto \exp_p(c(\xi)\xi)$, liên tục, và ảnh của nó là $\operatorname{Cut}(p)$. Với $n \ge 2$, mặt cầu $S_p$ liên thông. Vậy $\operatorname{Cut}(p)$ liên thông.
2. Với $x = \exp_p(t\xi) \ne p$ với $0 < t \le c(\xi)$ và $0 \le s \le 1$, đặt
$$ H_s(x) = \exp_p\big( ((1 - s)t + s \, c(\xi)) \, \xi \big) . $$
Định nghĩa này không phụ thuộc cách chọn $t\xi$: nếu $x \notin \operatorname{Cut}(p)$, chỉ có một $t\xi \in \bar\Omega_p$ có ảnh $x$. Nếu $x \in \operatorname{Cut}(p)$, thì $t = c(\xi)$ và $H_s(x) = x$. Ta có $H_0(x) = x$ và $H_1(x) \in \operatorname{Cut}(p)$. Ngoài ra $H_s(x) \ne p$, vì độ dài của vectơ nằm trong $(0, c(\xi)]$.

    *Tính liên tục.* Ánh xạ $1 \times e \colon [0, 1] \times \bar\Omega_p \to [0, 1] \times M$ liên tục từ một không gian compact lên một không gian Hausdorff. Vậy nó đóng. Nghịch ảnh của $[0, 1] \times (M \setminus \{p\})$ là $[0, 1] \times (\bar\Omega_p \setminus \{0\})$, và thu hẹp lên đó cũng đóng. Vậy một ánh xạ từ $[0, 1] \times (M \setminus \{p\})$ liên tục nếu hợp thành của nó với $1 \times e$ liên tục. Với $H$, hợp thành này là $(s, t\xi) \mapsto \exp_p(((1 - s)t + s \, c(\xi))\xi)$, và nó liên tục.
3. Theo @thm:svar-cut-domain, $\bar\Omega_p$ đồng phôi với hình cầu đóng, với $\{c(\xi)\xi\}$ là mặt cầu biên. Ánh xạ $e$ biến biên thành điểm duy nhất của $\operatorname{Cut}(p)$, và nó là một song ánh từ $\Omega_p$ đến phần còn lại. Vậy nó cho một song ánh liên tục lên $M$ từ hình cầu có biên được dán thành một điểm. Không gian thứ nhất compact và $M$ là Hausdorff, nên đây là một phép đồng phôi. Hình cầu có biên được dán thành một điểm đồng phôi với $S^n$.
:::

::: solution exr:svar-myers-ricci
1. Cho $v$ là một vectơ đơn vị và $v = e_1, \dots, e_n$ là một cơ sở trực chuẩn. Khi đó $\operatorname{Ric}(v, v) = \sum_{i \ge 2} K(e_i, v) \ge (n - 1)k$. Điều ngược lại sai: $S^2 \times S^2$ có $\operatorname{Ric} = g$, nên @eq:svar-ric-bound đúng với $k = \frac13$. Nhưng $K = 0$ với một mặt phẳng có một vectơ từ mỗi nhân tử.
2. Với $q \ne p$, có một đường trắc địa ngắn nhất $\gamma$ từ $p$ đến $q$. Chứng minh của @thm:svar-bonnet-myers chỉ dùng cận cho $\operatorname{Ric}$ dọc theo $\gamma$. Vậy $d(p, q) \le \frac{\pi}{\sqrt{k}}$. Theo bất đẳng thức tam giác, khoảng cách giữa hai điểm không quá $\frac{2\pi}{\sqrt{k}}$. Vậy $M$ bị chặn, và theo @thm:hori-hopf-rinow, nó compact.
3. Giả sử $M$ không compact. Theo @prop:hori-ray, có một tia $\gamma$ từ $p$. Nó ngắn nhất giữa hai điểm bất kỳ của nó. Vậy theo @thm:svar-jacobi, không điểm $\gamma(t)$ nào với $t > 0$ liên hợp với $p$. Do đó ma trận đối xứng $U$ của @prop:jac-radial tồn tại với mọi $t > 0$. Đặt $u = \operatorname{tr} U$. Vết của $R_\gamma$ là $\operatorname{Ric}(\gamma', \gamma')$, và $\operatorname{tr} U^2 \ge \frac{u^2}{n - 1}$ theo bất đẳng thức Cauchy-Schwarz cho các trị riêng. Vậy vết của @eq:jac-radial cho
$$ u' \le -\frac{u^2}{n - 1} - \operatorname{Ric}(\gamma', \gamma') . $$
Theo giả thiết, có một $t_1 \ge 1$ sao cho $\int_1^t \operatorname{Ric}(\gamma', \gamma') \, d\tau \ge 1 + u(1)$ với mọi $t \ge t_1$. Ta lấy tích phân từ $1$ đến $t$. Với $t \ge t_1$
$$ -u(t) \ge -u(1) + \int_1^t \operatorname{Ric}(\gamma', \gamma') \, d\tau + \frac{1}{n - 1} \int_1^t u^2 \, d\tau \ge G(t) , \qquad G(t) = 1 + \frac{1}{n - 1} \int_{t_1}^t u^2 \, d\tau . $$
Vì $G \ge 1$, ta được $G' = \frac{u^2}{n - 1} \ge \frac{G^2}{n - 1}$. Vậy $\big( \frac{1}{G} \big)' \le -\frac{1}{n - 1}$ và $\frac{1}{G(t)} \le 1 - \frac{t - t_1}{n - 1}$. Với $t = t_1 + n - 1$, vế phải bằng $0$, nhưng $\frac{1}{G} > 0$. Đây là một mâu thuẫn.
:::

::: solution exr:svar-negative-closed
1. *Sự tồn tại.* Theo @thm:hori-closed-geodesic, lớp này chứa một đường trắc địa đóng.

    *Các nâng.* Cho $\gamma_0$ và $\gamma_1$ là hai đường trắc địa đóng trong lớp. Ta tham số hóa cả hai với chu kỳ $1$, nên tốc độ của chúng là các hằng số $\ell_0, \ell_1 > 0$. Cho $\pi \colon \tilde{M} \to M$ là phủ phổ dụng, với mêtric làm cho $\pi$ trở thành một phép đẳng cự địa phương. Ta nâng một phép đồng luân các vòng kín từ $\gamma_0$ đến $\gamma_1$ thành một ánh xạ $\tilde{H}(s, u)$ trên $[0, 1] \times \mathbb{R}$. Với mỗi $s$, có một phép biến đổi phủ $\tau_s$ với $\tilde{H}(s, u + 1) = \tau_s \tilde{H}(s, u)$. Nó phụ thuộc liên tục vào $s$, nên nó không đổi, $\tau_s = \tau$. Do đó các nâng $\tilde\gamma_i(u) = \tilde{H}(i, u)$ thỏa mãn $\tilde\gamma_i(u + 1) = \tau \tilde\gamma_i(u)$.

    *Các đường trắc địa trong $\tilde{M}$.* Theo @cor:hori-covering-complete, $\tilde{M}$ đầy đủ. Cho $x \in \tilde{M}$. Theo @prop:jac-nonpositive và @thm:jac-conjugate-critical, $\exp_x$ là một vi phôi địa phương. Trang bị cho $T_x\tilde{M}$ mêtric làm cho $\exp_x$ trở thành một phép đẳng cự địa phương. Các đường thẳng qua $0$ là đường trắc địa với mọi thời gian, nên theo @thm:hori-hopf-rinow, mêtric này đầy đủ. Theo @thm:hori-covering, $\exp_x$ là một ánh xạ phủ, và vì $\tilde{M}$ đơn liên, nó là một vi phôi. Vậy hai điểm $x, y$ được nối bởi đúng một đường trắc địa trên $[0, 1]$. Nó phụ thuộc trơn vào $x$ và $y$: ánh xạ $(x, v) \mapsto (x, \exp_x v)$ từ $T\tilde{M}$ đến $\tilde{M} \times \tilde{M}$ là song ánh, và đạo hàm của nó khả nghịch ở mọi nơi.

    *Năng lượng.* Gọi $\sigma_u \colon [0, 1] \to \tilde{M}$ là đường trắc địa từ $\tilde\gamma_0(u)$ đến $\tilde\gamma_1(u)$, $V_u = \partial_u \sigma_u$ và $e(u) = E(\sigma_u)$. Phép đẳng cự $\tau$ biến $\sigma_u$ thành $\sigma_{u+1}$, nên $e(u + 1) = e(u)$. Ta dùng @eq:svar-energy tại mỗi $u$. (Chứng minh của nó không cần $\ell > 0$, nên $\sigma_u$ có thể là hằng.) Các đường cong $u \mapsto \tilde\gamma_i(u)$ là đường trắc địa, nên $Z = 0$ tại hai đầu mút. Do đó
$$ e''(u) = I(V_u, V_u) = \int_0^1 \big( |V_u'|^2 - \langle R_{\sigma_u} V_u, V_u \rangle \big) dt \ge 0 . $$
    Một hàm lồi tuần hoàn là hằng. Vậy $e'' = 0$ và cả hai số hạng triệt tiêu: $V_u' = 0$, và $\langle R_{\sigma_u} V_u, V_u \rangle = 0$. Vì $K < 0$, điều thứ hai có nghĩa là $V_u$ và $\sigma_u'$ phụ thuộc tuyến tính tại mỗi $t$.

    *Kết luận.* Nếu $e = 0$, thì $\tilde\gamma_0 = \tilde\gamma_1$. Cho $e > 0$ và lấy $u = 0$. Trường $V_0$ song song, và $V_0(0) = \tilde\gamma_0'(0) \ne 0$. Vậy $V_0 = \lambda \sigma_0'$ với một hằng số $\lambda \ne 0$. Khi đó $\sigma_0$ và $\tilde\gamma_0$ có cùng phương tại điểm chung của chúng. Vậy $\sigma_0(t) = \tilde\gamma_0(t/\lambda)$, và $\sigma_0(1) = \tilde\gamma_0(a)$ với $a = \frac{1}{\lambda}$. Ngoài ra $\tilde\gamma_1'(0) = V_0(1) = \lambda \sigma_0'(1) = \tilde\gamma_0'(a)$. Vậy $\tilde\gamma_1(0) = \tilde\gamma_0(a)$ và $\tilde\gamma_1'(0) = \tilde\gamma_0'(a)$. Hai đường trắc địa có chung một vận tốc thì trùng nhau. Vậy $\tilde\gamma_1(u) = \tilde\gamma_0(u + a)$ với mọi $u$, và $\gamma_1(u) = \gamma_0(u + a)$.
2. Với một trường pháp tuyến $V$ thỏa mãn $V(L) = V(0)$, ta có $\langle R_\gamma V, V \rangle = K |\gamma'|^2 |V|^2 \le 0$. Vậy $I(V, V) \ge 0$, và chỉ số là $0$.
3. Cho $\gamma$ có tốc độ đơn vị. Gọi $N$ là trường pháp tuyến đơn vị dọc theo $\gamma$ sao cho $\gamma', N$ là một cơ sở dương. Vì $\gamma'$ song song và phép vận chuyển bảo toàn độ dài, góc và định hướng, $N$ song song. Nó khép kín: $N(L) = N(0)$. Vậy $I(N, N) = -\int_0^L K \, dt < 0$, và chỉ số ít nhất là $1$.
:::

::: solution exr:svar-ellipsoid-index
Phép thử `TestIndexEllipsoid` trong `examples/G8/variation` làm điều này. Độ cong dọc theo đường trắc địa được tính với các bước có độ dài không quá $0.05$, và phép chia đôi dừng lại ở một khoảng có độ dài $10^{-6}$. Các độ dài được làm tròn.

| Hướng | Điểm liên hợp đầu tiên | Trị riêng âm đầu tiên | Hiệu |
| --- | --- | --- | --- |
| $0$ | $4.66492$ | $4.66497$ | $5.6 \cdot 10^{-5}$ |
| $0.6283$ | $4.36958$ | $4.36965$ | $7.6 \cdot 10^{-5}$ |
| $1.2566$ | $3.26754$ | $3.26760$ | $6.0 \cdot 10^{-5}$ |
| $1.8850$ | $2.96663$ | $2.96667$ | $4.3 \cdot 10^{-5}$ |
| $2.5133$ | $3.67282$ | $3.67288$ | $5.2 \cdot 10^{-5}$ |
| $3.1416$ | $4.32354$ | $4.32359$ | $5.0 \cdot 10^{-5}$ |
| $3.7699$ | $4.13384$ | $4.13388$ | $4.0 \cdot 10^{-5}$ |
| $4.3982$ | $3.62371$ | $3.62374$ | $3.2 \cdot 10^{-5}$ |
| $5.0265$ | $3.48184$ | $3.48187$ | $3.1 \cdot 10^{-5}$ |
| $5.6549$ | $4.05263$ | $4.05268$ | $4.4 \cdot 10^{-5}$ |

Theo mỗi hướng, trị riêng xuất hiện sau điểm liên hợp một chút. Điều này phải như vậy nếu các tích phân chính xác: trước điểm liên hợp, $I$ xác định dương trên $\mathcal{V}$, nên cũng xác định dương trên các trường tuyến tính từng khúc. Hiệu này do số đoạn là hữu hạn.
:::

::: solution exr:svar-lean
Từ $\pi < L\sqrt{k}$ ta được $\pi^2 < L^2 k$ bằng cách bình phương, nên $\pi^2/L^2 < k$. Phần còn lại là dấu của một tích.

```lean
example (L k : ℝ) (hk : 0 < k) (hL : Real.pi / Real.sqrt k < L) :
    L * (Real.pi ^ 2 / L ^ 2 - k) / 2 < 0 := by
  have hs : 0 < Real.sqrt k := Real.sqrt_pos.2 hk
  have hL0 : 0 < L := lt_trans (div_pos Real.pi_pos hs) hL
  have h : Real.pi < L * Real.sqrt k := (div_lt_iff₀ hs).1 hL
  have h2 : Real.pi ^ 2 < k * L ^ 2 := by
    have h3 := pow_lt_pow_left₀ h Real.pi_pos.le two_ne_zero
    rw [mul_pow, Real.sq_sqrt hk.le] at h3
    linarith
  have h4 : Real.pi ^ 2 / L ^ 2 < k := (div_lt_iff₀ (by positivity)).2 h2
  have h5 : L * (Real.pi ^ 2 / L ^ 2 - k) < 0 := mul_neg_of_pos_of_neg hL0 (by linarith)
  linarith
```
:::
