---
title: "Định nghĩa và ví dụ"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/02-hpbl-definition.md
source_hash: "9f96caa4"
translator: agent
reviewed_by: ""
---

Một đa thức $p$ trên $\mathbb{R}^n$ là *thuần nhất bậc $m$* nếu nó là tổng của các đơn thức có bậc toàn phần $m$. Khi đó $p(s x) = s^m p(x)$ với mọi số thực $s$. Mọi đa thức trong chương này đều có hệ số thực.

::: definition def:hpbl-hyperbolic (Đa thức hyperbolic) {lean="none: Mathlib có các đa thức thuần nhất và sự phân tách thành nhân tử bậc nhất, nhưng không có các đa thức hyperbolic"}
Cho $p \ne 0$ là một đa thức thuần nhất bậc $m \ge 0$ trên $\mathbb{R}^n$, và cho $e \in \mathbb{R}^n$. Khi đó $p$ là một **đa thức hyperbolic** theo hướng $e$ nếu $p(e) > 0$ và, với mỗi $x \in \mathbb{R}^n$, mọi nghiệm phức của $t \mapsto p(x - t e)$ đều thực. Ta cũng nói rằng $p$ *hyperbolic* theo hướng $e$.
:::

Điều kiện về dấu không làm mất tính tổng quát: nếu $p(e) < 0$, hãy dùng $-p$. Cố định $x$. Do tính thuần nhất, $p(x - t e) = (-t)^m p(e - x/t)$ với $t \ne 0$. Khi $t \to \infty$ thừa số cuối dần tới $p(e)$, nên $t \mapsto p(x - t e)$ có bậc đúng bằng $m$ với hệ số cao nhất $(-1)^m p(e)$. Theo [[fundamental-theorem-of-algebra|định lý cơ bản của đại số]], nó có $m$ nghiệm phức, tính cả bội, và ở đây mọi nghiệm đều thực.

::: definition def:hpbl-eigenvalues (Trị riêng) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m$. Các *trị riêng* của $x \in \mathbb{R}^n$ là các nghiệm $\lambda_1(x) \ge \lambda_2(x) \ge \dots \ge \lambda_m(x)$ của $t \mapsto p(x - t e)$, mỗi nghiệm được liệt kê số lần bằng bội của nó. Ta viết $\lambda(x) = (\lambda_1(x), \dots, \lambda_m(x)) \in \mathbb{R}^m$.
:::

Định lý về nghiệm và nhân tử cùng với hệ số cao nhất cho, với mọi số phức $t$,
$$ p(x - t e) = p(e) \prod_{j=1}^m \big( \lambda_j(x) - t \big) , \qquad p(x) = p(e) \prod_{j=1}^m \lambda_j(x) . $$ {#eq:hpbl-factor}
Đẳng thức thứ hai là trường hợp $t = 0$. Vậy $p(x) \ne 0$ khi và chỉ khi không có trị riêng nào của $x$ bằng $0$.

::: lemma lem:hpbl-scaling (Co giãn và tịnh tiến) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, và cho $x \in \mathbb{R}^n$ và $s, t \in \mathbb{R}$. Với $i = 1, \dots, m$,
$$ \lambda_i(s x + t e) = \begin{cases} s \lambda_i(x) + t & \text{nếu } s \ge 0 , \\ s \lambda_{m+1-i}(x) + t & \text{nếu } s < 0 . \end{cases} $$
:::

::: proof
Với $s = 0$ ta có $p(t e - u e) = (t - u)^m p(e)$, nên mọi trị riêng của $t e$ đều bằng $t$. Cho $s \ne 0$. Do tính thuần nhất và @eq:hpbl-factor,
$$ p(s x + t e - u e) = s^m p\Big( x - \frac{u - t}{s} e \Big) = p(e) \prod_{j=1}^m \big( s \lambda_j(x) + t - u \big) . $$
Vậy các trị riêng của $s x + t e$ là các số $s \lambda_j(x) + t$. Với $s > 0$ phép biến đổi này giữ nguyên thứ tự của chúng, và với $s < 0$ nó đảo ngược thứ tự.
:::

Nói riêng, $\lambda(e) = (1, \dots, 1)$, $\lambda(s x) = s \lambda(x)$ với $s \ge 0$, và $\lambda_1(-x) = -\lambda_m(x)$.

## Ba họ

**Tích của các dạng tuyến tính.** Cho $\ell_1, \dots, \ell_m$ là các dạng tuyến tính với $\ell_j(e) > 0$, và $p = \ell_1 \cdots \ell_m$. Khi đó $p(x - t e) = \prod_j (\ell_j(x) - t \ell_j(e))$, nên $p$ hyperbolic theo hướng $e$, và các trị riêng là các số $\ell_j(x) / \ell_j(e)$ xếp theo thứ tự giảm dần. Với $p = x_1 x_2 \cdots x_n$ và $e = \mathbf{1} = (1, \dots, 1)$, các trị riêng của $x$ là các tọa độ của nó, đã được sắp xếp.

**Dạng Lorentz.** Cho $p(x, t) = t^2 - \lVert x \rVert^2$ trên $\mathbb{R}^{k+1}$, với $x \in \mathbb{R}^k$, và $e = (0, 1)$. Khi đó $p((x, t) - u e) = (t - u)^2 - \lVert x \rVert^2$, với các nghiệm thực $u = t \pm \lVert x \rVert$. Vậy $\lambda_1 = t + \lVert x \rVert$ và $\lambda_2 = t - \lVert x \rVert$. Với điểm $(3, 4, 1) \in \mathbb{R}^3$ các trị riêng là $6$ và $-4$, và đúng là $p = 1 - 25 = 6 \cdot (-4)$.

**Định thức.** Trên không gian $\mathbb{S}^d$ các ma trận đối xứng cỡ $d \times d$, cho $p = \det$ và $e = I$. Khi đó $\det(X - t I) = \prod_j (\lambda_j(X) - t)$, trong đó các $\lambda_j(X)$ là các trị riêng của $X$. Chúng thực theo định lý phổ (@thm:spectral-real), nên $\det$ hyperbolic theo hướng $I$, và hai nghĩa của từ trị riêng trùng nhau.

Đa thức của @sec:hpbl-opening thuộc họ cuối cùng. Đa thức thuần nhất $P(x, y, z) = \det(z I + x A + y B)$ thỏa mãn $P(x, y, 1) = p(x, y)$. Với $e = (0, 0, 1)$,
$$ P((x, y, z) - t e) = \det\big( (z - t) I + x A + y B \big) = \prod_{j=1}^4 \big( z + \mu_j - t \big) , $$
trong đó $\mu_1 \ge \dots \ge \mu_4$ là các trị riêng của $x A + y B$. Vậy $P$ hyperbolic theo hướng $e$, với $\lambda_j(x, y, z) = z + \mu_j$. @fig:hpbl-roots theo dõi bốn trị riêng dọc theo một đường thẳng.

::: figure fig:hpbl-roots {fig=c17-hpbl-roots width=0.9}
Các trị riêng $\lambda_1 \ge \dots \ge \lambda_4$ của các điểm $(s, \frac12, 1)$ đối với $P = \det(z I + x A + y B)$ và $e = (0, 0, 1)$, xem như các hàm của $s$. Mỗi không điểm của một trị riêng là một điểm mà đường thẳng $y = \frac12$ cắt đường cong của @fig:hpbl-ovals. Cả bốn trị riêng đều dương khi và chỉ khi điểm nằm trong ôvan trong (phần tô màu).
:::

**Một dạng không thỏa mãn định nghĩa.** Cho $q = x_1^2 + x_2^2 - x_3^2$ và $e = (1, 0, 0)$, nên $q(e) = 1$. Tại $x = (0, 1, 0)$ ta có $q(x - t e) = t^2 + 1$, với các nghiệm $\pm i$. Vậy $q$ không hyperbolic theo hướng $e$. Nhưng $-q$ là dạng Lorentz, và nó hyperbolic theo hướng $(0, 0, 1)$. Hướng có vai trò quyết định.

## Đạo hàm theo hướng e

Với một đa thức $p$, đặt $D_e p(x) = \frac{d}{ds} p(x + s e) \big|_{s = 0} = \langle \nabla p(x), e \rangle$. Nếu $p$ thuần nhất bậc $m \ge 1$, thì $D_e p$ thuần nhất bậc $m - 1$, và đẳng thức Euler (@prop:euler-homogeneous) cho $D_e p(e) = m \, p(e)$.

::: proposition prop:hpbl-derivative (Đạo hàm là hyperbolic) {lean="none: Mathlib có định lý Rolle nhưng không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $D_e p$ hyperbolic theo hướng $e$, bậc $m - 1$. Nếu $m \ge 2$, các trị riêng $\lambda'_1 \ge \dots \ge \lambda'_{m-1}$ của nó xen kẽ với các trị riêng của $p$:
$$ \lambda_1(x) \ge \lambda'_1(x) \ge \lambda_2(x) \ge \lambda'_2(x) \ge \dots \ge \lambda'_{m-1}(x) \ge \lambda_m(x) . $$
:::

::: proof
Ta có $D_e p(e) = m \, p(e) > 0$. Với $m = 1$, $D_e p$ là hằng số $p(e)$, một đa thức hyperbolic bậc $0$ không có trị riêng nào. Cho $m \ge 2$, cố định $x$, và đặt $f(t) = p(x - t e)$. Quy tắc dây chuyền cho $D_e p(x - t e) = -f'(t)$, nên ta phải chứng minh rằng $f'$ chỉ có các nghiệm thực, nằm ở các vị trí như đã khẳng định.

Cho $\tau_1 > \dots > \tau_k$ là các nghiệm phân biệt của $f$, với các bội $r_1, \dots, r_k$, nên $r_1 + \dots + r_k = m$. Viết $f(t) = (t - \tau_i)^{r_i} g(t)$ với $g(\tau_i) \ne 0$. Khi đó $f'(t) = (t - \tau_i)^{r_i - 1} \big( r_i g(t) + (t - \tau_i) g'(t) \big)$, và thừa số cuối bằng $r_i g(\tau_i) \ne 0$ tại $\tau_i$. Vậy $\tau_i$ là một nghiệm của $f'$ với bội đúng bằng $r_i - 1$. Theo định lý Rolle (@thm:rolle), $f'$ có một nghiệm $\sigma_i$ trong mỗi khoảng mở $(\tau_{i+1}, \tau_i)$. Số các nghiệm này của $f'$ là $\sum_i (r_i - 1) + (k - 1) = m - 1$, bằng bậc của $f'$. Vậy chúng là tất cả các nghiệm của $f'$, và tất cả đều thực. Theo thứ tự giảm dần, chúng là $\tau_1$ ($r_1 - 1$ lần), $\sigma_1$, $\tau_2$ ($r_2 - 1$ lần), $\sigma_2$, và cứ thế. So sánh với danh sách các $\lambda_j$, là $\tau_1$ ($r_1$ lần), $\tau_2$ ($r_2$ lần), và cứ thế: mỗi $\lambda'_j$ nằm trong $[\lambda_{j+1}, \lambda_j]$.
:::

Áp dụng mệnh đề $k$ lần: $D_e^k p$ hyperbolic theo hướng $e$ với $0 \le k \le m$, và $D_e^m p$ là hằng số $m! \, p(e)$. Khai triển @eq:hpbl-factor với $t = -s$:
$$ p(x + s e) = p(e) \sum_{j=0}^m s^{m-j} E_j(\lambda(x)) , \qquad D_e^k p(x) = k! \, p(e) \, E_{m-k}(\lambda(x)) , $$ {#eq:hpbl-derivatives}
trong đó $E_j(u) = \sum_{i_1 < \dots < i_j} u_{i_1} \cdots u_{i_j}$ là hàm đối xứng sơ cấp bậc $j$ trên $\mathbb{R}^m$, và $E_0 = 1$. Công thức thứ hai là đạo hàm cấp $k$ của công thức thứ nhất tại $s = 0$. Trên $\mathbb{R}^n$ ta viết $e_k$ cho đa thức $E_k$ theo các biến $x_1, \dots, x_n$.

::: corollary cor:hpbl-elementary (Các đa thức đối xứng sơ cấp) {lean="none: Mathlib có các đa thức đối xứng sơ cấp nhưng không có các đa thức hyperbolic"}
Với $1 \le k \le n$, đa thức $e_k$ hyperbolic theo hướng $\mathbf{1} = (1, \dots, 1)$, bậc $k$.
:::

::: proof
Tích $e_n = x_1 \cdots x_n$ hyperbolic theo hướng $\mathbf{1}$, vì nó là một tích của các dạng tuyến tính. Ta có $\partial_i e_j = \sum \{ x_{i_1} \cdots x_{i_{j-1}} : i \notin \{ i_1, \dots, i_{j-1} \} \}$. Lấy tổng theo $i$: mỗi tập gồm $j - 1$ chỉ số xuất hiện một lần ứng với mỗi chỉ số trong $n - j + 1$ chỉ số nằm ngoài nó. Vậy $D_{\mathbf{1}} e_j = (n - j + 1) \, e_{j-1}$, và $D_{\mathbf{1}}^{n-k} e_n = (n - k)! \, e_k$. Áp dụng @prop:hpbl-derivative $n - k$ lần. Thừa số dương không ảnh hưởng gì.
:::

Với $n = 3$ và $x = (1, 0, 0)$ các trị riêng dễ liệt kê. Với $e_3$ chúng là $1, 0, 0$. Với $e_2$ ta có $e_2(x - t \mathbf{1}) = 3 t^2 - 2 e_1(x) t + e_2(x) = 3 t^2 - 2 t$, với các nghiệm $\frac23$ và $0$. Với $e_1$ ta có $e_1(x - t \mathbf{1}) = 1 - 3 t$, với nghiệm $\frac13$. Có thể thấy rõ sự xen kẽ $1 \ge \frac23 \ge 0 \ge 0 \ge 0$ và $\frac23 \ge \frac13 \ge 0$.

::: check chk:hpbl-definition
(a) Tìm các trị riêng của $(1, 2, 3)$ đối với $e_2$ theo hướng $\mathbf{1}$. (b) Với dạng Lorentz, tìm $\lambda(-x)$ với $x = (3, 4, 1)$, và so sánh với @lem:hpbl-scaling. (c) Đa thức $p = x_1 x_2$ có hyperbolic theo hướng $(1, -1)$ không?
:::
