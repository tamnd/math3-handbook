---
title: "Giới hạn phóng to là nón"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/05-mnsr-cones.md
source_hash: "e664d21f"
translator: agent
reviewed_by: ""
---

Cho $E$ là một tập cực tiểu hóa trong $U$ và $x \in U \cap \partial E$. Ta phóng to $E$ tại $x$ và xét $E_{x,r} = \{ \frac{y - x}{r} : y \in E \}$ khi $r \to 0$. Tập $E_{x,r}$ là một tập cực tiểu hóa trong tập mở $\{ \frac{y - x}{r} : y \in U \}$. Các cửa sổ này lớn dần tới $\mathbb{R}^n$. Theo @eq:fper-scaling, ta có
$$ P(E_{x,r}; B(0, s)) = r^{1-n} P(E; B(x, rs)) \qquad \text{khi } \overline{B}(x, rs) \subset U . $$ {#eq:mnsr-scaling}

::: definition def:mnsr-cone (Nón cực tiểu hóa) {lean="none: Mathlib has no sets of finite perimeter"}
Một **nón cực tiểu hóa** là một tập cực tiểu hóa $C$ trong $\mathbb{R}^n$ với $0 \in \partial C$ và $|C \Delta \lambda C| = 0$ với mọi $\lambda > 0$. Nó là *kỳ dị* nếu $0 \in \operatorname{sing}(C)$. Một **nón phóng to** của $E$ tại $x$ là một giới hạn của $E_{x,r_j}$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ với một dãy $r_j \to 0$.
:::

Theo @eq:mnsr-boundary, biên của một nón thỏa mãn chính xác $\lambda \, \partial C = \partial C$, và $\operatorname{reg}(C)$ và $\operatorname{sing}(C)$ cũng vậy. Một nửa không gian có $0$ trên biên là một nón cực tiểu hóa, và nó không kỳ dị. Tên gọi “nón phóng to” cần một chứng minh.

::: theorem thm:mnsr-cones (Thương đơn điệu và phép phóng to) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$ và $x \in U \cap \partial E$.

1. Thương $r^{1-n} P(E; B(x, r))$ không giảm chừng nào $B(x, r) \subset U$. Với $0 < \rho < \sigma$ và $B(x, R) \subset U$ trong đó $\sigma < R$, độ tăng của nó từ $\rho$ tới $\sigma$ là
$$ \int_{B(x, \sigma) \setminus B(x, \rho)} \frac{\big( (y - x) \cdot \nu_E(y) \big)^2}{|y - x|^{n + 1}} \, d|D1_E|(y) . $$ {#eq:mnsr-increase}
Giới hạn của nó khi $r \to 0$ là $\omega_{n-1} \Theta(E, x)$, trong đó $\Theta(E, x) = \Theta^{n-1}(|D1_E|, x)$ là mật độ của @def:hcov-density, và $\Theta(E, x) \ge 1$. Vậy $P(E; B(x, r)) \ge \omega_{n-1} r^{n-1}$.
2. Mỗi dãy $r_j \to 0$ có một dãy con mà với nó $E_{x,r_j}$ hội tụ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Mỗi giới hạn $C$ là một nón cực tiểu hóa, và $P(C; B(0, r)) = \Theta(E, x) \, \omega_{n-1} r^{n-1}$ với mọi $r > 0$.
3. Cho $U = \mathbb{R}^n$. Khi đó $r^{1-n} P(E; B(x, r))$ có một giới hạn hữu hạn $\omega_{n-1} \Theta_\infty(E)$ khi $r \to \infty$. Mỗi dãy $r_j \to \infty$ có một dãy con mà với nó $E_{x,r_j}$ hội tụ trong $L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Mỗi giới hạn $C$ là một nón cực tiểu hóa với $P(C; B(0, r)) = \Theta_\infty(E) \, \omega_{n-1} r^{n-1}$. Số $\Theta_\infty(E)$ và giới hạn dọc theo một dãy $r_j$ cho trước không phụ thuộc vào $x$, và ở đây $x$ có thể là một điểm bất kỳ của $\mathbb{R}^n$.
4. Nếu $U = \mathbb{R}^n$ và thương có cùng một giá trị với mọi $r > 0$ thì $\{ y - x : y \in E \}$ là một nón cực tiểu hóa. Ngược lại, với một nón cực tiểu hóa, thương tại $0$ là hằng.
:::

::: proof
*Phần 1.* Theo @lem:mnsr-varifold, $V_E$ là dừng với độ đo trọng lượng $|D1_E|$. Mặt phẳng tại $y$ là $S = \nu_E(y)^\perp$, và $P_{S^\perp}(y - x)$ có độ dài $|(y - x) \cdot \nu_E(y)|$. Vậy @thm:vrfd-monotonicity với $m = n - 1$ là khẳng định thứ nhất. Theo @cor:vrfd-density, mật độ ít nhất là $1$ trên giá, và điều này cho khẳng định cuối.

*Phần 4.* Cho $x = 0$. Nếu thương là hằng thì @eq:mnsr-increase cho $y \cdot \nu_E(y) = 0$ với $|D1_E|$-hầu hết mọi $y$. Cho $\varphi \in C_c^\infty(\mathbb{R}^n)$ và $g(\lambda) = \int \varphi(y) \, 1_E(\lambda y) \, dy = \lambda^{-n} \int_E \varphi(\frac y\lambda) \, dy$. Ta được phép lấy đạo hàm dưới dấu tích phân, và
$$ g'(\lambda) = -\lambda^{-n-1} \int_E \Big( n \varphi\big( \tfrac y\lambda \big) + \tfrac y\lambda \cdot \nabla\varphi\big( \tfrac y\lambda \big) \Big) dy = -\lambda^{-n-1} \int_E \operatorname{div} \Big( \varphi\big( \tfrac y\lambda \big) \, y \Big) dy . $$ {#eq:mnsr-radial}
Theo @eq:fper-normal, tích phân cuối là $\int \varphi(\frac y\lambda) \, y \cdot \nu_E \, d|D1_E| = 0$. Vậy $g$ là hằng với mỗi $\varphi$, và $1_E(\lambda y) = 1_E(y)$ với hầu hết mọi $y$. Do đó $E$ là một nón. Với chiều ngược lại, hãy dùng @eq:mnsr-scaling với $E_{0,r} = E$.

*Phần 2.* Mỗi tập compact nằm trong cửa sổ với mọi $r$ nhỏ. Vậy @thm:mnsr-compactness cho một dãy con hội tụ, giới hạn $C$ là một tập cực tiểu hóa trong $\mathbb{R}^n$, và $0 \in \partial C$ theo phần 4 của định lý đó. Với mọi $s > 0$ trừ một tập đếm được, ta có $P(C; \partial B(0, s)) = 0$, và khi đó
$$ s^{1-n} P(C; B(0, s)) = \lim_{j \to \infty} (s r_j)^{1-n} P(E; B(x, s r_j)) = \omega_{n-1} \Theta(E, x) . $$ {#eq:mnsr-constant-quotient}
Cả hai vế liên tục trái theo $s$, nên điều này đúng với mọi $s$. Theo phần 4, $C$ là một nón.

*Phần 3.* Thương không giảm, và nó không quá $n \omega_n$ theo @prop:mnsr-density. Vậy với $x \in \partial E$, giới hạn tồn tại, và chứng minh phần 2 cũng áp dụng được khi $r_j \to \infty$. Cho $x' \in \mathbb{R}^n$ là một điểm khác và $p_j = \frac{x' - x}{r_j}$. Khi đó $E_{x',r_j} = E_{x,r_j} - p_j$ và $p_j \to 0$. Một phép tịnh tiến nhỏ chỉ làm thay đổi ít tích phân của $1_C$ trên một tập compact, theo nghĩa là $\int_K |1_C(y + p_j) - 1_C(y)| \, dy \to 0$. Vậy cả hai dãy có cùng giới hạn $C$. Các hình cầu $B(x', r)$ và $B(x, r \pm |x' - x|)$ lồng nhau, nên các thương cũng có cùng giới hạn.
:::

Với giới hạn khi $r \to \infty$, ta gọi $C$ là một *nón thu nhỏ* (blow-down) của $E$. Các dãy $r_j \to 0$ khác nhau có cho cùng một nón không? Với một điểm chính quy, câu trả lời là có, như hệ quả tiếp theo cho thấy. Nói chung, chứng minh ở trên không cho biết điều này. Simon đã chứng minh nó khi một nón phóng to có số bội $1$ và không có điểm kỳ dị nào ngoài đỉnh của nó [@simon1983b].

::: corollary cor:mnsr-regular-cone (Điểm chính quy và nửa không gian) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$ và $x \in U \cap \partial E$. Các điều sau là tương đương.

1. Điểm $x$ là chính quy.
2. Một nón phóng to của $E$ tại $x$ là một nửa không gian.
3. Ta có $\Theta(E, x) = 1$, tức là $r^{1-n} P(E; B(x, r)) \to \omega_{n-1}$ khi $r \to 0$.

Trong trường hợp này $E_{x,r} \to \{ y \cdot \nu_E(x) < 0 \}$ khi $r \to 0$. Nếu $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$ và một nón thu nhỏ của nó là một nửa không gian, hoặc $\Theta_\infty(E) = 1$, thì $E$ là một nửa không gian.
:::

::: proof
*Từ 1 tới 2, và giới hạn.* Một điểm chính quy nằm trong $\partial^*E$, và phần 1 của @thm:fper-degiorgi cho giới hạn. *Từ 2 tới 3.* Một nửa không gian có $0$ trên biên có thương $\omega_{n-1}$ tại $0$, và ta áp dụng phần 2 của @thm:mnsr-cones.

*Khẳng định cuối.* Nếu một nón thu nhỏ là một nửa không gian thì $\Theta_\infty(E) = 1$. Giả sử điều này đúng. Khi đó $\partial E \ne \emptyset$, và theo @cor:mnsr-reduced-regular có một điểm chính quy $x$ của $E$. Tại điểm này, thương bắt đầu với giới hạn $\omega_{n-1}$ khi $r \to 0$, không giảm, và kết thúc với giới hạn $\omega_{n-1}$. Vậy nó là hằng, và $\{ y - x : y \in E \}$ là một nón theo phần 4 của @thm:mnsr-cones. Một nón bằng mỗi nón phóng to của nó tại $0$, và tại điểm chính quy $x$, nón phóng to là một nửa không gian.

*Từ 3 tới 1.* Cho $C$ là một nón phóng to của $E$ tại $x$. Thương của nó tại $0$ là $\omega_{n-1}$ với mọi bán kính, nên $\Theta_\infty(C) = 1$, và $C$ là một nửa không gian $\{ y \cdot \nu < 0 \}$ theo khẳng định cuối. Dọc theo dãy $r_j$ của phép phóng to này, @eq:mnsr-excess-measure và sự hội tụ yếu-sao cho $\mathbf{e}(E_{x,r_j}; 0, 1, \nu) \to 0$. Vậy giả thiết của @thm:mnsr-epsilon đúng trong $B(x, r_j)$ với một $j$ nào đó.
:::

::: lemma lem:mnsr-singular-limits (Giới hạn của các điểm kỳ dị) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E_j \to E$ trong $L^1_{\mathrm{loc}}(U)$ như trong @thm:mnsr-compactness. Nếu $x_j \in \operatorname{sing}(E_j)$ và $x_j \to x \in U$ thì $x \in \operatorname{sing}(E)$.
:::

::: proof
Theo phần 4 của @thm:mnsr-compactness, $x \in \partial E$. Giả sử $x$ là chính quy, và cho $\nu = \nu_E(x)$. Pháp tuyến liên tục ở gần $x$. Vậy có một $r > 0$ với $B(x, 2r) \Subset U$ và $(2r)^{1-n} \int_{B(x, 2r)} |\nu_E - \nu|^2 \, d|D1_E| < 2^{-n} \varepsilon(n)$. Theo @eq:mnsr-excess-measure, các tích phân cho $E_j$, với một hàm $\varphi \in C_c(B(x, 2r))$ bằng $1$ trên $B(x, \frac{3r}{2})$ và không quá $1$ ở những nơi khác, tiến tới tích phân cho $E$. Với $j$ lớn, ta có $B(x_j, r) \subset B(x, \frac{3r}{2})$, và do đó
$$ \mathbf{e}(E_j; x_j, r, \nu) \le 2^{n-1} (2r)^{1-n} \int \varphi \, |\nu_{E_j} - \nu|^2 \, d|D1_{E_j}| \le \varepsilon(n) . $$
Khi đó $x_j$ là một điểm chính quy của $E_j$ theo @thm:mnsr-epsilon, một mâu thuẫn.
:::

Nói bằng lời: *các điểm kỳ dị không thể biến mất ở giới hạn.* Với $E_j = E_{x,r_j}$ và $x_j = 0$, bổ đề nói rằng một nón phóng to tại một điểm kỳ dị là một nón kỳ dị.

::: example ex:mnsr-density-cone (Mật độ của một nón kép)
Cho $C = \{ x \in \mathbb{R}^3 : |x_3| > |x| \cos\beta \}$ là một nón kép với nửa góc mở $\beta$. Hai mặt bên trong $B(0, r)$ có tổng diện tích $2\pi r^2 \sin\beta$. Vậy thương tại $0$ là hằng, và mật độ ở đó là $2\sin\beta$. Với $\beta \le 30°$, nó không quá $1$, và phần 1 của @thm:mnsr-cones cho thấy, không cần tập so sánh nào, rằng $C$ không phải là một tập cực tiểu hóa nếu $\beta < 30°$. Với $\beta = 30°$, mật độ là $1$, còn $0$ không phải là một điểm chính quy. Vậy $C$ không phải là một tập cực tiểu hóa theo @cor:mnsr-regular-cone. Với $\beta$ lớn hơn, ta cần các hình tròn của @ex:mnsr-double-cone. Một thương là hằng tại $0$ không kéo theo rằng một nón là dừng.
:::

Thậm chí có một khe: mật độ tại một điểm kỳ dị ít nhất là $1 + \varepsilon$, trong đó $\varepsilon > 0$ chỉ phụ thuộc vào $n$ (@exr:mnsr-density-gap).

::: check chk:mnsr-cones
1. Đẳng thức @eq:mnsr-increase nói gì với một nửa không gian $E$ và một điểm $x$ trên biên của nó?
2. Cho $E$ là miền ở dưới mặt Scherk trong $Q \times \mathbb{R}$. Các nón phóng to của nó là gì?
3. Cho $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$ với $E \ne \emptyset$ và $E \ne \mathbb{R}^n$. Số $\Theta_\infty(E)$ không thể có những giá trị nào?
:::
