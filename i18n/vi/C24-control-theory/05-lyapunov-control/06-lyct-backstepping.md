---
title: Phương pháp cuốn chiếu, giảm chấn và việc đưa con lắc lên
source: content/C24-control-theory/05-lyapunov-control/06-lyct-backstepping.md
source_hash: "bd9f7f4f"
translator: agent
reviewed_by: ""
---

Lấy $x' = x^2 + \xi$, $\xi' = u$ trên $\mathbb{R}^2$. Nếu $\xi$ là điều khiển, thì cách chọn $\xi = -x^2 - x$ sẽ cho $x' = -x$. Nhưng $\xi$ là một trạng thái, và điều khiển chỉ tác động lên tốc độ thay đổi của nó. Vậy ta coi $\xi$ là một điều khiển trong một bước, rồi ta lái sai số $\xi - (-x^2 - x)$ về $0$. Mục này biến ý tưởng đó thành một định lý. Sau đó nó xét các luật điều khiển chỉ thêm ma sát, và nó chứng minh rằng luật điều khiển năng lượng của Mục 5.1 đưa thanh lên.

## Phương pháp cuốn chiếu

::: theorem thm:lyct-backstepping (Phương pháp cuốn chiếu) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f, g \colon \mathbb{R}^n \to \mathbb{R}^n$ thuộc lớp $C^1$ với $f(0) = 0$, và xét
$$ x' = f(x) + g(x) \xi , \qquad \xi' = u , \qquad (x, \xi) \in \mathbb{R}^n \times \mathbb{R} , \ u \in \mathbb{R} . $$ {#eq:lyct-strict}
Cho $\alpha \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ với $\alpha(0) = 0$. Cho $V \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ và không bị chặn theo bán kính, với $V(0) = 0$, $V(x) > 0$ khi $x \ne 0$ và
$$ \nabla V(x) \cdot \big( f(x) + g(x) \alpha(x) \big) < 0 \qquad (x \ne 0) . $$ {#eq:lyct-virtual}
Cho $c > 0$. Khi đó luật điều khiển
$$ u = \nabla \alpha(x) \cdot \big( f(x) + g(x) \xi \big) - \nabla V(x) \cdot g(x) - c \big( \xi - \alpha(x) \big) $$ {#eq:lyct-backstep-law}
thuộc lớp $C^1$ trên $\mathbb{R}^{n+1}$, và gốc tọa độ ổn định tiệm cận toàn cục đối với vòng kín. Hàm $W(x, \xi) = V(x) + \frac12 (\xi - \alpha(x))^2$ có
$$ \dot W = \nabla V(x) \cdot \big( f(x) + g(x) \alpha(x) \big) - c \big( \xi - \alpha(x) \big)^2 . $$ {#eq:lyct-backstep-decrease}
:::

::: proof
Các hàm $\nabla \alpha$ và $\nabla V$ thuộc lớp $C^1$, và $f$ và $g$ thuộc lớp $C^1$. Vậy luật điều khiển thuộc lớp $C^1$, và trường vòng kín thuộc lớp $C^1$, do đó Lipschitz địa phương. Đặt $z = \xi - \alpha(x)$. Dọc theo một nghiệm của vòng kín,
$$ x' = f + g \alpha + g z , \qquad z' = u - \nabla \alpha \cdot x' = u - \nabla \alpha \cdot (f + g \xi) = -\nabla V \cdot g - c z . $$
Hàm $W$ thuộc lớp $C^2$, và theo quy tắc dây chuyền
$$ \dot W = \nabla V \cdot (f + g \alpha) + (\nabla V \cdot g) z + z (-\nabla V \cdot g - c z) = \nabla V \cdot (f + g \alpha) - c z^2 . $$
Đây là @eq:lyct-backstep-decrease. Ta kiểm tra các giả thiết của phần 1 của @thm:lyct-global cho $W$.

- $W(0, 0) = V(0) + \frac12 \alpha(0)^2 = 0$. Nếu $W(x, \xi) = 0$, thì $V(x) = 0$ và $\xi = \alpha(x)$, nên $x = 0$ và $\xi = \alpha(0) = 0$. Vậy $W > 0$ ngoài gốc tọa độ.
- $W$ không bị chặn theo bán kính. Giả sử không phải vậy. Khi đó có một số $C$ và các điểm $(x_j, \xi_j)$ với $|(x_j, \xi_j)| \to \infty$ và $W(x_j, \xi_j) \le C$. Vì $V(x_j) \le C$ và $V$ không bị chặn theo bán kính, các $x_j$ nằm trong một tập bị chặn. Vậy các số $\alpha(x_j)$ bị chặn, và $(\xi_j - \alpha(x_j))^2 \le 2C$. Vậy các $\xi_j$ cũng bị chặn, mâu thuẫn.
- $\dot W < 0$ ngoài gốc tọa độ. Nếu $x \ne 0$, số hạng thứ nhất của @eq:lyct-backstep-decrease âm và số hạng thứ hai $\le 0$. Nếu $x = 0$ và $\xi \ne 0$, số hạng thứ nhất bằng $0$ và số hạng thứ hai bằng $-c \xi^2 < 0$, vì $\alpha(0) = 0$.

Vậy gốc tọa độ ổn định tiệm cận toàn cục.
:::

Luật điều khiển $\alpha$ cho điều khiển ảo $\xi$ được chuyển ngược lại qua một bộ tích phân, và điều này cho tên gọi **phương pháp cuốn chiếu**. Hàm mới $W$ là một [[control-lyapunov-function|hàm Lyapunov điều khiển]] cho @eq:lyct-strict theo nghĩa của @def:lyct-clf. Ở đây $\partial W / \partial \xi = \xi - \alpha(x)$ đóng vai trò của $b$, và ở nơi nó bằng $0$, $\dot W = \nabla V \cdot (f + g \alpha) < 0$ với $x \ne 0$. Vậy công thức Sontag của Mục 5.5 cũng áp dụng được cho $W$. Nếu $f$, $g$, $\alpha$ và $V$ thuộc lớp $C^\infty$, thì luật điều khiển và $W$ thuộc lớp $C^\infty$, và cặp này có thể dùng làm $(\alpha, V)$ cho thêm một bộ tích phân nữa. Một chuỗi $x' = f(x) + g(x) \xi_1$, $\xi_1' = \xi_2$, ..., $\xi_r' = u$ được xử lý trong $r$ bước. Mỗi bước dùng thêm một đạo hàm của dữ liệu.

::: example ex:lyct-backstep (Một bình phương đẩy ra xa)
Lấy $x' = x^2 + \xi$, $\xi' = u$, nên $f(x) = x^2$ và $g(x) = 1$. Cho $V = \frac12 x^2$ và $\alpha(x) = -x^2 - x$. Khi đó
$$ \nabla V \cdot (f + g \alpha) = x (x^2 - x^2 - x) = -x^2 < 0 \qquad (x \ne 0) . $$
Với $\nabla \alpha = -2x - 1$ và $c = 1$, luật điều khiển @eq:lyct-backstep-law là
$$ u = -(2x + 1)(x^2 + \xi) - x - (\xi + x^2 + x) = -2x^3 - 2x^2 - 2x \xi - 2x - 2\xi . $$
Hàm $W = \frac12 x^2 + \frac12 (\xi + x^2 + x)^2$ có $\dot W = -x^2 - (\xi + x^2 + x)^2$. Phần tuyến tính của vòng kín là $x' = \xi$, $\xi' = -2x - 2\xi$, với các trị riêng $-1 \pm i$. Luật điều khiển giữ các số hạng $-2x^3$ và $-2x\xi$, những số hạng mà một thiết kế chỉ dùng phần tuyến tính sẽ bỏ đi.
:::

## Giảm chấn

Khi trường trôi không làm $V$ tăng, một luật điều khiển có thể thêm ma sát theo các hướng mà điều khiển tác động tới. Với @eq:lyct-affine và một hàm $V$ thuộc lớp $C^1$ ta dùng $a$ và $b$ của @eq:lyct-ab.

::: proposition prop:lyct-damping (Giảm chấn) {lean="none: chưa có kế hoạch gắn với Lean"}
Với @eq:lyct-affine, cho $V \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ và không bị chặn theo bán kính, với $V(0) = 0$, $V(x) > 0$ khi $x \ne 0$ và $a(x) = \nabla V(x) \cdot f(x) \le 0$ với mọi $x$. Giả sử $x \equiv 0$ là nghiệm duy nhất $x \colon \mathbb{R} \to \mathbb{R}^n$ của $x' = f(x)$ có $a(x(t)) = 0$ và $b(x(t)) = 0$ với mọi $t$. Khi đó luật điều khiển $u = -b(x)^{\mathsf T}$ thuộc lớp $C^1$, và gốc tọa độ ổn định tiệm cận toàn cục đối với vòng kín.
:::

::: proof
Hàm $b = \nabla V^{\mathsf T} G$ thuộc lớp $C^1$, vì $V$ thuộc lớp $C^2$ và $G$ thuộc lớp $C^1$. Vậy trường vòng kín $F = f - G b^{\mathsf T}$ thuộc lớp $C^1$, và $F(0) = 0$. Dọc theo trường này, $\dot V = a + b u = a - |b|^2 \le 0$. Ta dùng phần 2 của @thm:lyct-global. Cho $x \colon \mathbb{R} \to \mathbb{R}^n$ là nghiệm của $x' = F(x)$ với $\dot V(x(t)) = 0$ với mọi $t$. Khi đó $a(x(t)) = |b(x(t))|^2$, và $a \le 0$, nên $a(x(t)) = 0$ và $b(x(t)) = 0$. Điều khiển $u = -b(x(t))^{\mathsf T}$ bằng $0$, nên $x$ là nghiệm của $x' = f(x)$ trên $\mathbb{R}$, với $a = 0$ và $b = 0$ dọc theo nó. Theo giả thiết, $x \equiv 0$.
:::

Với bộ dao động $x_1' = x_2$, $x_2' = -x_1 + u$ và $V = \frac12 |x|^2$ ta được $a = 0$ và $b = x_2$, nên luật điều khiển là $u = -x_2$, một lực ma sát. Một nghiệm của bộ dao động tự do với $x_2 \equiv 0$ có $x_1 = x_2' = 0$. Vậy gốc tọa độ ổn định tiệm cận toàn cục.

Giả thiết về các nghiệm của $x' = f(x)$ có thể không đúng. Lấy hai bộ dao động trên $\mathbb{R}^4$, với điều khiển chỉ tác động lên bộ thứ hai:
$$ x_1' = x_2 , \quad x_2' = -x_1 , \quad x_3' = x_4 , \quad x_4' = -x_3 + u . $$
Với $V = \frac12 |x|^2$ ta có $a = 0$ và $b = x_4$. Nghiệm $(\cos t, -\sin t, 0, 0)$ của hệ tự do có $a = 0$ và $b = 0$ với mọi $t$, và nó cũng là một nghiệm của vòng kín với $u = -x_4$. Nó không dần tới $0$. Trong trường hợp này không luật điều khiển nào giúp được: bộ dao động thứ nhất không chịu tác động của điều khiển.

## Đưa con lắc lên

Ta trở lại thanh của Mục 5.1. Luật điều khiển @eq:lyct-swing-law trong @eq:lyct-pendulum cho vòng kín
$$ \theta'' = \sin \theta - k E \theta' \cos^2 \theta , \qquad E = \tfrac12 \theta'^2 + \cos \theta - 1 . $$ {#eq:lyct-swing-loop}
Với $\omega = \theta'$ đây là một hệ trên $\mathbb{R}^2$ có trường thuộc lớp $C^1$. Góc đếm cả số vòng: $\theta$ và $\theta + 2\pi$ cho cùng một vị trí của thanh.

::: theorem thm:lyct-swing-up (Đưa con lắc lên bằng năng lượng) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $k > 0$, và cho $\theta$ là nghiệm của @eq:lyct-swing-loop với một điểm xuất phát không phải là trạng thái đứng yên ở đáy: $(\theta(0), \theta'(0))$ không có dạng $(\pi + 2\pi j, 0)$ với một số nguyên $j$.

1. Nghiệm tồn tại với mọi $t \ge 0$. Năng lượng của nó thỏa $E' = -k E (\theta' \cos \theta)^2$. Với mọi $t$ số $E(t)$ cùng dấu với $E(0)$, hoặc bằng $0$ nếu $E(0) = 0$, và $|E|$ không tăng.
2. $E(t) \to 0$ khi $t \to \infty$.
3. Nghiệm tới gần trạng thái đứng yên ở đỉnh bao nhiêu tùy ý: có các thời điểm $t_i \to \infty$ với $\cos \theta(t_i) \to 1$, $\sin \theta(t_i) \to 0$ và $\theta'(t_i) \to 0$.
4. Nếu $E(0) \le 0$, thì điều khiển $u = k E \theta' \cos \theta$ có $|u(t)| \le (4/3)^{3/2} k < 1.54 k$ với mọi $t \ge 0$.
:::

Tập $E = 0$ gồm trạng thái đứng yên ở đỉnh và hai quỹ đạo rời khỏi nó rồi quay trở lại nó. Chứng minh chỉ cho thấy rằng nghiệm tới gần tập này. Vì vậy phần 3 nói “tới gần”, không nói “hội tụ”, và nó không nói rằng trạng thái đứng yên ở đỉnh ổn định đối với luật điều khiển này. Với $E > 0$ thanh có thể quay qua đỉnh, nên $\theta$ có thể tăng không bị chặn. Do đó chứng minh dùng điểm $(\cos \theta, \sin \theta, \theta')$ của $\mathbb{R}^3$, điểm này nằm trong một tập compact.

Chứng minh có bốn bước. Năng lượng thỏa mãn một phương trình tuyến tính, nên dấu của nó cố định và $|E|$ không tăng. Trên mặt trụ gồm các điểm $(\cos \theta, \sin \theta, \theta')$ trường thuộc lớp $C^1$, và tập các điểm giới hạn compact và bất biến, với $E = 0$ trên đó. Trên tập $E = 0$ điều khiển bằng $0$, và mỗi chuyển động tự do ở đó dần tới trạng thái đứng yên ở đỉnh. Phần 4 tìm giá trị lớn nhất của một cận của $k |E| |\theta'|$, cận này chỉ phụ thuộc vào $E$, với $-2 \le E \le 0$.

::: proof
*Phần 1.* Với $\omega = \theta'$, @eq:lyct-energy-rate với $u = k E \omega \cos \theta$ cho $E' = -k p(t) E$, trong đó $p = (\omega \cos \theta)^2$ liên tục. Vậy $E(t) = E(0) \exp(-k \int_0^t p)$ trên khoảng tồn tại. Do đó $E$ có dấu không đổi và $|E|$ không tăng. Khi đó $\frac12 \omega^2 = E + 1 - \cos \theta \le |E(0)| + 2$, nên $\omega$ bị chặn, chẳng hạn bởi $M$, và $|\theta(t)| \le |\theta(0)| + M t$. Trên mỗi khoảng thời gian bị chặn nghiệm nằm trong một tập compact, nên nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup.

*Mặt trụ.* Trên $\mathbb{R}^3$ với các điểm $z = (c, s, \omega)$ đặt $e(z) = \frac12 \omega^2 + c - 1$ và
$$ c' = -s \omega , \qquad s' = c \omega , \qquad \omega' = s - k \, e(z) \, \omega c^2 . $$ {#eq:lyct-swing-cylinder}
Trường là một đa thức, nên nó thuộc lớp $C^1$, và ta viết $\varphi_t$ cho luồng của nó. Nếu $\theta$ là nghiệm của @eq:lyct-swing-loop, thì $z = (\cos \theta, \sin \theta, \theta')$ là nghiệm của @eq:lyct-swing-cylinder. Đạo hàm của $c^2 + s^2$ bằng $0$, nên tập $S = \{ c^2 + s^2 = 1 \}$ bất biến. Mỗi điểm của $S$ là $(\cos \theta_0, \sin \theta_0, \omega_0)$ với một $\theta_0$ nào đó. Vậy theo tính duy nhất, mỗi nghiệm trong $S$ đến từ một nghiệm của @eq:lyct-swing-loop. Dọc theo @eq:lyct-swing-cylinder trên toàn bộ $\mathbb{R}^3$,
$$ \dot e = \omega (s - k e \omega c^2) - s \omega = -k e \, \omega^2 c^2 . $$

*Phần 2.* Cho $z(t)$ là ảnh của nghiệm của ta, và $e_0 = e(z(0))$. Trên $S$ ta có $e = -2$ chỉ tại trạng thái đứng yên ở đáy, $(-1, 0, 0)$, nên $e_0 > -2$. Theo phần 1, $e(z(t)) \ge m = \min(e_0, 0) > -2$ với mọi $t \ge 0$. Tập $\Omega = \{ z \in S : e(z)^2 \le e_0^2 \}$ đóng, và nó bị chặn, vì $|c|, |s| \le 1$ và $\frac12 \omega^2 \le |e_0| + 2$ trên nó. Nó bất biến dương theo phần 1. Cho $L$ là tập các điểm giới hạn của $z(t)$. Theo @lem:lyap-limit-set, $L$ khác rỗng, compact và bất biến, và $L \subseteq \Omega$. Hàm $e(z(t))^2$ không tăng, nên nó có một giới hạn $\ell \ge 0$, và $e^2 = \ell$ trên $L$ theo tính liên tục. Cho $q \in L$ và $y(t) = \varphi_t(q)$, điểm này nằm trong $L$ với mọi $t \in \mathbb{R}$. Khi đó $e(y(t))^2 = \ell$ là hằng số.

Giả sử $\ell > 0$. Khi đó $e(y(t)) \ne 0$, và $\dot e = 0$ cho $\omega c = 0$ dọc theo $y$ với mọi $t$. Tập $J = \{ t : \omega(t) \ne 0 \}$ mở. Trên $J$ ta có $c = 0$, nên $s^2 = 1$ và $0 = c' = -s \omega \ne 0$. Vậy $J$ rỗng, và $\omega \equiv 0$. Khi đó $0 = \omega' = s$, nên $y(t)$ là $(1, 0, 0)$ hoặc $(-1, 0, 0)$. Điểm thứ nhất có $e = 0$, và điểm thứ hai có $e = -2 < m$, điều mà không điểm giới hạn nào có được. Đây là một mâu thuẫn, nên $\ell = 0$ và $E(t) \to 0$.

*Phần 3.* Bây giờ $e = 0$ trên $L$. Cho $q \in L$. Nếu $q = (1, 0, 0)$, phần 3 đúng. Nếu không, $y(t) = \varphi_t(q)$ nằm trong $L$, nên $e = 0$ dọc theo $y$, và số hạng điều khiển bằng $0$: $y$ đến từ một nghiệm $\vartheta$ của thanh tự do $\vartheta'' = \sin \vartheta$ với $\frac12 \vartheta'^2 = 1 - \cos \vartheta = 2 \sin^2(\vartheta / 2)$. Điểm $(1, 0, 0)$ là một điểm cân bằng, nên theo tính duy nhất $y(t) \ne (1, 0, 0)$ với mọi $t$. Do đó $\vartheta' \ne 0$ với mọi $t$, vì $\vartheta' = 0$ và $e = 0$ cho $\cos \vartheta = 1$. Vậy $\vartheta'$ có dấu không đổi. Giả sử dấu đó dương, và dịch $\vartheta$ đi một bội của $2\pi$ sao cho $\vartheta(0) \in (0, 2\pi)$. Khi đó $\vartheta' = 2 |\sin(\vartheta / 2)|$, một phương trình vô hướng với vế phải Lipschitz địa phương và các điểm cân bằng $2\pi j$. Theo tính duy nhất $\vartheta(t)$ nằm trong $(0, 2\pi)$, và nó tăng. Vậy nó có một giới hạn $\vartheta_* \in (0, 2\pi]$ khi $t \to \infty$. Nếu $\vartheta_* < 2\pi$, thì $\vartheta(t)$ nằm trong khoảng compact $[\vartheta(0), \vartheta_*]$ bên trong $(0, 2\pi)$, nơi $2 \sin(\vartheta / 2)$ có một giá trị nhỏ nhất dương $\mu$. Khi đó $\vartheta' \ge \mu$ với mọi $t \ge 0$, và $\vartheta \to \infty$, điều này sai. Vậy $\vartheta \to 2\pi$, $\vartheta' \to 0$ và $y(t) \to (1, 0, 0)$. Nếu dấu âm, cùng lập luận cho $\vartheta \to 0$. Tập $L$ đóng và chứa $y(t)$ với mọi $t$, nên $(1, 0, 0) \in L$. Đây là phần 3.

*Phần 4.* Cho $E(0) \le 0$. Theo phần 1, $-2 \le E(t) \le 0$ với mọi $t$. Đặt $r = -E \in [0, 2]$. Khi đó $\frac12 \theta'^2 = E + 1 - \cos \theta \le 2 - r$, nên
$$ |u| \le k \, |E| \, |\theta'| \le k \, r \sqrt{2(2 - r)} . $$
Hàm $h(r) = 2 r^2 (2 - r)$ có $h'(r) = 2r(4 - 3r)$, nên trên $[0, 2]$ giá trị lớn nhất của nó là $h(4/3) = 64/27$. Do đó $|u| \le k \sqrt{64/27} = (4/3)^{3/2} k = 1.5396 k$.
:::

::: example ex:lyct-swing-weak (Động cơ yếu)
Lấy $k = 0.12$. Theo phần 4, từ mỗi điểm xuất phát với $E(0) \le 0$ luật điều khiển đưa con lắc lên đòi hỏi nhiều nhất $1.5396 \cdot 0.12 = 0.1848$, và động cơ của Mục 5.1 cho được giá trị đó. Gần đỉnh ta chuyển sang luật điều khiển $u = 2\theta + 2\theta'$ của Mục 4.7, với góc lấy trong $(-\pi, \pi]$. Khi đó trạng thái $x = (\theta, \theta')$ có phần tuyến tính $x' = A_K x$ với $A_K = \begin{bmatrix} 0 & 1 \\ -1 & -2 \end{bmatrix}$. Ma trận $P = \begin{bmatrix} 3/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix}$ là nghiệm của $A_K^{\mathsf T} P + P A_K = -I$, và $P^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 3 \end{bmatrix}$. Đặt $Q = \{ x : x^{\mathsf T} P x \le 0.005 \}$.

*Trong $Q$ động cơ đủ mạnh.* Với $l = (2, 2)$ bất đẳng thức Cauchy-Schwarz cho tích vô hướng của $P$ cho $|l \cdot x|^2 \le (l^{\mathsf T} P^{-1} l)(x^{\mathsf T} P x)$. Ở đây $l^{\mathsf T} P^{-1} l = 8$, nên $|u| \le \sqrt{8 \cdot 0.005} = 0.2$ trong $Q$. Tương tự, $|\theta| \le \sqrt{0.005} = 0.0707$ trong $Q$.

*$Q$ bất biến dương đối với thanh thật.* Với luật điều khiển này, $\theta'' = -\theta - 2\theta' + g$, trong đó $g = (\sin \theta - \theta) + u (1 - \cos \theta)$. Vì $|\sin \theta - \theta| \le |\theta|^3 / 6$ và $|1 - \cos \theta| \le \theta^2 / 2$, trong $Q$
$$ |g| \le \theta^2 \Big( \frac{0.0707}{6} + \frac{0.2}{2} \Big) \le 0.1118 \cdot 0.0707 \, |\theta| \le 0.0080 \, |x| . $$
Với $V = x^{\mathsf T} P x$ điều này cho $\dot V = -|x|^2 + g (\theta + \theta') \le -|x|^2 + 0.0080 \sqrt 2 \, |x|^2 \le -0.98 |x|^2$. Vậy $V$ giảm trong $Q$, tập $Q$ bất biến dương, và $\dot V \le -0.98 |x|^2 \le -0.57 V$, vì trị riêng lớn nhất của $P$ là $1 + \sqrt 2 / 2 = 1.7071$. Do đó $V(t) \le V(0) e^{-0.57 t}$, và thanh dần tới trạng thái đứng yên ở đỉnh.

*Kết hợp.* Theo phần 3 của @thm:lyct-swing-up nghiệm của luật điều khiển đưa con lắc lên đi vào phần trong của $Q$, với góc của nó lấy trong $(-\pi, \pi]$. Vậy luật điều khiển “đưa con lắc lên cho tới khi trạng thái đi vào $Q$, sau đó dùng $u = 2\theta + 2\theta'$” đưa thanh từ mỗi điểm xuất phát với $-2 < E(0) \le 0$ tới trạng thái đứng yên ở đỉnh. Tại mọi thời điểm $|u| \le 0.2$. Luật điều khiển này chuyển mạch, nên nó không liên tục.

*Một phép tính thêm được gì.* Các bước Runge-Kutta với độ dài bước $0.001$ từ trạng thái đứng yên tại $\theta = 3$, nơi $E = \cos 3 - 1 = -1.990$, cho các số sau. Năng lượng tăng ở mỗi bước. Nó vượt qua $-1$ tại $t \approx 25$ và $-0.1$ tại $t \approx 57$, và trạng thái đi vào $Q$ tại $t \approx 138$, tại $(\theta, \theta') \approx (-0.069, 0.048)$. Điều khiển lớn nhất trên đường đi là $0.1846$. @fig:lyct-swing-up cho thấy nghiệm này. Phép tính cho một thời điểm, còn định lý không cho thời điểm nào. Nhưng các số đến từ hữu hạn bước và không phải là một chứng minh. Chứng minh ở trên mới là điều cho thấy rằng trạng thái đi vào $Q$ từ mọi điểm xuất phát như vậy.

Một điểm xuất phát là trạng thái đứng yên ở đáy thì ở lại đó, vì khi đó $u = 0$ và thanh không chuyển động. Cần đẩy nhẹ thanh trước.
:::

::: check chk:lyct-backstepping
1. Với $x' = x + \xi$, $\xi' = u$ lấy $V = \frac12 x^2$, $\alpha(x) = -2x$ và $c = 1$. Tính luật điều khiển @eq:lyct-backstep-law và phần tuyến tính của vòng kín.
2. Trong @prop:lyct-damping, vì sao $\dot V = 0$ dọc theo một nghiệm buộc $u = 0$?
3. Tính $E$ tại trạng thái $(\theta, \theta') = (\pi / 2, 1)$. Tại đó luật điều khiển đưa con lắc lên đẩy năng lượng lên hay xuống, và $u$ bằng bao nhiêu với $k = 0.12$?
:::
