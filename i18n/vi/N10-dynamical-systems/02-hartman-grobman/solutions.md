---
title: Lời giải
source: content/N10-dynamical-systems/02-hartman-grobman/solutions.md
source_hash: "4db379c5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hgr-linear-maps
1. $\operatorname{diag}(2, 1)$ có trị riêng $1$ và không hyperbolic. $\operatorname{diag}(3, \frac13)$ là hyperbolic, với $E^u$ là trục $x$ và $E^s$ là trục $y$. Ma trận có các hàng $(1, 1)$ và $(1, 0)$ có các trị riêng $\phi = \frac{1 + \sqrt 5}{2}$ và $-1/\phi$, vì $\mu^2 - \mu - 1 = 0$. Nó là hyperbolic, với $E^u$ sinh bởi $(\phi, 1)$ và $E^s$ sinh bởi $(-1/\phi, 1)$.
2. $\gamma = \log 4 / \log \frac12 = -2$. Đường cong qua $(1, 1)$ là $y = 1/x^2$ với $x > 0$.
3. Ma trận của nó có $\mu^2 = -\frac14$, nên các trị riêng của nó là $\pm \frac i2$, có môđun $\frac12$. Vì $A^2 = -\frac14 I$, cứ hai bước thì một điểm $z$ được đưa tới $-z/4$: quỹ đạo quay quanh gốc tọa độ theo các bước luân phiên và co lại với hệ số trung bình $\frac12$.
:::

::: answer chk:hgr-hyperbolic
1. Đạo hàm tại $0$ là $\operatorname{diag}(\frac12, 3)$, nên $0$ là một điểm yên ngựa.
2. Với $a = 0$, ánh xạ là $(1 + y, \, 0.3 x)$, với một điểm bất động duy nhất $(\frac{10}{7}, \frac37)$. Đạo hàm có các hàng $(0, 1)$ và $(0.3, 0)$ và các trị riêng $\pm \sqrt{0.3} = \pm 0.5477$, nên điểm bất động là một điểm hút.
3. Đúng: các trị riêng $e^{-1}$ và $e^{-2}$ nhỏ hơn $1$, như @prop:hgr-time-one dự đoán cho một nút ổn định.
:::

::: answer chk:hgr-theorem
1. Phần ổn định của $T(u)$ là $u_s$ và $\Phi(u)_s$ tính tại $f^{-1}(x)$, nên $f^{-1}$ phải xác định trên toàn $\mathbb{R}^n$, và liên tục để $T(u)$ liên tục.
2. Ở đây $F = (y^2, 0)$, nên $u_u = 0$. Tọa độ thứ hai của $f^{-k}(x, y)$ là $y/2^k$, nên $u_s = -\sum_{k \ge 1} 2^{-(k-1)} y^2 4^{-k} = -\frac{y^2}{4} \cdot \frac87 = -\frac{2y^2}{7}$. Vậy $h(x, y) = (x - \frac27 y^2, \, y)$, và $h(f(x, y)) = (\frac x2 + y^2 - \frac87 y^2, \, 2y) = (\frac12 (x - \frac27 y^2), \, 2y)$.
3. Chỉ có $h = I$: theo @lem:hgr-unique với $F = G = 0$, nghiệm $u = 0$ là nghiệm bị chặn duy nhất.
:::

::: answer chk:hgr-flows
1. $h_s(\mathbf{0}) = e^{-sB} h(\varphi_s(\mathbf{0})) = e^{-sB} h(\mathbf{0}) = \mathbf{0}$, vì $\mathbf{0}$ là một điểm cân bằng.
2. Dọc một nghiệm, $z = y + c x^2$ có $z' = 2y + x^2 - 2c x^2$, và $z' = 2z$ đòi hỏi $1 - 2c = 2c$, nên $c = \frac14$ và $h(x, y) = (x, y + x^2/4)$.
3. Có. Để chứng minh $h_s - I$ bị chặn, nó dùng @eq:hgr-voc, đẳng thức chặn $\varphi_s - e^{sB}$, và nó dùng việc $\varphi_s$ là một phép đồng phôi với mọi $s$.
:::

::: answer chk:hgr-not-smooth
1. $h(x) = x^3$, vì $(2x)^3 = 8x^3$.
2. $\frac19 = (\frac13)^2$ là một cộng hưởng bậc $2$. Các tích $2^{-m_1} 3^{-m_2}$ với $m_1 + m_2 \ge 2$ không bao giờ bằng $\frac12$ hay $\frac13$, nên $\frac12$ và $\frac13$ không cộng hưởng.
3. $h(f(x, y)) = (2x, \, 3y + x^2 + 4c x^2)$ và $A h(x, y) = (2x, \, 3y + 3c x^2)$, nên $c = -1$.
:::

::: answer chk:hgr-periodic-orbits
1. $Df^2(p_0) = Df(p_1) Df(p_0) = \operatorname{diag}(\frac23, \frac34)$. Chu trình là hyperbolic, và nó hút, dù mỗi thừa số là một điểm yên ngựa.
2. Các nhân tử là $1$, $e^{-0.4\pi} = 0.2846$ và $e^{-0.2\pi} = 0.5335$. Chu trình là hyperbolic và hút.
3. Dòng di chuyển các điểm của $\Gamma$ dọc theo $\Gamma$, và $\varphi_T$ giữ cố định tất cả chúng, nên vectơ tiếp xúc $\mathbf{f}(\mathbf{p})$ là một vectơ riêng ứng với $1$. Một ánh xạ di chuyển một điểm tuần hoàn bằng các bước nhảy, và không có hướng nào mà động lực giữ cố định.
:::

::: answer chk:hgr-koenigs
1. Với $w = 1/x$, ánh xạ trở thành $w \mapsto (w + 1)/\lambda$, và $w + \frac{1}{1 - \lambda}$ được nhân với $1/\lambda$. Vậy $\varphi(x) = \dfrac{(1 - \lambda) x}{1 - \lambda + x}$, hàm này có $\varphi(0) = 0$, $\varphi'(0) = 1$ và $1/\varphi(f(x)) = 1/(\lambda \varphi(x))$.
2. Viết $\varphi = x + 4x^2 + \frac{32}{3} x^3 + c x^4 + \cdots$. Hệ số của $x^4$ trong $\varphi(f(x))$ là $4 \cdot 1 + \frac{32}{3} \cdot \frac34 + \frac{c}{16} = 12 + \frac{c}{16}$, đến từ $f^2$, $f^3$ và $f^4$. Cho nó bằng $\frac c2$ ta được $c = \frac{192}{7}$.
3. Công thức chia cho $\lambda^n$. Với $\lambda = 0$, không thể có phép liên hợp nào với $x \mapsto \lambda x = 0$, vì $h \circ f = 0$ sẽ làm $h$ là hằng.
:::

## Bài tập

::: solution exr:hgr-which-hyperbolic
Ma trận thứ nhất là hyperbolic, với $E^u$ là trục $x$ và $E^s$ là trục $y$. Phép quay một góc vuông có các trị riêng $\pm i$, và phép trượt có trị riêng kép $1$; cả hai đều không hyperbolic. Ma trận thứ tư có $\mu^2 - 3\mu + 1 = 0$, nên $\mu = \frac{3 \pm \sqrt 5}{2}$, tức là $2.618$ và $0.382$. Nó là hyperbolic, với $E^u$ sinh bởi $(\phi, 1)$ và $E^s$ sinh bởi $(1, -\phi)$, trong đó $\phi = \frac{1 + \sqrt 5}{2}$. Ma trận cuối là một phép quay, với các trị riêng $0.6 \pm 0.8 i$ có môđun $1$, và không hyperbolic.
:::

::: solution exr:hgr-three-by-three
Trị riêng $3$ có không gian riêng suy rộng sinh bởi $e_1$ và $e_2$, và $\frac12$ có vectơ riêng $e_3$. Vậy $E^u = \operatorname{span}(e_1, e_2)$ và $E^s = \operatorname{span}(e_3)$. Quỹ đạo là $A^k x = (3^k + k 3^{k-1}, \, 3^k, \, 2^{-k})$ với mọi số nguyên $k$. Khi $k \to \infty$, hai tọa độ đầu tăng như $k 3^{k-1}$ và $3^k$, còn tọa độ thứ ba dần tới $0$. Khi $k \to -\infty$, hai tọa độ đầu dần tới $0$ và tọa độ thứ ba tăng như $2^{|k|}$. Điểm này không nằm trong không gian con nào, và quỹ đạo không bị chặn theo cả hai chiều, như phần 3 của @prop:hgr-splitting nói.
:::

::: solution exr:hgr-time-one-eigenvalues
Nếu $B$ có các trị riêng $\mu_1, \mu_2$, thì $e^B$ có $e^{\mu_1}, e^{\mu_2}$, theo dạng Jordan hoặc theo @prop:hgr-time-one. Vì $|e^\mu| = e^{\operatorname{Re} \mu}$, môđun bằng $1$ đúng khi $\operatorname{Re} \mu = 0$. Ma trận $B$ có các hàng $(1, -1)$ và $(1, 1)$ có các trị riêng $1 \pm i$, và $e^B = e \begin{pmatrix} \cos 1 & -\sin 1 \\ \sin 1 & \cos 1 \end{pmatrix}$ có các trị riêng phức $e^{1 \pm i}$, có môđun $e$.
:::

::: solution exr:hgr-henon-fixed
Với $a = 0.3$ và $b = 0.3$, các điểm bất động thỏa $0.3 x^2 + 0.7 x - 1 = 0$, nên $x = (-0.7 \pm 1.3)/0.6$, tức là $x = 1$ và $x = -\frac{10}{3}$. Các điểm bất động là $(1, 0.3)$ và $(-\frac{10}{3}, -1)$. Đạo hàm có vết $-0.6 x$ và định thức $-0.3$. Tại $(1, 0.3)$, các trị riêng là nghiệm của $\mu^2 + 0.6 \mu - 0.3 = 0$, nên $\mu = -0.3 \pm \sqrt{0.39}$, tức là $0.3245$ và $-0.9245$: một điểm hút. Tại $(-\frac{10}{3}, -1)$, chúng là nghiệm của $\mu^2 - 2\mu - 0.3 = 0$, nên $\mu = 1 \pm \sqrt{1.3}$, tức là $2.1402$ và $-0.1402$: một điểm yên ngựa. Tổng quát, $a x^2 + 0.7 x - 1 = 0$ có một nghiệm thực khi $a = 0$, và với $a \ne 0$ khi $0.49 + 4a \ge 0$. Vậy $H$ có một điểm bất động đúng khi $a \ge -0.1225$.
:::

::: solution exr:hgr-classify
Trước hết giả sử $\lambda, \mu > 0$ và cả hai đều nhỏ hơn $1$. Chọn $\alpha > 0$ với $\lambda^\alpha = \mu$, tức là $\alpha = \log \mu / \log \lambda$, và cho $h(x) = \operatorname{sign}(x) |x|^\alpha$. Nó là một phép đồng phôi của $\mathbb{R}$, và $h(\lambda x) = \lambda^\alpha h(x) = \mu h(x)$. Cùng công thức đó dùng được khi cả hai lớn hơn $1$, và khi cả hai đều âm, vì $h(\lambda x) = \operatorname{sign}(\lambda) |\lambda|^\alpha h(x)$ với $|\lambda|^\alpha = |\mu|$.

Ngược lại, cho $h$ liên hợp $x \mapsto \lambda x$ với $x \mapsto \mu x$. Một phép đồng phôi của $\mathbb{R}$ là đơn điệu chặt. Nếu $h$ tăng, $x \mapsto \mu x = h(\lambda h^{-1}(x))$ tăng đúng khi $\lambda > 0$, và điều này cũng đúng khi $h$ giảm, vì khi đó hai lần đảo chiều triệt tiêu nhau. Vậy $\lambda$ và $\mu$ cùng dấu. Một phép liên hợp đưa các quỹ đạo dần tới điểm bất động $0$ thành các quỹ đạo dần tới $h(0) = 0$, vì $0$ là điểm bất động duy nhất của mỗi ánh xạ. Vậy $|\lambda| < 1$ khi và chỉ khi $|\mu| < 1$.
:::

::: solution exr:hgr-adapted-two
1. Đa thức đặc trưng là $\mu^2 - \mu + \frac12$, với các nghiệm $\frac{1 \pm i}{2}$ có môđun $\frac{1}{\sqrt 2}$, nên $A$ là co. Nhưng $A e_2 = (1, 1)$ có độ dài $\sqrt 2$, nên chuẩn toán tử Euclid ít nhất là $\sqrt 2$.
2. $A(x, y) = (y, \, y - x/2)$, nên $\lVert A(x, y) \rVert^2 = y^2 + (2y - x - y)^2 = y^2 + (y - x)^2 = x^2 - 2xy + 2y^2$, bằng một nửa của $x^2 + (2y - x)^2 = 2x^2 - 4xy + 4y^2$.
3. Vectơ $w = (1, \lambda)$ với $\lambda = \frac{1 + i}{2}$ là một vectơ riêng. Phần thực và phần ảo của nó, $u = (1, \frac12)$ và $v = (0, \frac12)$, tạo thành một cơ sở trong đó $A$ tác động như $\frac12 \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$, một phép quay theo sau là phép co giãn với hệ số $\frac{1}{\sqrt 2}$. Tọa độ của $(x, y)$ trong cơ sở này là $(x, \, 2y - x)$, và chuẩn là chuẩn Euclid của các tọa độ.
:::

::: solution exr:hgr-planar-conjugacy
Theo @exr:hgr-classify, $h_1(x) = \operatorname{sign}(x) |x|^\alpha$ với $2^{-\alpha} = \frac13$, nên $\alpha = \log 3 / \log 2 = 1.585$, liên hợp $x/2$ với $x/3$. Và $h_2(y) = \operatorname{sign}(y) |y|^\beta$ với $2^\beta = 5$, nên $\beta = \log 5 / \log 2 = 2.322$, liên hợp $2y$ với $5y$. Khi đó $h(x, y) = (h_1(x), h_2(y))$ liên hợp $\operatorname{diag}(\frac12, 2)$ với $\operatorname{diag}(\frac13, 5)$. Cả hai số mũ đều lớn hơn $1$, nên $h$ khả vi tại $0$ với $Dh(0) = 0$, còn $h^{-1}$, với các số mũ $1/\alpha$ và $1/\beta$, thì không.
:::

::: solution exr:hgr-power-conjugacy
$h(x) = \operatorname{sign}(x) |x|^\alpha$ với $\alpha = \log 3 / \log 2$. Vì $\alpha > 1$, $h(x)/x \to 0$, nên $h'(0) = 0$. Nghịch đảo $\operatorname{sign}(y) |y|^{1/\alpha}$ có $|y|^{1/\alpha} / |y| \to \infty$ và không khả vi tại $0$. Nếu $k$ khả vi tại $0$, thì lấy đạo hàm $k(x/2) = k(x)/3$ tại $0$ ta được $k'(0)/2 = k'(0)/3$, nên $k'(0) = 0$.
:::

::: solution exr:hgr-koenigs-second
Với $f = \lambda x + x^2$, $\varphi(f(x)) = \lambda x + (1 + a \lambda^2) x^2 + (2a\lambda + b \lambda^3) x^3 + O(x^4)$, và biểu thức này phải bằng $\lambda x + \lambda a x^2 + \lambda b x^3 + O(x^4)$. Vậy $a(\lambda - \lambda^2) = 1$ và $b(\lambda - \lambda^3) = 2a\lambda$, tức là
$$ a = \frac{1}{\lambda (1 - \lambda)}, \qquad b = \frac{2}{\lambda (1 - \lambda)(1 - \lambda^2)} . $$
Với $\lambda = \frac12$, chúng bằng $4$ và $2 / \frac{3}{16} = \frac{32}{3}$.
:::

::: solution exr:hgr-cycle-multipliers
1. Phương trình cho $r$ không chứa $\theta$, và $r = 1$ là một điểm cân bằng của nó, nên đường tròn đơn vị là một quỹ đạo tuần hoàn chu kỳ $2\pi$. Mọi nghiệm trở lại mặt cắt sau thời gian $2\pi$, nên ánh xạ Poincaré là ánh xạ thời gian $2\pi$, ký hiệu $R$, của $r' = r - r^3$. Đạo hàm của $r - r^3$ tại $1$ là $-2$, nên $R'(1) = e^{-4\pi}$ theo @prop:hgr-time-one trong một chiều. Các nhân tử là $1$ và $e^{-4\pi} = 3.5 \times 10^{-6}$.
2. Trong tọa độ Descartes, trường là $(x(1 - r^2) - y, \, y(1 - r^2) + x)$, với độ phân kỳ $2(1 - r^2) - 2r^2 = 2 - 4r^2$. Trên đường tròn nó bằng $-2$, và $\exp \int_0^{2\pi} (-2) \, dt = e^{-4\pi}$.
3. Nhân tử mới là $e^{2\pi c}$. Chu trình là hyperbolic khi $c \ne 0$, và là một chu trình yên ngựa khi $c > 0$.
:::

::: solution exr:hgr-saddle-unstable
Theo @thm:hgr-hartman-grobman, có một phép đồng phôi $h \colon U \to V$ với $h(p) = 0$ và $h \circ f = A \circ h$ trên $U \cap f^{-1}(U)$. Lấy một quả cầu đóng $N \subseteq U$ quanh $p$, và một quả cầu $D$ quanh $0$ theo chuẩn thích nghi với $D \subseteq h(N)$. Với mọi lân cận $W$ của $p$, tập $h(W \cap N)$ chứa một điểm $z = (z_s, z_u)$ với $z_u \ne 0$. Nếu $f^k(x)$ nằm lại trong $N$ với mọi $k$, với $x = h^{-1}(z)$, thì $h(f^k(x)) = A^k z$ với mọi $k$, và $\lVert (A^k z)_u \rVert \ge \lambda^{-k} \lVert z_u \rVert \to \infty$. Nhưng $h(N)$ bị chặn, mâu thuẫn.
:::

::: solution exr:hgr-adapted-necessary
1. Nếu $A v = \mu v$ với $v \ne 0$ phức, hãy áp dụng chuẩn cho phần thực và phần ảo của $A^k v = \mu^k v$: chúng bị chặn bởi $\lambda^k$ nhân một hằng số, nên $|\mu|^k \le C \lambda^k$ với mọi $k$, và $|\mu| \le \lambda$.
2. Với $A = \begin{pmatrix} \rho & 1 \\ 0 & \rho \end{pmatrix}$ và $0 < \rho < 1$, $A^k = \rho^k I + k \rho^{k-1} N$. Một chuẩn với $\lVert A x \rVert \le \rho \lVert x \rVert$ sẽ cho $\lVert A^k \rVert \le \rho^k$, trong khi $\lVert A^k e_2 \rVert \ge c k \rho^{k-1}$ với một hằng số $c > 0$ theo sự tương đương của các chuẩn. Vậy không thể lấy $\lambda = \rho$.
3. Nếu $A = P D P^{-1}$ với $D$ chéo trên $\mathbb{C}$, thì $\lVert x \rVert = \max_i |(P^{-1} x)_i|$ hạn chế trên các vectơ thực cho $\lVert A x \rVert \le \rho \lVert x \rVert$ với $\rho$ là bán kính phổ. Làm điều này riêng trên $E^s$ và trên $E^u$ ta được $\lambda = \max(\rho_s, \rho_u)$.
:::

::: solution exr:hgr-continuous-dependence
Với $F = 0$, ánh xạ $f$ chính là $A$, và toán tử của @eq:hgr-operator là $T_G(u)_s = A u_s \circ A^{-1} + G(I + u)_s \circ A^{-1}$ và $T_G(u)_u = A^{-1}(u_u \circ A - G(I + u)_u)$. Nó là một ánh xạ co với hằng số $\kappa = \lambda + \delta$, vì $\lambda(1 + \delta) \le \lambda + \delta$. Với $u$ cố định, $\lVert T_G(u) - T_{G'}(u) \rVert_\infty \le \lVert G - G' \rVert_\infty$. Khi đó
$$ \lVert u_G - u_{G'} \rVert_\infty = \lVert T_G(u_G) - T_{G'}(u_{G'}) \rVert_\infty \le \kappa \lVert u_G - u_{G'} \rVert_\infty + \lVert G - G' \rVert_\infty , $$
điều này cho chặn với $C = 1/(1 - \lambda - \delta)$.
:::

::: solution exr:hgr-resonant-family
1. Chứng minh của @prop:hgr-no-c2 vẫn đúng khi thay $2$ và $4$ bằng $\lambda$ và $\lambda^2$. Bậc một cho $L = \operatorname{diag}(a, d)$, vì $\lambda \ne \lambda^2$. Ở bậc hai, hệ số của $x^2$ trong thành phần thứ hai là $d + \lambda^2 \alpha$ ở vế trái và $\lambda^2 \alpha$ ở vế phải, nên $d = 0$.
2. Điều kiện là $g(\lambda x) = \lambda^2 g(x) - x^2$ với $g(x) = c x^2 \log|x|$. Vì $g(\lambda x) = \lambda^2 g(x) + c \lambda^2 \log \lambda \, x^2$, ta cần $c = -1/(\lambda^2 \log \lambda)$. Như trong @prop:hgr-no-c2, $g$ thuộc lớp $C^1$.
3. Với $h(x, y) = (x, y + c x^2)$, điều kiện là $1 + c \lambda^2 = \mu c$, có nghiệm $c = 1/(\mu - \lambda^2)$.
:::

::: solution exr:hgr-koenigs-repelling
Vì $f'(0) \ne 0$, định lý hàm ngược cho một nghịch đảo $C^2$ là $g$ gần $0$, với $g(0) = 0$ và $g'(0) = 1/\lambda$, và $0 < |1/\lambda| < 1$. Theo @thm:hgr-koenigs áp dụng cho $g$, $\varphi(x) = \lim (1/\lambda)^{-n} g^n(x) = \lim \lambda^n g^n(x)$ là một vi phôi $C^1$ với $\varphi \circ g = \varphi / \lambda$. Thay $x$ bằng $f(x)$ ta được $\varphi(x) = \varphi(f(x))/\lambda$. Với $f(x) = 2x + x^2 = (1 + x)^2 - 1$, hàm $\varphi(x) = \log(1 + x)$ thỏa $\varphi(f(x)) = 2 \log(1 + x)$, và tới bậc hai $\varphi(x) = x - \frac12 x^2$. Theo tính duy nhất, nó là hàm Koenigs.
:::

::: solution exr:hgr-compute-grid
1. Với gói `linearize`, `Saddle{Ls: 0.5, Lu: 3, F: ...}` và `Residual` trên lưới cho các sai số lớn nhất $5 \times 10^{-5}$ với $n = 5$, $9 \times 10^{-8}$ với $n = 10$ và khoảng $10^{-15}$ với $n = 15$; thêm số hạng không thay đổi gì.
2. Các số hạng của chuỗi là $F(f^k(z)) / \lambda_u^{k+1}$ và $\lambda_s^{k-1} F(f^{-k}(z))$, và $F$ triệt tiêu bên ngoài đĩa bán kính $2$. Với một điểm không nằm trên các đường cong ổn định và không ổn định của $0$, quỹ đạo thuận và quỹ đạo nghịch cuối cùng ra khỏi đĩa vĩnh viễn, và cả hai tổng đều hữu hạn. Các điểm lưới khác $0$ đều thuộc loại này, và $15$ số hạng phủ hết chúng, như các sai số cho thấy. Gần hai đường cong, các quỹ đạo ở lại lâu hơn, và ở đó thừa số $|F(w)| \le 0.2 \lVert w \rVert^2$ vẫn làm các số hạng nhỏ hơn hai tốc độ.
3. Các thương sai phân cho các hằng số Lipschitz $0.58$ với $0.2$ và $5.8$ với $2$. Hằng số thứ nhất đã lớn hơn $\frac12$, và phương pháp vẫn hoạt động, vì giả thiết của @lem:hgr-unique là đủ nhưng không cần. Với $2$ thì nó thất bại: `Inverse` không hội tụ tại khoảng $190$ trong $441$ điểm lưới, và sai số lớn nhất của $h(f(z)) = A h(z)$ khoảng $3$.
:::

::: solution exr:hgr-lean
Định thức của một ma trận $2 \times 2$ cho bởi `!![a, b; c, d]` là $ad - bc$ (`Matrix.det_fin_two_of`), và vết của nó là $a + d$ (`Matrix.trace_fin_two_of`). Với $A$, chúng bằng $2 \cdot \frac12 - 0 = 1$ và $2 + \frac12 = \frac52$, và `norm_num` đóng cả hai mục tiêu. Đa thức đặc trưng là $\mu^2 - \frac52 \mu + 1 = (\mu - 2)(\mu - \frac12)$. Định nghĩa này là `noncomputable`, vì phép chia số thực là như vậy. Tệp đã được kiểm tra với Mathlib.

```lean
import Mathlib

/-- The diagonal matrix with the entries 2 and 1/2. -/
noncomputable def hgrA : Matrix (Fin 2) (Fin 2) ℝ := !![2, 0; 0, 1 / 2]

theorem hgrA_det : hgrA.det = 1 := by
  rw [hgrA, Matrix.det_fin_two_of]
  norm_num

theorem hgrA_trace : hgrA.trace = 5 / 2 := by
  rw [hgrA, Matrix.trace_fin_two_of]
  norm_num

/-- The characteristic polynomial μ² - (5/2) μ + 1 vanishes at 2 and at 1/2. -/
theorem hgrA_roots :
    (2 : ℝ) ^ 2 - 5 / 2 * 2 + 1 = 0 ∧ (1 / 2 : ℝ) ^ 2 - 5 / 2 * (1 / 2) + 1 = 0 := by
  norm_num
```
:::

::: solution exr:hgr-hartman
1. Bổ đề của Hartman nói về một ánh xạ có dạng $x \mapsto Ax + F(x)$ với $A$ hyperbolic và $F$ nhỏ, có hằng số Lipschitz nhỏ trên toàn $\mathbb{R}^n$, đúng bối cảnh mà @prop:hgr-cutoff tạo ra. Nó khẳng định có một phép đồng phôi dạng $I + u$ với $u$ bị chặn liên hợp ánh xạ đó với $A$, như @lem:hgr-unique.
2. Cả hai lập luận tách $u$ thành phần ổn định và phần không ổn định và giải cho mỗi phần dọc theo các quỹ đạo thuận hoặc nghịch. Trong @lem:hgr-unique, hằng số Lipschitz nhỏ làm toán tử thành một ánh xạ co và làm $f$ khả nghịch. Bạn đọc nên kiểm tra nó tham gia vào các ước lượng của Hartman ở đâu.
3. Việc chuyển từ ánh xạ sang dòng trong chương này dựa trên tính duy nhất, như trong @thm:hgr-flows; hãy so sánh với cách Hartman nhận được một phép liên hợp giao hoán với toàn bộ dòng.
:::

::: solution exr:hgr-grobman
1. Grobman xét một hệ ôtônôm $\mathbf{x}' = B\mathbf{x} + \mathbf{g}(\mathbf{x})$ có phần tuyến tính không có trị riêng nào với phần thực bằng không. Ông khẳng định rằng gần điểm cân bằng, một phép đồng phôi đưa các nghiệm của nó thành các nghiệm của hệ tuyến tính.
2. Các giả thiết này nói rằng $\mathbf{0}$ là một điểm cân bằng hyperbolic, nên @thm:hgr-flows cho phép đồng phôi.
3. Phương trình $x' = x - x^3$ có điểm cân bằng hyperbolic $0$, với phần tuyến tính $x' = x$. Nó có thêm hai điểm cân bằng $\pm 1$, trong khi $x' = x$ chỉ có một, và một phép liên hợp các dòng trên toàn $\mathbb{R}$ đưa điểm cân bằng thành điểm cân bằng. Vậy hai dòng không liên hợp trên $\mathbb{R}$.
:::
