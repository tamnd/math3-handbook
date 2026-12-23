---
title: "Nghiệm nào"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/08-phj-uniqueness.md
source_hash: "51cbdea6"
translator: agent
reviewed_by: ""
---

Công thức Hopf-Lax cho một hàm Lipschitz nhận đúng dữ kiện và thỏa mãn phương trình hầu khắp nơi. Đó có phải là hàm duy nhất như vậy không?

::: example ex:phj-two-solutions (Hai nghiệm với dữ kiện 0)
Cho $n = 1$, $H(p) = \frac12 p^2$ và $g = 0$. Công thức Hopf-Lax cho $u = 0$. Nhưng hàm
$$ v(x, t) = \min\big( 0, \; |x| - \tfrac t2 \big) $$ {#eq:phj-second}
cũng là Lipschitz với $v(x, 0) = 0$. Khi $|x| > \frac t2$, nó bằng $0$. Khi $0 < |x| < \frac t2$, nó có $v_t = -\frac12$ và $v_x = \pm 1$, nên $v_t + \frac12 (v_x)^2 = 0$. Vậy phương trình đúng hầu khắp nơi. @fig:phj-two-solutions cho thấy cả hai hàm.
:::

::: figure fig:phj-two-solutions {fig=n9-phj-two-solutions width=0.95}
Hai nghiệm Lipschitz của $u_t + \frac12 (u_x)^2 = 0$ hầu khắp nơi với dữ kiện $0$. (a) Trong mặt phẳng $(x, t)$, hàm $v = \min(0, |x| - \frac t2)$ âm trong hình nêm tô bóng $|x| < \frac t2$. Các đường mảnh là các đường đặc trưng, và các con số là các độ dốc $v_x$. (b) Các đồ thị tại thời điểm $t = 2$. Nghiệm Hopf-Lax bằng $0$. Đồ thị của $v$ có một điểm gãy hướng xuống tại $x = 0$.
:::

Hãy so sánh các điểm gãy. Nghiệm $-|x| - \frac t2$ có một điểm gãy hướng lên, và các đường đặc trưng chạy vào nó từ cả hai phía. Điểm gãy của $v$ hướng xuống. Các đường đặc trưng rời khỏi nó, và không có gì trong dữ kiện quy định chúng mang theo những gì. Điều kiện sau đây cấm những điểm gãy như vậy.

::: definition def:phj-semiconcave (Hàm nửa lõm)
Một hàm liên tục $f \colon \mathbb{R}^n \to \mathbb{R}$ là **nửa lõm** với hằng số $C \ge 0$ nếu
$$ f(x + z) - 2f(x) + f(x - z) \le C|z|^2 \qquad \text{với mọi } x, z \in \mathbb{R}^n . $$ {#eq:phj-semiconcave}
:::

::: lean def:phj-semiconcave
:::

Nếu $f$ thuộc lớp $C^2$, điều này có nghĩa là mọi trị riêng của $D^2f$ đều không vượt quá $C$. Một điểm gãy hướng lên được cho phép, và $-|x|$ có hằng số $0$. Hàm $|x|$ không nửa lõm, vì tại $x = 0$ vế trái bằng $2|z|$.

Ta cần thêm điều kiện cho $H$. Một hàm $H \in C^2(\mathbb{R}^n)$ là [lồi đều]{.idx} với hằng số $\theta > 0$ nếu $w \cdot D^2H(p)w \ge \theta|w|^2$ với mọi $p, w \in \mathbb{R}^n$. Khi đó $H(p) \ge H(0) + DH(0) \cdot p + \frac\theta2 |p|^2$ theo công thức Taylor, nên $H$ lồi và siêu tuyến tính.

::: proposition prop:phj-semiconcave (Nghiệm Hopf-Lax là nửa lõm) {lean="none: needs the Hopf-Lax formula with a uniformly convex Hamiltonian, which Mathlib does not have"}
Cho $H \in C^2(\mathbb{R}^n)$ lồi đều với hằng số $\theta$, cho $g$ là Lipschitz, và cho $u$ là hàm @eq:phj-hopf-lax. Khi đó với $t > 0$, hàm $u(\cdot, t)$ nửa lõm với hằng số $\frac{1}{\theta t}$.
:::

::: proof
Đặt $\bar p = \frac12 (p_1 + p_2)$. Công thức Taylor tại $\bar p$ cho $H(p_i) \ge H(\bar p) + DH(\bar p) \cdot (p_i - \bar p) + \frac\theta2 |p_i - \bar p|^2$. Trung bình của hai bất đẳng thức là
$$ H(\bar p) \le \tfrac12 H(p_1) + \tfrac12 H(p_2) - \tfrac\theta8 |p_1 - p_2|^2 . $$ {#eq:phj-midpoint}
Bây giờ cho $q_1, q_2 \in \mathbb{R}^n$ và $\bar q = \frac12 (q_1 + q_2)$, và cho $p_i$ là một điểm cực đại của $L(q_i)$. Vì $p_1 \cdot q_1 + p_2 \cdot q_2 = 2\bar p \cdot \bar q + \frac12 (p_1 - p_2) \cdot (q_1 - q_2)$ nên
$$ \begin{aligned} \tfrac12 L(q_1) + \tfrac12 L(q_2) &= \tfrac12 (p_1 \cdot q_1 + p_2 \cdot q_2) - \tfrac12 H(p_1) - \tfrac12 H(p_2) \\ &\le \bar p \cdot \bar q - H(\bar p) + \tfrac14 (p_1 - p_2) \cdot (q_1 - q_2) - \tfrac\theta8 |p_1 - p_2|^2 \\ &\le L(\bar q) + \tfrac{1}{8\theta} |q_1 - q_2|^2 . \end{aligned} $$
Bước cuối dùng $\frac14 ab \le \frac\theta8 a^2 + \frac{1}{8\theta} b^2$.

Cho $y$ là một điểm cực tiểu của $u(x, t)$. Ta dùng cùng điểm $y$ đó cho $x + z$ và $x - z$, với $q_1 = \frac{x + z - y}{t}$, $q_2 = \frac{x - z - y}{t}$ và $\bar q = \frac{x - y}{t}$:
$$ u(x + z, t) - 2u(x, t) + u(x - z, t) \le t \big( L(q_1) - 2L(\bar q) + L(q_2) \big) \le \frac{t}{4\theta} \Big| \frac{2z}{t} \Big|^2 = \frac{|z|^2}{\theta t} . $$
:::

Hằng số này là tốt nhất: với $H = \frac12 p^2$ và $g = |x|$, ta đã tìm được $u = \frac{x^2}{2t}$ gần $x = 0$, với $u_{xx} = \frac1t$. Hằng số không phụ thuộc vào $g$.

::: theorem thm:phj-unique (Tính duy nhất) {lean="none: needs the Hopf-Lax formula and the semiconcavity estimate, which Mathlib does not have"}
Cho $H \in C^2(\mathbb{R}^n)$ lồi đều, và cho $g \colon \mathbb{R}^n \to \mathbb{R}$ là Lipschitz. Khi đó có đúng một hàm Lipschitz $u$ trên $\mathbb{R}^n \times [0, \infty)$ có ba tính chất sau:

1. $u(x, 0) = g(x)$ với mọi $x$;
2. $u_t + H(\nabla u) = 0$ tại hầu hết mọi điểm của $\mathbb{R}^n \times (0, \infty)$;
3. có một số $C$ sao cho $u(\cdot, t)$ nửa lõm với hằng số $C(1 + \frac1t)$ với mỗi $t > 0$.

Đó là hàm @eq:phj-hopf-lax.
:::

::: proof
Hàm @eq:phj-hopf-lax có các tính chất này, theo @thm:phj-hopf-lax, @prop:phj-rademacher và @prop:phj-semiconcave. Bây giờ cho $u$ và $v$ là hai hàm có các tính chất đó, với một hằng số Lipschitz chung $K$ và một $C$ chung trong tính chất 3. Đặt $w = u - v$. Hàm này thỏa mãn một phương trình vận chuyển tuyến tính mà hệ số có độ phân kỳ bị chặn trên. Cận này kiểm soát một tích phân của $w$ trên một hình nón.

Bước 1: một phương trình tuyến tính cho $w$. Tại hầu hết mọi điểm, $u$ và $v$ khả vi và thỏa mãn phương trình. Tại đó
$$ w_t = -\big( H(\nabla u) - H(\nabla v) \big) = -b \cdot \nabla w , \qquad b = \int_0^1 DH\big( r\nabla u + (1 - r)\nabla v \big) \, dr , $$
vì đạo hàm theo $r$ của $H(r\nabla u + (1 - r)\nabla v)$ là $DH(\dots) \cdot \nabla w$. Vì $|\nabla u|, |\nabla v| \le K$ nên ta có $|b| \le R$ với $R = 1 + \max_{|p| \le K} |DH(p)|$.

Bước 2: làm trơn. Cho $\varphi_\varepsilon$ là một hàm làm trơn theo $x$, và đặt $u^\varepsilon(x, t) = \int \varphi_\varepsilon(y)u(x - y, t) \, dy$. Với $t > 0$, hàm này có các tính chất sau, và $v^\varepsilon$ cũng có chúng.

- $u^\varepsilon$ trơn theo $x$, với $|\nabla u^\varepsilon| \le K$. Các đạo hàm của nó theo $x$ liên tục theo $(x, t)$, vì có thể chuyển chúng sang $\varphi_\varepsilon$.
- $D^2u^\varepsilon \le C(1 + \frac1t)I$, theo nghĩa mọi trị riêng đều không vượt quá số này. Thật vậy, trung bình $u^\varepsilon(\cdot, t)$ thừa hưởng @eq:phj-semiconcave của $u(\cdot, t)$ với cùng hằng số. Tính nửa lõm được dùng ở đây.
- Với hầu hết mọi $t$, $\nabla u^\varepsilon(x, t) \to \nabla u(x, t)$ với hầu hết mọi $x$ khi $\varepsilon \to 0$. Theo định lý Fubini, với hầu hết mọi $t$, $u$ khả vi tại $(x, t)$ với hầu hết mọi $x$. Với một $t$ như vậy, các tỉ sai phân của $u(\cdot, t)$ bị chặn bởi $K$, nên định lý hội tụ bị trội cho $\nabla u^\varepsilon = \varphi_\varepsilon * \nabla u$. Hàm này dần tới $\nabla u$ tại mỗi điểm Lebesgue, nên hầu khắp nơi (@prop:ldiff-approximate-identity).

Đặt $b_\varepsilon = \int_0^1 DH(r\nabla u^\varepsilon + (1 - r)\nabla v^\varepsilon) \, dr$. Khi đó $|b_\varepsilon| \le R$, và $b_\varepsilon \to b$ ở mọi nơi mà cả hai gradient hội tụ, vì $DH$ liên tục và bị chặn khi $|p| \le K$. Vì $H$ thuộc lớp $C^2$, ta có thể lấy đạo hàm dưới dấu tích phân (@lem:li-differentiate-under):
$$ \operatorname{div} b_\varepsilon = \int_0^1 \operatorname{tr}(AM) \, dr , \qquad A = D^2H(r\nabla u^\varepsilon + (1 - r)\nabla v^\varepsilon) , \quad M = rD^2u^\varepsilon + (1 - r)D^2v^\varepsilon . $$
Đặt $m = C(1 + \frac1t)$. Các ma trận $A$ và $mI - M$ không có trị riêng âm: $A$ vì $H$ lồi, và $mI - M$ theo cận ở trên. Vết của tích hai ma trận như vậy không âm. Vậy $\operatorname{tr}(AM) \le m\operatorname{tr}A \le mn\Lambda$, trong đó $\Lambda$ là trị riêng lớn nhất của $D^2H(p)$ khi $|p| \le K$. Số này hữu hạn vì $H$ thuộc lớp $C^2$. Với $C_1 = Cn\Lambda$ ta có
$$ \operatorname{div} b_\varepsilon \le C_1 \big( 1 + \tfrac1t \big) . $$ {#eq:phj-divergence}

Bước 3: một tích phân trên hình nón. Cho $\phi \in C^1(\mathbb{R})$ với $\phi \ge 0$, và đặt $W = \phi(w)$. Hàm này Lipschitz trên các tập bị chặn, và theo quy tắc dây chuyền $W_t + b \cdot \nabla W = 0$ hầu khắp nơi. Cố định $x_0$ và $t_0 > 0$. Hàm trọng $\psi(x, t) = \max( 0, R(t_0 - t) - |x - x_0| )$ triệt tiêu bên ngoài hình nón $|x - x_0| < R(t_0 - t)$. Nó là Lipschitz, và bên trong hình nón $\psi_t = -R$ và $|\nabla\psi| = 1$ khi $x \ne x_0$. Vậy $\psi_t + R|\nabla\psi| = 0$ hầu khắp nơi. Đặt $e(t) = \int \psi(x, t)W(x, t) \, dx$ với $0 \le t \le t_0$. Hàm $\psi W$ là Lipschitz và triệt tiêu bên ngoài một tập bị chặn. Vậy $e$ là Lipschitz. Với hầu hết mọi $t$, các tỉ sai phân theo $t$ của $\psi W$ hội tụ với hầu hết mọi $x$, và chúng bị chặn. Vậy theo định lý hội tụ bị trội, $e'(t) = \int (\psi_tW + \psi W_t) \, dx$. Ta thay $W_t = -b_\varepsilon \cdot \nabla W + (b_\varepsilon - b) \cdot \nabla W$ vào. Với $t$ cố định, hàm Lipschitz $\psi Wb_\varepsilon$ có giá compact, nên tích phân của độ phân kỳ của nó bằng $0$. Để thấy điều này, hãy lấy tích phân mỗi số hạng trước hết theo biến riêng của nó và dùng @thm:ldiff-ftc. Do đó $-\int \psi b_\varepsilon \cdot \nabla W = \int W(\psi \operatorname{div} b_\varepsilon + b_\varepsilon \cdot \nabla\psi)$ và
$$ e'(t) = \int W(\psi_t + b_\varepsilon \cdot \nabla\psi) \, dx + \int \psi W \operatorname{div} b_\varepsilon \, dx + \int \psi (b_\varepsilon - b) \cdot \nabla W \, dx . $$
Tích phân thứ nhất không vượt quá $\int W(\psi_t + R|\nabla\psi|) = 0$, vì $W \ge 0$. Tích phân thứ hai không vượt quá $C_1(1 + \frac1t)e(t)$ theo @eq:phj-divergence, vì $\psi W \ge 0$.

Bước 4: giới hạn $\varepsilon \to 0$. Với hầu hết mọi $t$, tích phân thứ ba dần tới $0$ khi $\varepsilon \to 0$, theo định lý hội tụ bị trội. Hàm dưới dấu tích phân dần tới $0$ với hầu hết mọi $x$, và giá trị tuyệt đối của nó không vượt quá $2R \, \psi|\nabla W|$, một hàm bị chặn có giá bị chặn. Các số hạng còn lại không còn chứa $\varepsilon$. Vậy
$$ e'(t) \le C_1 \big( 1 + \tfrac1t \big) e(t) \qquad \text{với hầu hết mọi } t \in (0, t_0) . $$ {#eq:phj-gronwall}

Bước 5: $w = 0$. Thừa số $\frac1t$ không khả tích tại $0$, nên ta cần $e = 0$ khi $t$ nhỏ. Vì $w(x, 0) = 0$ và $w$ có hằng số Lipschitz $2K$ nên $|w(x, t)| \le 2Kt$. Cho $0 < \sigma < t_0$ và lấy $\phi(w) = \max(0, |w| - 2K\sigma)^2$. Khi đó $W = 0$ khi $t \le \sigma$, và $e(\sigma) = 0$. Với $\sigma \le t \le t_0$, đặt $c = C_1(1 + \frac1\sigma)$. Theo @eq:phj-gronwall, hàm Lipschitz $e^{-ct}e(t)$ có đạo hàm không vượt quá $0$ hầu khắp nơi, nên nó không tăng, và $e(t) \le 0$. Do đó $W = 0$ trong hình nón, tức là ở đó $|w| \le 2K\sigma$. Điều này đúng với mọi $\sigma$ nhỏ, nên $w = 0$ trong hình nón. Điểm $(x_0, t_0)$ là tùy ý, và các hình nón phủ $\mathbb{R}^n \times (0, \infty)$.
:::

Các giả thiết về $H$ có những nhiệm vụ riêng. Cận dưới $\theta$ của $D^2H$ cho nghiệm nửa lõm. Để so sánh hai nghiệm như vậy, chỉ cần $D^2H \ge 0$ và cận trên $\Lambda$. Với $H$ không lồi, Crandall và Lions đã định nghĩa nghiệm nhớt [@crandalllions1983]. N17 trình bày chúng.

Bây giờ bài toán @eq:phj-cauchy đặt chỉnh theo nghĩa của @def:pcl-well-posed. Với dữ kiện Lipschitz bị chặn, có đúng một nghiệm thuộc lớp này, và nó phụ thuộc liên tục vào $g$ theo khoảng cách $\sup |g - g_1|$ (@exr:phj-stability).

::: check chk:phj-uniqueness
1. Hàm $\min(x, -2x)$ có nửa lõm trên $\mathbb{R}$ không? Còn $\cos x$? Hãy cho các hằng số.
2. Tại những điểm nào thì hàm $v$ của @ex:phj-two-solutions vi phạm @eq:phj-semiconcave với mọi $C$?
:::
