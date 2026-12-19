---
title: "Các khối lập phương nhỏ qua ánh xạ lớp $C^1$"
source: content/N6-measure/11-change-of-variables-rn/02-cvar-cubes.md
source_hash: "3be37e13"
translator: agent
reviewed_by: ""
---

Trong mục này $U \subseteq \mathbb{R}^n$ là tập mở và $\varphi : U \to \mathbb{R}^n$ thuộc lớp $C^1$ (@def:class-c1-rn). Đạo hàm $D\varphi(x)$ của nó là một ma trận $n \times n$, và $\det D\varphi(x)$ là định thức Jacobi của nó (@def:jacobian-determinant). Ta viết $\lVert A \rVert$ cho chuẩn toán tử của một ma trận $A$, và $Q(x, s)$ cho khối lập phương đóng có tâm $x$ và cạnh $s$. Gần $x$, ánh xạ $\varphi$ gần với ánh xạ afin $y \mapsto \varphi(x) + D\varphi(x)(y - x)$. Vậy $\varphi(Q(x, s))$ gần với một hình hộp có độ đo $|\det D\varphi(x)| \, s^n$. @fig:cvar-cube cho thấy điều này với ánh xạ của @fig:cvar-opening.

::: figure fig:cvar-cube {fig=n6-cvar-cube width=0.85}
Bên trái: hình vuông $Q = [0.8, 1.2] \times [0.3, 0.7]$ có tâm $x_0 = (1, 0.5)$. Bên phải: ảnh của nó qua $\varphi(x, y) = (x^2 - y^2, 2xy)$ (tô màu), hình bình hành $P = \varphi(x_0) + D\varphi(x_0)(Q - x_0)$ (màu mực), và các bản sao của $P$ co giãn với hệ số $0.8$ và $1.2$ quanh $\varphi(x_0)$ (nét đứt). Ở đây $\det D\varphi(x_0) = 5$, nên $m(P) = 0.8$, và $m(\varphi(Q)) \approx 0.817$.
:::

::: proposition prop:cvar-cube-image (Ảnh của một khối lập phương nhỏ)
Cho $x \in U$ và $\varepsilon > 0$. Có $\delta > 0$ sao cho với $0 < s < \delta$ khối lập phương $Q(x, s)$ nằm trong $U$ và
$$ m\big( \varphi(Q(x, s)) \big) \le \big( |\det D\varphi(x)| + \varepsilon \big) \, s^n . $$ {#eq:cvar-cube}
Nếu $K \subseteq U$ compact, thì một $\delta$ dùng được cho mọi điểm $x \in K$ với $\det D\varphi(x) = 0$.
:::

::: proof
Kế hoạch có ba bước. Gần $x$, ánh xạ $\varphi$ gần với đạo hàm $A$ của nó. Nếu $\det A = 0$, ảnh của khối lập phương nằm trong một hộp mỏng. Nếu $\det A \ne 0$, thì $A^{-1}$ kéo ảnh trở về một khối lập phương lớn hơn một chút.

Đặt $A = D\varphi(x)$. Lấy $r > 0$ sao cho tập compact $K_r = \{ y : |y - z| \le r \text{ với ít nhất một } z \in K \}$ nằm trong $U$, trong đó $K = \{x\}$ cho khẳng định thứ nhất. Đặt $M = \max_{K_r} \lVert D\varphi \rVert$. Cho $\eta > 0$, tính liên tục đều của $D\varphi$ trên $K_r$ cho $\delta \le r / \sqrt{n}$ với $\lVert D\varphi(y) - D\varphi(z) \rVert \le \eta$ khi $z \in K$ và $|y - z| \le \sqrt{n} \, \delta$. Cho $|h| \le \frac{\sqrt n}{2} s$ với $s < \delta$. Áp dụng bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) cho $y \mapsto \varphi(y) - Ay$, ta được
$$ |\varphi(x + h) - \varphi(x) - Ah| \le \eta \, |h| \le \tfrac{\sqrt{n}}{2} \eta s . $$
Vậy mỗi điểm của $\varphi(Q(x, s)) - \varphi(x)$ cách tập $A(Q(0, s))$ không quá $\frac{\sqrt n}{2} \eta s$, và các điểm của tập đó có chuẩn không quá $\frac{\sqrt n}{2} M s$.

Cho $\det A = 0$. Ảnh của $A$ nằm trong một siêu phẳng, và theo @prop:cvar-rotation ta có thể quay nó thành $\{ y_n = 0 \}$. Khi đó $\varphi(Q(x, s))$ nằm trong một hộp với $n - 1$ cạnh $\sqrt{n} (M + \eta) s$ và một cạnh $\sqrt{n} \, \eta s$. Độ đo của hộp không quá $n^{n/2} (M + \eta)^{n-1} \eta \, s^n$, và số này không quá $\varepsilon s^n$ với $\eta$ nhỏ. Số $\eta$ này chỉ phụ thuộc vào $n$, $M$ và $\varepsilon$, nên nó dùng được cho mọi điểm của $K$ với $\det D\varphi = 0$.

Cho $\det A \ne 0$. Khi đó $A^{-1}(\varphi(Q(x, s)) - \varphi(x))$ nằm trong $Q(0, s) + Q(0, t)$ với $t = \sqrt{n} \lVert A^{-1} \rVert \eta s$, tức là trong khối lập phương $Q(0, s + t)$. Theo @thm:cvar-linear,
$$ m\big( \varphi(Q(x, s)) \big) \le |\det A| \, \big( 1 + \sqrt{n} \lVert A^{-1} \rVert \eta \big)^n s^n , $$
và một $\eta$ nhỏ làm cho số này không quá $(|\det A| + \varepsilon) s^n$.
:::

Ảnh của một tập có độ đo không có độ đo không, nếu ánh xạ không kéo giãn quá nhiều. Đây là cách một ánh xạ lớp $C^1$ giữ tính đo được. @fig:cvar-lipschitz cho thấy ý tưởng với một đoạn thẳng trong mặt phẳng: phủ tập không bằng các hình vuông nhỏ, và ảnh của mỗi hình vuông nằm trong một hình vuông lớn hơn theo một hệ số cố định.

::: figure fig:cvar-lipschitz {fig=n6-cvar-lipschitz width=0.95}
Bên trái: đoạn thẳng $N = [0.25, 1.25] \times \{0.5\}$, một tập không, được phủ bởi $8$ hình vuông cạnh $s = \frac18$. Bên phải: ảnh của nó qua $\psi(x, y) = (x, y + 0.25 \sin 2\pi x)$, ánh xạ Lipschitz với $L \approx 2.06$. Ảnh của các hình vuông được tô màu, và mỗi ảnh nằm trong một hình vuông cạnh $L \sqrt{2} \, s$. Tổng diện tích của các hình vuông này là $2L^2 / 8 \approx 1.06$, một bội cố định của $\frac18$.
:::

::: theorem thm:cvar-lipschitz-null (Ánh xạ Lipschitz giữ tập không)
Cho $E \subseteq \mathbb{R}^n$, và cho $\psi : E \to \mathbb{R}^n$ thỏa mãn $|\psi(x) - \psi(y)| \le L |x - y|$ với mọi $x, y \in E$. Nếu $Z \subseteq E$ và $m^*(Z) = 0$, thì $m^*(\psi(Z)) = 0$.
:::

::: proof
Cho $\varepsilon > 0$. Theo @lem:omeas-outer-regular (trong $\mathbb{R}^n$ theo @sec:omeas-rn) có một tập mở $G \supseteq Z$ với $m(G) < \varepsilon$. Theo @prop:salg-dyadic, $G$ là hợp đếm được của các khối lập phương nhị phân rời nhau $Q_k$ có cạnh $s_k$. Đường kính của $Z \cap Q_k$ không quá $\sqrt{n} \, s_k$, nên đường kính của $\psi(Z \cap Q_k)$ không quá $L \sqrt{n} \, s_k$. Một tập có đường kính $d$ nằm trong một khối lập phương cạnh $d$. Vậy
$$ m^*(\psi(Z)) \le \sum_k (L \sqrt{n} \, s_k)^n = (L \sqrt{n})^n m(G) < (L \sqrt{n})^n \varepsilon . $$
:::

::: corollary cor:cvar-c1-measurable
Một ánh xạ lớp $C^1$ $\varphi : U \to \mathbb{R}^n$ biến tập không thành tập không, và tập đo được thành tập đo được.
:::

::: proof
Tập mở $U$ là hợp đếm được của các hình cầu đóng $B_j \subseteq U$. Trên mỗi $B_j$ chuẩn $\lVert D\varphi \rVert$ có giá trị lớn nhất $M_j$, và bất đẳng thức giá trị trung bình làm cho $\varphi$ Lipschitz trên $B_j$ với hằng số $M_j$. Nếu $m(Z) = 0$, thì $\varphi(Z) = \bigcup_j \varphi(Z \cap B_j)$ là tập không theo @thm:cvar-lipschitz-null. Một tập đo được $E \subseteq U$ có dạng $H \cup N$ với $H$ là một tập $F_\sigma$ và $m(N) = 0$. Viết $H = \bigcup_i F_i$ với các tập đóng $F_i$. Khi đó $H$ là hợp đếm được của các tập compact $F_i \cap B_j$, nên $\varphi(H)$ là hợp đếm được của các tập compact. Vậy $\varphi(E) = \varphi(H) \cup \varphi(N)$ đo được.
:::

Một điểm $x \in U$ với $\det D\varphi(x) = 0$ là một điểm tới hạn của $\varphi$, và $\varphi(x)$ là một giá trị tới hạn. Đây không phải là điểm tới hạn của một hàm thực trong N2 (@def:critical-point), nơi gradient bằng $0$. Ở đây $D\varphi(x)$ là một ma trận vuông không khả nghịch.

::: example ex:cvar-fold
Phép gấp $\varphi(x, y) = (x, y^2)$ có $\det D\varphi(x, y) = 2y$. Các điểm tới hạn của nó tạo thành đường thẳng $\{ y = 0 \}$, và các giá trị tới hạn của nó tạo thành cùng đường thẳng đó, một tập không. Mỗi điểm $(u, v)$ với $v > 0$ có hai điểm $(u, \pm\sqrt{v})$ được ánh xạ tới nó.
:::

Định lý tiếp theo là trường hợp dễ của **định lý Sard cho ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^n$**: tập các giá trị tới hạn có độ đo không.

::: theorem thm:cvar-sard (Các giá trị tới hạn)
Cho $\varphi : U \to \mathbb{R}^n$ thuộc lớp $C^1$, và cho $C = \{ x \in U : \det D\varphi(x) = 0 \}$. Khi đó $m(\varphi(C)) = 0$.
:::

::: proof
Tập $U$ là hợp đếm được của các khối lập phương đóng $K \subseteq U$, nên chỉ cần chứng tỏ $m(\varphi(C \cap K)) = 0$. Cho $K$ có cạnh $a$, và cho $\varepsilon > 0$. Lấy $\delta$ từ @prop:cvar-cube-image cho $K$. Chia $K$ thành $k^n$ khối lập phương cạnh $a / k$ với $2a / k < \delta$. Nếu một trong số chúng chứa một điểm $y \in C$, nó nằm trong $Q(y, 2a/k)$, và $m(\varphi(Q(y, 2a/k))) \le \varepsilon (2a / k)^n$. Có không quá $k^n$ khối lập phương như vậy, nên $m^*(\varphi(C \cap K)) \le \varepsilon \, 2^n a^n$.
:::

::: check chk:cvar-cubes
1. Với $\varphi(x, y) = (x^2 - y^2, 2xy)$, tìm $\det D\varphi(1, 0.5)$, và diện tích của hình bình hành của đạo hàm cho một hình vuông cạnh $0.4$ có tâm tại $(1, 0.5)$.
2. Hàm $\psi(x) = \sqrt{|x|}$ có Lipschitz trên $\mathbb{R}$ không? Nó có biến tập không thành tập không không?
3. Tìm các điểm tới hạn và các giá trị tới hạn của $\varphi(x, y) = (x^2 - y^2, 2xy)$.
:::
