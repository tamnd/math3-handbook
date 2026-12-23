---
title: "Định lý luân phiên Weyl"
source: content/N12-spectral-theory/02-self-adjointness/08-sadj-weyl.md
source_hash: "b09ed2f7"
translator: agent
reviewed_by: ""
---

Với $-i \frac{d}{dx}$, các chỉ số khuyết được đọc ra từ $e^{\pm x}$. Với $\tau = -\frac{d^2}{dx^2} + q$ trên nửa đường thẳng, các nghiệm của $\tau u = \pm i u$ hiếm khi biết được dưới dạng đóng. Năm 1910, trước khi có lý thuyết trừu tượng, Weyl tìm ra một cách quyết định xem chúng có bình phương khả tích không mà không cần giải phương trình.

Trong suốt mục này, $q$ là thực và liên tục trên $[0, \infty)$, và $\tau u = -u'' + q u$. Với mọi $z \in \mathbb{C}$ và mọi điểm $x_0 \ge 0$, phương trình $\tau u = z u$ là hệ tuyến tính $(u, u')' = (u', (q - z) u)$. Theo định lý Picard-Lindelöf (@thm:cmap-picard-lindelof), áp dụng trên mỗi khoảng $[0, b]$, nó có một nghiệm duy nhất trên $[0, \infty)$ với $u(x_0)$ và $u'(x_0)$ cho trước. Các nghiệm lập thành một không gian có số chiều $2$. Với hai nghiệm $u, v$ của cùng một phương trình, định thức Wronski $W(u, v) = u v' - u' v$ là hằng số, vì $W' = u v'' - u'' v = 0$.

## Đồng nhất thức Green

Với các hàm $v, w$ thuộc lớp $C^2$ trên $[a, b]$, đặt $[v, w] = \bar v w' - \bar v' w$. Hai lần tích phân từng phần cho đồng nhất thức Green
$$ \int_a^b \big( \bar v \, \tau w - \overline{\tau v} \, w \big) \, dx = [v, w](a) - [v, w](b) . $$ {#eq:sadj-green}
Sai khác một dấu, đây là @eq:sadj-boundary-form-interval với một thế; số hạng $q$ triệt tiêu vì $q$ là thực.

::: definition def:sadj-limit-point (Điểm giới hạn và đường tròn giới hạn)
Biểu thức $\tau$ ở **trường hợp đường tròn giới hạn** tại $\infty$ nếu với một $z \in \mathbb{C}$ nào đó, mọi nghiệm của $\tau u = z u$ nằm trong $L^2(0, \infty)$. Nếu không, nó ở **trường hợp điểm giới hạn** tại $\infty$.
:::

Vì các nghiệm liên tục trên $[0, \infty)$, chỉ dáng điệu của chúng gần $\infty$ là đáng kể. Định nghĩa trông như phụ thuộc vào $z$. Định lý Weyl nói rằng không phải vậy.

::: theorem thm:sadj-weyl-alternative (Định lý luân phiên Weyl)
1. Nếu mọi nghiệm của $\tau u = z_0 u$ nằm trong $L^2(0, \infty)$ với một $z_0 \in \mathbb{C}$, thì mọi nghiệm của $\tau u = z u$ nằm trong $L^2(0, \infty)$ với mọi $z \in \mathbb{C}$.
2. Với $\operatorname{Im} z \ne 0$, phương trình $\tau u = z u$ có một nghiệm $u \ne 0$ trong $L^2(0, \infty)$. Trong trường hợp điểm giới hạn, nó là duy nhất sai khác một nhân tử.
:::

::: proof
Phần 1. Cho $u_1, u_2$ là các nghiệm của $\tau u = z_0 u$ với $W(u_1, u_2) = 1$, cả hai nằm trong $L^2(0, \infty)$, và cho $u$ là nghiệm của $\tau u = z u$. Khi đó $-u'' + (q - z_0) u = (z - z_0) u$, và biến thiên hằng số cho, với $c \ge 0$, các hằng số $c_1, c_2$ với
$$ u(x) = c_1 u_1(x) + c_2 u_2(x) - (z - z_0) \int_c^x G(x, t) \, u(t) \, dt , \qquad G(x, t) = u_1(t) u_2(x) - u_1(x) u_2(t) . $$
(Lấy đạo hàm hai lần để kiểm tra; cận trên của tích phân đóng góp $W(u_1, u_2) = 1$ nhân với nhân tử $-(z - z_0) u(x)$.) Đặt $M_c = \max(\lVert u_1 \rVert_{L^2(c, \infty)}, \lVert u_2 \rVert_{L^2(c, \infty)})$, và đặt $N(x) = \lVert u \rVert_{L^2(c, x)}$, tăng theo $x$. Theo bất đẳng thức Cauchy-Schwarz, $\big| \int_c^s G(s, t) u(t) \, dt \big| \le \big( |u_1(s)| + |u_2(s)| \big) M_c N(x)$ với $c \le s \le x$. Lấy chuẩn $L^2(c, x)$ theo $s$, $N(x) \le (|c_1| + |c_2|) M_c + 2 |z - z_0| M_c^2 N(x)$. Vì $M_c \to 0$ khi $c \to \infty$, ta có thể chọn $c$ với $2 |z - z_0| M_c^2 \le \frac{1}{2}$. Khi đó $N(x) \le 2 (|c_1| + |c_2|) M_c$ với mọi $x \ge c$, nên $u \in L^2(c, \infty)$, và $u$ liên tục trên $[0, c]$.

Phần 2 được chứng minh dưới đây bằng các đường tròn Weyl. Tính duy nhất: nếu hai nghiệm độc lập nằm trong $L^2$, thì mọi nghiệm cũng vậy, và $\tau$ sẽ ở trường hợp đường tròn giới hạn.
:::

## Các đường tròn Weyl

Cố định $z = x + i y$ với $y > 0$ và một góc $\alpha \in [0, \pi)$. Cho $\theta$ và $\varphi$ là các nghiệm của $\tau u = z u$ với $\theta(0) = \cos\alpha$, $\theta'(0) = -\sin\alpha$, $\varphi(0) = \sin\alpha$ và $\varphi'(0) = \cos\alpha$. Khi đó $W(\theta, \varphi) = 1$, và $\varphi$ thỏa điều kiện $\cos\alpha \, u(0) - \sin\alpha \, u'(0) = 0$. Với $m \in \mathbb{C}$, đặt $\psi_m = \theta + m \varphi$. Áp dụng @eq:sadj-green trên $[0, b]$ với $v = w = \psi_m$. Vế trái là $(z - \bar z) \int_0^b |\psi_m|^2 = 2 i y \int_0^b |\psi_m|^2$, và $[\psi, \psi] = 2 i \operatorname{Im}(\bar \psi \psi')$. Tại $0$, $\operatorname{Im}(\bar \psi_m(0) \psi_m'(0)) = \operatorname{Im}\big( (\cos\alpha + \bar m \sin\alpha)(-\sin\alpha + m \cos\alpha) \big) = \operatorname{Im} m$. Vậy
$$ y \int_0^b |\psi_m|^2 \, dx = \operatorname{Im} m - \operatorname{Im}\big( \overline{\psi_m(b)} \, \psi_m'(b) \big) . $$ {#eq:sadj-weyl-identity}

::: lemma lem:sadj-weyl-circles (Các đường tròn Weyl)
Với $b > 0$, tập
$$ D_b = \Big\{ m \in \mathbb{C} : y \int_0^b |\psi_m|^2 \, dx \le \operatorname{Im} m \Big\} = \big\{ m : \operatorname{Im}\big( \overline{\psi_m(b)} \, \psi_m'(b) \big) \ge 0 \big\} $$
là một đĩa đóng trong nửa mặt phẳng trên với bán kính $r_b = \big( 2 y \int_0^b |\varphi|^2 \big)^{-1}$. Nếu $b < b'$, thì $D_{b'} \subset D_b$.
:::

::: proof
Hai cách mô tả trùng nhau theo @eq:sadj-weyl-identity. Đặt $Q(m) = \operatorname{Im}(\overline{\psi_m(b)} \psi_m'(b)) = \frac{1}{2i} [\psi_m, \psi_m](b)$. Khai triển, và dùng $[\varphi, \theta] = -\overline{[\theta, \varphi]}$,
$$ Q(m) = a |m|^2 + 2 \operatorname{Re}(e \, m) + d , \qquad a = \tfrac{1}{2i} [\varphi, \varphi](b) , \quad e = \tfrac{1}{2i} [\theta, \varphi](b) , \quad d = \tfrac{1}{2i} [\theta, \theta](b) , $$
với $a$ và $d$ thực. Theo @eq:sadj-weyl-identity cho chính $\varphi$ (ở đó số hạng tại $0$ là $\operatorname{Im}(\sin\alpha \cos\alpha) = 0$), $a = -y P$ với $P = \int_0^b |\varphi|^2 > 0$. Vậy $Q(m) \ge 0$ có nghĩa là $\big| m - \frac{\bar e}{y P} \big|^2 \le \frac{|e|^2 - a d}{a^2}$. Để tính vế phải, cho $M$ là ma trận với các cột $(\theta(b), \theta'(b))$ và $(\varphi(b), \varphi'(b))$, và $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Khi đó $[v, w](b) = \bar V^{\mathsf T} J W$ với các cột $V, W$ của $v, w$, nên ma trận $M^* J M$ có các phần tử $[\theta, \theta]$, $[\theta, \varphi]$, $[\varphi, \theta]$ và $[\varphi, \varphi]$. Định thức của nó là $[\theta, \theta][\varphi, \varphi] + |[\theta, \varphi]|^2 = |\det M|^2 \det J = |W(\theta, \varphi)|^2 = 1$. Vì $[\theta, \theta][\varphi, \varphi] = (2i)^2 a d = -4 a d$ và $|[\theta, \varphi]|^2 = 4 |e|^2$, điều này cho $|e|^2 - a d = \frac{1}{4}$, nên $D_b$ là đĩa với tâm $\frac{\bar e}{y P}$ và bán kính $\frac{1}{2 |a|} = \frac{1}{2 y P}$. Với $m \in D_b$, $\operatorname{Im} m \ge y \int_0^b |\psi_m|^2 > 0$, vì $\psi_m \ne 0$. Tích phân trong cách mô tả thứ nhất của $D_b$ tăng theo $b$, nên các đĩa lồng nhau.
:::

Bây giờ ta hoàn thành chứng minh của @thm:sadj-weyl-alternative. Các đĩa $D_b$ compact và lồng nhau, nên giao $D_\infty$ của chúng không rỗng. Nó là một điểm nếu $r_b \to 0$ và là một đĩa có bán kính $r_\infty > 0$ nếu không; vì thế mà có các tên gọi. Với $m \in D_\infty$, $y \int_0^b |\psi_m|^2 \le \operatorname{Im} m$ với mọi $b$, nên $\psi_m$ là một nghiệm khác không trong $L^2(0, \infty)$. Với $\operatorname{Im} z < 0$, lấy liên hợp phức: $\bar u$ là nghiệm của $\tau \bar u = \bar z \bar u$, vì $q$ là thực. Hơn nữa, $r_\infty > 0$ khi và chỉ khi $\varphi \in L^2(0, \infty)$. Trong trường hợp đó, $\varphi$ và $\psi_m$ là hai nghiệm độc lập bình phương khả tích, và $\tau$ ở trường hợp đường tròn giới hạn. Trong trường hợp điểm giới hạn, $r_\infty = 0$ và $\varphi \notin L^2(0, \infty)$.

::: algorithm alg:sadj-weyl-circle (Đường tròn Weyl tại $b$)
1. đầu vào: thế $q$, một số $z$ với $y = \operatorname{Im} z > 0$, góc $\alpha$, điểm $b$ và số $N$ các bước
2. cho $s = b / N$, và tại $x = 0$ cho $(\theta, \theta', \varphi, \varphi', P) = (\cos\alpha, -\sin\alpha, \sin\alpha, \cos\alpha, 0)$
3. với $j = 0, \dots, N - 1$, đưa hệ $\theta'' = (q - z) \theta$, $\varphi'' = (q - z) \varphi$, $P' = |\varphi|^2$ từ $js$ tới $(j + 1)s$ bằng một bước của phương pháp Runge-Kutta cổ điển
4. cho $e = \frac{1}{2i} \big( \bar\theta \varphi' - \bar\theta' \varphi \big)$ tại $b$
5. trả về tâm $\frac{\bar e}{y P}$ và bán kính $\frac{1}{2 y P}$
:::

Hàm Go `WeylCircle` thực hiện thuật toán này. Với $z = i$, $\alpha = 0$ và $N = 4000 b$, bán kính tại $b = 2, 3, 6$ là $0.1741$, $0.0396$, $0.0006$ với $q = 0$ và $0.3761$, $0.3010$, $0.2437$ với $q = -x^4$.

Với $q = 0$, các đường tròn co về $m = -\omega$, vì nghiệm $e^{-\omega x}$ trong $L^2$, với $\omega = \frac{1 - i}{\sqrt 2}$, là $\theta - \omega \varphi$. Với $q = -x^4$, bán kính dần tới một giới hạn dương gần $0.2$ (@fig:sadj-weyl-circles).

::: figure fig:sadj-weyl-circles {fig=n12-sadj-weyl-circles width=0.95}
Các đường tròn Weyl $\partial D_b$ với $z = i$ và điều kiện $u(0) = 0$. Trái: $q = 0$ và $b = 1.5, 2, 3$; các đường tròn co về điểm $\frac{-1 + i}{\sqrt 2}$, trường hợp điểm giới hạn. Phải: $q = -x^4$ và $b = 1.5, 2, 3, 6$; các đường tròn co về một đường tròn có bán kính dương, trường hợp đường tròn giới hạn.
:::

## Tính tự liên hợp trên nửa đường thẳng

Với $\alpha \in [0, \pi)$, cho $H_\alpha = \tau$ trên các $u \in C^2[0, \infty)$ triệt tiêu bên ngoài một tập bị chặn và thỏa $\cos\alpha \, u(0) - \sin\alpha \, u'(0) = 0$. Với hai hàm như vậy, $[v, u](0) = 0$, vì $(u(0), u'(0))$ và $(v(0), v'(0))$ đều là bội của vectơ thực $(\sin\alpha, \cos\alpha)$. Vậy @eq:sadj-green trên một khoảng lớn cho thấy $H_\alpha$ đối xứng.

::: corollary cor:sadj-weyl-self-adjoint (Tiêu chuẩn điểm giới hạn của Weyl)
$H_\alpha$ là tự liên hợp cốt yếu khi và chỉ khi $\tau$ ở trường hợp điểm giới hạn tại $\infty$. Trong trường hợp đường tròn giới hạn, $H_\alpha$ có các chỉ số khuyết $(1, 1)$, và các mở rộng tự liên hợp của nó lập thành một đường tròn, như các động lượng trên $(0, 1)$.
:::

::: proof
Cho $v \in D(H_\alpha^*)$ với $H_\alpha^* v = \pm i v$. Trên một khoảng bị chặn $(a, b) \subset (0, \infty)$, $H_\alpha$ chứa $\tau$ trên $C_c^\infty(a, b)$, có toán tử liên hợp là $\tau$ trên $H^2(a, b)$ theo @lem:sadj-weak-derivative với $m = 2$, như trong @ex:sadj-momentum-adjoint, và @prop:sadj-sum-product. Vậy $v \in H^2(a, b)$, và $v'' = (q \mp i) v$ liên tục: $v$ là một nghiệm cổ điển của $\tau v = \pm i v$ trên $[0, \infty)$. Với $u \in D(H_\alpha)$, @eq:sadj-green cho $0 = \langle v, \tau u \rangle - \langle \tau v, u \rangle = [v, u](0) = \overline{v(0)} u'(0) - \overline{v'(0)} u(0)$. Với một $u$ có $(u(0), u'(0)) = (\sin\alpha, \cos\alpha)$, điều này nói rằng $v$ thỏa điều kiện tại $0$. Vậy $v$ là một bội của $\varphi(\cdot, \pm i)$, nghiệm với $\varphi(0) = \sin\alpha$ và $\varphi'(0) = \cos\alpha$.

Đảo lại, nếu $\varphi(\cdot, \pm i) \in L^2(0, \infty)$, cùng đồng nhất thức đó cho thấy nó nằm trong $\ker(H_\alpha^* \mp i)$. Do đó $n_\pm = 1$ nếu $\varphi(\cdot, \pm i) \in L^2(0, \infty)$ và $n_\pm = 0$ nếu không. Vì $\varphi(\cdot, -i) = \overline{\varphi(\cdot, i)}$, $n_+ = n_-$. Theo phần cuối của chứng minh của @thm:sadj-weyl-alternative, $\varphi(\cdot, i) \in L^2$ đúng trong trường hợp đường tròn giới hạn. @cor:sadj-essential-criterion kết thúc chứng minh. Trong trường hợp đường tròn giới hạn, các ánh xạ unita từ $K_+$ lên $K_-$ lập thành một đường tròn, và các mở rộng cũng vậy theo @thm:sadj-extensions.
:::

Trong trường hợp đường tròn giới hạn, một hạt có thể tới vô cùng, và nó cần một quy tắc để quay lại. Một thế bị chặn dưới không bao giờ để điều này xảy ra.

::: proposition prop:sadj-bounded-below (Thế bị chặn dưới)
Nếu $q \ge -C$ trên $[0, \infty)$ với một hằng số $C$, thì $\tau$ ở trường hợp điểm giới hạn tại $\infty$.
:::

Chứng minh là @exr:sadj-bounded-below. Với $q = 0$, $-\frac{d^2}{dx^2}$ trên các hàm $C^2$ có giá compact và một điều kiện tại $0$ là tự liên hợp cốt yếu.

## Một hạt thoát ra xa

::: example ex:sadj-quartic (Thế $-x^4$)
Cho $q(x) = -x^4$. Ta chỉ ra rằng mọi nghiệm thực của $u'' = -x^4 u$, tức là phương trình $\tau u = 0$, là $O(1/x)$, nên mọi nghiệm nằm trong $L^2(0, \infty)$ và $\tau$ ở trường hợp đường tròn giới hạn. Đặt
$$ H = \frac{u'^2}{x^2} + x^2 u^2 + \frac{2 u u'}{x^3} = \Big( \frac{u'}{x} + \frac{u}{x^2} \Big)^2 + u^2 \Big( x^2 - \frac{1}{x^4} \Big) \qquad (x \ge 1) . $$
Lấy đạo hàm và dùng $u'' = -x^4 u$, mọi số hạng triệt tiêu trừ $H' = -\frac{6 u u'}{x^4}$. Với $x \ge 2$, dạng thứ hai cho $u^2 \le \frac{2H}{x^2}$. Dạng thứ nhất cho $\big| \frac{u'}{x} + \frac{u}{x^2} \big| \le \sqrt{H}$, nên $\frac{|u'|}{x} \le \sqrt{H} + \frac{|u|}{x^2} \le 2 \sqrt{H}$. Do đó $|H'| \le \frac{12 \sqrt 2 \, H}{x^4} \le \frac{17 H}{x^4}$. Theo lập luận Gronwall, $H(x) \le H(2) e^{17 / 24}$ với $x \ge 2$, nên $u^2 \le \frac{2H}{x^2}$ khả tích. Phần thực và phần ảo của một nghiệm phức là các nghiệm thực.
:::

Theo cơ học cổ điển, một hạt có năng lượng $E \ge 0$ với hàm Hamilton $p^2 + q(x)$ chuyển động theo $x' = 2 \sqrt{E + x^4}$, nên từ $x = 1$ nó tới $\infty$ trong một thời gian không quá $\int_1^\infty \frac{dx}{2 x^2} = \frac{1}{2}$ (@fig:sadj-escape). Một điều kiện biên tại $\infty$ nói hạt lượng tử quay lại như thế nào.

::: figure fig:sadj-escape {fig=n12-sadj-escape width=0.85}
Chuyển động cổ điển với năng lượng $0$ từ $x = 1$. Trong thế $-x^4$, hạt chuyển động theo $x(t) = \frac{1}{1 - 2t}$ và tới vô cùng tại $t = \frac{1}{2}$ (đứt nét). Trong thế $-x^2$, nó chuyển động theo $x(t) = e^{2t}$ và ở một vị trí hữu hạn tại mọi thời điểm.
:::

## Thế nghịch đảo bình phương

Cho $q$ liên tục trên $(0, \infty)$, có thể không bị chặn gần $0$. Khi đó $\tau$ ở trường hợp đường tròn giới hạn tại $0$ nếu mọi nghiệm của $\tau u = z u$ nằm trong $L^2(0, 1)$, và @thm:sadj-weyl-alternative đúng tại $0$: chứng minh của phần 1 chạy với $c \to 0$ thay cho $c \to \infty$.

::: proposition prop:sadj-inverse-square (Thế nghịch đảo bình phương)
Cho $q(x) = \frac{c}{x^2}$ trên $(0, \infty)$ với $c$ thực. Khi đó $\tau$ ở trường hợp điểm giới hạn tại $0$ khi và chỉ khi $c \ge \frac{3}{4}$.
:::

Chứng minh là @exr:sadj-inverse-square. Phương trình $\tau u = 0$ có các nghiệm $x^a$ với $a(a - 1) = c$, tức là
$$ a_\pm = \frac{1}{2} \pm \sqrt{\frac{1}{4} + c} , $$ {#eq:sadj-inverse-square-exponents}
và $x^a \in L^2(0, 1)$ đúng khi $a > -\frac{1}{2}$. Số mũ $a_+ \ge \frac{1}{2}$ luôn tốt, và $a_- > -\frac{1}{2}$ có nghĩa là $c < \frac{3}{4}$ (@fig:sadj-inverse-square).

::: figure fig:sadj-inverse-square {fig=n12-sadj-inverse-square width=0.85}
Các số mũ $a_\pm = \frac{1}{2} \pm \sqrt{\frac{1}{4} + c}$ của các nghiệm $x^a$ của $-u'' + \frac{c}{x^2} u = 0$, vẽ theo $c \ge -\frac{1}{4}$. Nghiệm $x^a$ bình phương khả tích gần $0$ ở phía trên đường đứt nét $a = -\frac{1}{2}$ (tô đậm). Nhánh dưới rời vùng tô đậm tại $c = \frac{3}{4}$; các chấm đánh dấu $c = 0$, $\frac{3}{4}$ và $2$.
:::

::: check chk:sadj-weyl
1. Kiểm tra @eq:sadj-weyl-identity với $q = 0$, $z = i$, $\alpha = 0$ và $m = \frac{-1 + i}{\sqrt 2}$ bằng cách cho $b \to \infty$.
2. Tìm các số mũ $a_\pm$ với $c = -\frac{3}{16}$, và quyết định trường hợp tại $0$.
:::
