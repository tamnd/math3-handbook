---
title: "Trường hợp mặt phẳng"
source: content/N13-harmonic-analysis/11-restriction/06-hrs-plane.md
source_hash: "08264ad1"
translator: agent
reviewed_by: ""
---

Định lý của Stein và Tomas có số mũ $2$ trên mặt. Với $q < 2$ hai điều kiện của Mục 11.3 cho phép $p$ lớn hơn. Trong mặt phẳng hai điều kiện này cũng là đủ.

::: theorem thm:hrs-plane (Hạn chế lên các đường cong trong mặt phẳng) {lean="none: Mathlib has no restriction estimates"}
Cho $S$ là một đường cong trơn trong $\mathbb{R}^2$. Cho $\psi \ge 0$ là một hàm liên tục trên $S$ có giá compact, sao cho $S$ có độ cong khác không tại mỗi điểm của $\operatorname{supp} \psi$, và cho $\mu = \psi\sigma$. Cho $1 \le p < \frac43$ và $1 \le q \le \frac{p'}{3}$. Khi đó có một hằng số $C$ với
$$ \lVert \hat f \rVert_{L^q(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^2)) . $$ {#eq:hrs-plane}
:::

Với đường tròn và $p = \frac43$ cận sai với mọi $q$, theo @eq:hrs-dual-bounds và vì $E1 \notin L^4$. Với $p = \frac65$ ta có $\frac{p'}{3} = 2$, và đây là định lý Stein-Tomas cho $n = 2$.

Chứng minh dùng việc các số mũ ở phía đối ngẫu lớn hơn $4$. Chuẩn của $Eg$ trong $L^{p'}$ là căn bậc hai của một chuẩn của $(Eg)^2$, và tích của hai tích phân trên $S$ là một tích phân trên các cặp điểm. Một cặp điểm của một đường cong có hai tham số, đúng bằng số tham số của mặt phẳng. Vậy $(Eg)^2$ là biến đổi của một hàm trên mặt phẳng, không còn là biến đổi của một độ đo trên một đường cong (@fig:hrs-plane).

::: figure fig:hrs-plane {fig=n13-hrs-plane width=0.95}
Trái: một điểm $m$ với $0 < |m| < 2$ là tổng của hai điểm trên đường tròn đơn vị theo đúng một cách, không kể thứ tự. Phải: các tổng $\omega + \omega'$ của các cặp lấy từ $40$ điểm cách đều trên đường tròn. Chúng lấp đầy hình tròn bán kính $2$, và chúng dày nhất ở gần tâm và ở gần biên.
:::

::: proof thm:hrs-plane
*Đưa về trường hợp đơn giản hơn.* Với $p = 1$ cận là hiển nhiên, nên ta lấy $p > 1$. Độ đo $\mu$ hữu hạn, nên bất đẳng thức Hölder đưa khẳng định về $q = \frac{p'}{3}$. Ta dùng hữu hạn hàm $\eta_j$ như trong @eq:hos-partition, với các giá nhỏ. Nhờ các phép quay ta có thể giả sử $S$ là một đồ thị $\{(s, h(s)) : s \in I\}$ trên một khoảng compact $I$, với $|h''| \ge c_0 > 0$ trên $I$. Nhờ phép đối xứng ta có thể lấy $h'' \ge c_0$. Mật độ của $\mu$ đối với $ds$ bị chặn. Vậy theo @eq:hrs-dual-bounds chỉ cần chứng minh rằng
$$ \lVert Eg \rVert_{p'} \le C \, \lVert g \rVert_{L^{q'}(I)} , \qquad Eg(x) = \int_I e^{2\pi i (x_1 s + x_2 h(s))} \, g(s) \, ds , $$ {#eq:hrs-plane-dual}
với các hàm Borel bị chặn $g$ trên $I$. Chú ý rằng $4 < p' < \infty$.

*Bình phương.* Cho $D = \{(s, t) \in I \times I : s < t\}$ và $\Phi(s, t) = (s + t, \, h(s) + h(t))$. Tích của hai tích phân là
$$ (Eg(x))^2 = 2 \iint_D e^{2\pi i x \cdot \Phi(s, t)} \, g(s) \, g(t) \, ds \, dt . $$
Ánh xạ $\Phi$ có định thức Jacobi $J(s, t) = h'(t) - h'(s) \ge c_0 (t - s) > 0$ trên $D$. Nó là đơn ánh trên $D$: nếu $s + t = s' + t'$ và $s < s' < t' < t$, thì $h(s) + h(t) > h(s') + h(t')$, vì $h$ lồi ngặt. Biên của $D$ có độ đo $0$. Vậy ta có thể đổi biến $\xi = \Phi(s, t)$ trên phần trong của $D$ (@thm:cvar-change-of-variables). Ta được
$$ (Eg(x))^2 = 2 \int_{\mathbb{R}^2} e^{2\pi i x \cdot \xi} \, G(\xi) \, d\xi , \qquad G(\Phi(s, t)) = \frac{g(s) \, g(t)}{J(s, t)} , $$ {#eq:hrs-square-plane}
với $G = 0$ ở ngoài $\Phi(D)$.

*Hausdorff-Young.* Cho $r$ là số mũ liên hợp của $\frac{p'}{2}$. Khi đó $1 < r < 2$, và theo @cor:hip-hausdorff-young ta có $\lVert Eg \rVert_{p'}^2 = \lVert (Eg)^2 \rVert_{p'/2} \le 2 \lVert G \rVert_r$. Ta đổi biến ngược lại:
$$ \lVert G \rVert_r^r = \iint_D |g(s)|^r |g(t)|^r \, J(s, t)^{1 - r} \, ds \, dt \le c_0^{1-r} \int_I \int_I |g(s)|^r \, |g(t)|^r \, |s - t|^{-(r-1)} \, ds \, dt . $$ {#eq:hrs-plane-energy}

*Hardy-Littlewood-Sobolev.* Ở vế phải là tích phân phân thứ cấp $a = 2 - r$ trong số chiều $1$, áp dụng cho $\varphi = |g|^r$. Cho $b = \frac{2}{3 - r}$. Khi đó $\frac1b - \frac{1}{b'} = \frac2b - 1 = a$, và $1 < b < \frac1a$ vì $1 < r < 2$. Vậy @thm:hip-hls và bất đẳng thức Hölder chặn tích phân kép bởi $\lVert \varphi \rVert_b \lVert T_a \varphi \rVert_{b'} \le C \lVert \varphi \rVert_b^2 = C \lVert g \rVert_{rb}^{2r}$. Với $r = \frac{p'}{p' - 2}$ ta tìm được
$$ rb = \frac{2r}{3 - r} = \frac{p'}{p' - 3} = q' . $$
Tóm lại $\lVert Eg \rVert_{p'}^2 \le C \lVert g \rVert_{q'}^2$, và đây chính là @eq:hrs-plane-dual.
:::

Độ cong xuất hiện ở đâu? Nhờ độ cong, định thức Jacobi không nhỏ hơn một bội dương của khoảng cách giữa hai điểm. Với một đường thẳng $J = 0$, và mọi tổng nằm trên một đường thẳng. Trong $\mathbb{R}^3$ các cặp điểm của một mặt có bốn tham số, và mỗi tổng ứng với cả một đường cong gồm các cặp. Khi đó bình phương cho ít thông tin hơn, và chứng minh này không giải được bài toán ở đó.

::: check chk:hrs-plane
1. Giá trị $q$ lớn nhất trong @thm:hrs-plane với $p = \frac54$ là bao nhiêu?
2. Với đường tròn đơn vị, $J$ trong @eq:hrs-square-plane trở thành $|{\sin(\theta' - \theta)}|$. Nó bằng $0$ ở đâu, và vì sao chứng minh dùng các cung nhỏ?
3. Bước nào sai với $p = \frac43$?
:::
