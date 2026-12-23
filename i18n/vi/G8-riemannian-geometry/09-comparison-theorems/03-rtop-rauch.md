---
title: "Định lý Rauch"
source: content/G8-riemannian-geometry/09-comparison-theorems/03-rtop-rauch.md
source_hash: "210c4ac6"
translator: agent
reviewed_by: ""
---

So sánh dạng Hesse là một phát biểu về một đa tạp và một hằng số. Định lý Rauch so sánh hai đa tạp. Ta viết $K(\sigma)$ cho độ cong của một mặt phẳng $\sigma$, và đánh dấu đa tạp thứ hai bằng dấu ngã.

## So sánh các trường Jacobi

::: theorem thm:rtop-rauch (Rauch)
Cho $M$ và $\tilde{M}$ là các đa tạp Riemann có số chiều $n, \tilde{n} \ge 2$, có thể khác nhau. Cho $\gamma \colon [0, b) \to M$ và $\tilde\gamma \colon [0, b) \to \tilde{M}$ là các đường trắc địa có tốc độ đơn vị với
$$ K(\sigma) \le K(\tilde\sigma) \qquad \text{với mọi mặt phẳng } \sigma \ni \gamma'(t) , \ \tilde\sigma \ni \tilde\gamma'(t) \text{ và mọi } t . $$ {#eq:rtop-order}
Giả sử $\tilde\gamma$ không có điểm liên hợp nào của $\tilde\gamma(0)$ khi $0 < t < b$. Cho $J \ne 0$ và $\tilde{J}$ là các trường Jacobi pháp tuyến dọc theo $\gamma$ và $\tilde\gamma$ với $J(0) = 0$, $\tilde{J}(0) = 0$ và $|J'(0)| = |\tilde{J}'(0)|$. Khi đó trên $(0, b)$
$$ |J| \ge |\tilde{J}| > 0 , \qquad \frac{|J|}{|\tilde{J}|} \text{ tăng} . $$ {#eq:rtop-rauch}
Nói riêng, $\gamma$ không có điểm liên hợp nào của $\gamma(0)$ khi $0 < t < b$.
:::

Đây là **định lý so sánh Rauch**: trong đa tạp có độ cong nhỏ hơn, các đường trắc địa tỏa ra nhanh hơn. Phần tiếp tuyến của một trường Jacobi với $J(0) = 0$ là $t \langle J'(0), \gamma' \rangle \gamma'$ trong mọi đa tạp (@eq:jac-tangential). Vậy bất đẳng thức thứ nhất cũng đúng với các trường không pháp tuyến, nếu $\langle J'(0), \gamma' \rangle$ như nhau đối với cả hai.

::: proof
*Kế hoạch: đặt độ cong lớn nhất dọc theo $\gamma$ vào giữa hai đa tạp, và dùng cả hai phần của chứng minh của @thm:rtop-hessian.*

Ta có thể giả sử $|J'(0)| = 1$. Nhờ phép vận chuyển song song dọc theo $\gamma$, các mặt phẳng chứa $\gamma'(t)$ ứng với các vectơ đơn vị $e \perp \gamma'(0)$. Vậy độ cong lớn nhất $\kappa(t)$ của các mặt phẳng này là giá trị lớn nhất của một hàm liên tục trên một tập compact không phụ thuộc $t$, và $\kappa$ liên tục. Theo @eq:rtop-order, $\kappa(t) \le K(\tilde\sigma)$ với mọi $\tilde\sigma \ni \tilde\gamma'(t)$. Như trong @eq:rtop-length
$$ |J|'' + \kappa |J| \ge 0 \qquad \text{ở nơi } J \ne 0 . $$
Cho $0 < t_0 < b$, và cho $E$ là trường song song dọc theo $\tilde\gamma$ với $E(t_0) = \tilde{J}(t_0) / |\tilde{J}(t_0)|$. Vì $\tilde\gamma$ không có điểm liên hợp, $\tilde{U}$ xác định trên $(0, b)$. Đặt $u = \langle \tilde{U} E, E \rangle$. Theo @eq:rtop-riccati, $u' + u^2 \le -\kappa$. Vậy $f = t \exp \int_0^t (u - \frac1s) \, ds$ dương với $f'' + \kappa f \le 0$ và $f'(0) = 1$. Theo @lem:rtop-sturm, với $\kappa$ thay cho cả hai hàm $K$ và $\kappa$, ta được $|J| \ge f > 0$ trên $(0, b)$. Tại $t_0$
$$ \frac{|\tilde{J}|'}{|\tilde{J}|} = \langle \tilde{U} E, E \rangle = \frac{f'}{f} \le \frac{|J|'}{|J|} . $$
Điều này đúng với mỗi $t_0$. Vậy đạo hàm của $\log \frac{|J|}{|\tilde{J}|}$ không âm. Vì $\frac{|J|}{|\tilde{J}|} \to 1$ khi $t \to 0$, ta có khẳng định.
:::

::: corollary cor:rtop-conjugate-distance (Điểm liên hợp đầu tiên)
Cho $n \ge 2$, và cho $\gamma \colon [0, T] \to M$ là một đường trắc địa có tốc độ đơn vị.

1. Nếu $K \le b$ với $b > 0$, thì không có điểm liên hợp nào của $\gamma(0)$ trên $\gamma$ khi $0 < t < \frac{\pi}{\sqrt{b}}$.
2. Nếu $K \ge a > 0$ và $T \ge \frac{\pi}{\sqrt{a}}$, thì có một điểm liên hợp với $0 < t \le \frac{\pi}{\sqrt{a}}$.
:::

::: proof
1. So sánh $\gamma$ với một đường trắc địa của mặt cầu có độ cong $b$. Ở đó $|\tilde{J}| = \mathrm{sn}_b > 0$ trên $(0, D_b)$.

2. Giả sử không có điểm liên hợp nào khi $0 < t < D_a$. So sánh một đường trắc địa của mặt cầu có độ cong $a$, trong vai trò của đa tạp thứ nhất, với $\gamma$. Một trường Jacobi pháp tuyến $\tilde{J}$ dọc theo $\gamma$ với $|\tilde{J}'(0)| = 1$ thỏa mãn $|\tilde{J}| \le \mathrm{sn}_a$ trên $(0, D_a)$. Vậy $\tilde{J}(D_a) = 0$.
:::

Trong số chiều $1$ không có trường pháp tuyến nào và không có điểm liên hợp nào, nên phần 2 cần $n \ge 2$.

## Độ dài của các đường cong

Một trường Jacobi với $J(0) = 0$ là đạo hàm của $\exp_p$ (@prop:jac-dexp). Vậy định lý Rauch so sánh các ánh xạ mũ của hai đa tạp (@fig:rtop-rauch).

::: corollary cor:rtop-ball (So sánh với một mô hình trên một hình cầu)
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $K \le k$ và $0 < \rho \le \min(\operatorname{inj}(p), D_k)$. Cho $M_k^n$ là không gian mô hình có độ cong $k$, $o \in M_k^n$, và $I \colon T_pM \to T_oM_k^n$ là một phép đẳng cự tuyến tính. Khi đó $\Phi = \exp_o \circ I \circ \exp_p^{-1}$ là một vi phôi từ $B_\rho(p)$ đến $B_\rho(o)$ với
$$ |d\Phi(X)| \le |X| \qquad \text{với mọi } X . $$ {#eq:rtop-short}
Nếu một bản lề tại $p$ có các cạnh $a, b < \rho$, góc $\alpha$ và khoảng cách giữa hai đầu mút $d$ với $a + b + d < 2\rho$, thì $d \ge \operatorname{side}_k(a, b, \alpha)$.
:::

::: proof
Cho $x = \exp_p v \ne p$ và $X \in T_xM$. Theo bổ đề Gauss, cả hai ánh xạ mũ đều bảo toàn phần xuyên tâm của một vectơ và sự trực giao của nó với phần còn lại. Vậy cho $X$ trực giao với $\gamma'$, trong đó $\gamma$ là đường trắc địa có tốc độ đơn vị từ $p$ đến $x$. Khi đó $X = J(|v|)$ với một trường Jacobi pháp tuyến $J$ có $J(0) = 0$, và $d\Phi(X) = \tilde{J}(|v|)$ với $\tilde{J}(0) = 0$ và $\tilde{J}'(0) = I J'(0)$. Bây giờ dùng @thm:rtop-rauch.

Một điểm $x$ trên một đường cong ngắn nhất giữa hai đầu mút của bản lề có $d(p, x) \le \frac12 (a + b + d) < \rho$, theo bất đẳng thức tam giác cho cả hai phần của đường cong. Vậy $\Phi$ biến đường cong này thành một đường cong không dài hơn $d$. Nó nối hai đầu mút của một bản lề trong $M_k^n$ có cùng các cạnh và cùng góc. Bản lề này nằm trong một bản sao hoàn toàn trắc địa của $M_k^2$, nên khoảng cách giữa hai đầu mút của nó là $\operatorname{side}_k(a, b, \alpha)$.
:::

::: figure fig:rtop-rauch {fig=g8-rtop-rauch width=1.0}
Ảnh của cung $|v| = 1.2$ có góc $1.2$ trong mặt phẳng tiếp xúc qua các ánh xạ mũ của hai mặt. (a) Mặt paraboloid $z = \frac12 (x^2 + y^2)$ tại điểm thấp nhất của nó, nơi $0 < K \le 1$. Cung có độ dài $1.2439$. (b) Mặt cầu đơn vị. Cung có độ dài $1.1184$, còn trong mặt phẳng tiếp xúc nó có độ dài $1.44$.
:::

Với $K \ge k$, cùng lập luận đó cho $|d\Phi(X)| \ge |X|$. Nhưng khi đó ta chỉ được một cận trên của $d$ nếu đường cong ngắn nhất trong mô hình là ảnh của một đường cong trong hình cầu. Định lý Toponogov không có điều kiện nào như vậy.

## Biến thể của Berger

Định lý Rauch xét các đường trắc địa xuất phát từ một điểm. Với các đường trắc địa xuất phát song song với nhau, thì trong @lem:rtop-sturm ta cần loại dữ kiện ban đầu còn lại.

::: proposition prop:rtop-berger (Berger)
Cho $\gamma$ và $\tilde\gamma$ thỏa mãn @eq:rtop-order. Cho $J \ne 0$ và $\tilde{J}$ là các trường Jacobi pháp tuyến dọc theo chúng với $J'(0) = 0$, $\tilde{J}'(0) = 0$ và $|J(0)| = |\tilde{J}(0)|$. Giả sử không trường Jacobi pháp tuyến $\tilde{V} \ne 0$ nào dọc theo $\tilde\gamma$ với $\tilde{V}'(0) = 0$ có không điểm trong $(0, b)$. Khi đó $|J| \ge |\tilde{J}| > 0$ trên $(0, b)$, và $\frac{|J|}{|\tilde{J}|}$ tăng.
:::

Giả thiết cuối nói rằng siêu mặt gồm mọi $\exp(v)$ với $v \perp \tilde\gamma'(0)$ nhỏ không có tiêu điểm nào trên $\tilde\gamma$ trước $b$ (@def:jac-focal). Dạng cơ bản thứ hai của nó bằng $0$ tại $\tilde\gamma(0)$.

::: proof
Trong một khung trực chuẩn song song, cho $B$ là ma trận của các trường Jacobi pháp tuyến dọc theo $\tilde\gamma$ với $B(0) = 1$ và $B'(0) = 0$. Nó khả nghịch trên $[0, b)$. Hằng số $B'^{\mathsf{T}} B - B^{\mathsf{T}} B'$ của @lem:jac-wronskian bằng $0$. Vậy $\tilde{U} = B' B^{-1}$ đối xứng với $\tilde{U}(0) = 0$, và nó thỏa mãn @eq:jac-radial với độ cong dọc theo $\tilde\gamma$, theo cùng phép tính đó. Bây giờ lặp lại chứng minh của @thm:rtop-rauch với $\tilde{U}$ này và $f = \exp \int_0^t u \, ds$, hàm có $f(0) = 1$ và $f'(0) = 0$.
:::

::: example ex:rtop-parallel (Các đường cong ở một khoảng cách không đổi)
Cho $c \colon [0, L] \to M$ là một đường trắc địa có tốc độ đơn vị và $E \perp c'$ là một trường đơn vị song song dọc theo nó. Xét các đường cong $c_t(s) = \exp(tE(s))$. Với $s$ cố định, trường $J = \partial_s c_t(s)$ dọc theo $t \mapsto c_t(s)$ có $J(0) = c'(s)$ và $J'(0) = \nabla_{c'} E = 0$, và nó pháp tuyến. Trong $M_k^2$, độ dài của nó là $\mathrm{cs}_k(t)$. Vậy với $K \le k$, ta được $L(c_t) \ge \mathrm{cs}_k(t) L$ khi $t < \frac12 D_k$. Với $K \ge k$, ta được $L(c_t) \le \mathrm{cs}_k(t) L$, nhưng chỉ cho đến tiêu điểm đầu tiên.

Trên mặt ellipsoid tròn xoay của @fig:svar-synge, ta có $0.36 \le K \le \frac{1}{0.36}$. Xích đạo của nó có độ dài $2\pi$, và đường cong ở khoảng cách $0.4$ có độ dài $5.153$. Số này nằm giữa $2\pi \cos\frac{0.4}{0.6} = 4.938$ và $2\pi \cos(0.6 \cdot 0.4) = 6.103$.
:::

::: check chk:rtop-rauch
1. Cho $K \le 0$. @thm:rtop-rauch nói gì về $|J|$, khi so với $\mathbb{R}^n$?
2. Đa tạp nào trong định lý phải không có điểm liên hợp? So sánh $S^2$ với $\mathbb{R}^2$ để thấy rằng lựa chọn kia không đủ.
3. Trong @cor:rtop-conjugate-distance, tìm cả hai cận cho $\mathbb{C}P^n$, $n \ge 2$. Những khoảng cách nào xảy ra?
:::
