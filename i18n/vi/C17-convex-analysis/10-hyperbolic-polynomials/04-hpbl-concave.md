---
title: "Các hàm lõm sinh ra từ nghiệm"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/04-hpbl-concave.md
source_hash: "739c91f7"
translator: agent
reviewed_by: ""
---

Với $p = x_1 x_2$ và $e = (1, 1)$, lấy $x = (1, 4)$ và $y = (4, 1)$. Khi đó $p(x)^{1/2} = p(y)^{1/2} = 2$ và $p(x + y)^{1/2} = 5 \ge 2 + 2$. Với $\det$ trên $\mathbb{S}^d_+$, bất đẳng thức cùng dạng là bất đẳng thức định thức Minkowski. Mục này chứng minh nó cho mọi đa thức hyperbolic. Sau đó mục này biến các hàm lồi đối xứng của các trị riêng thành các hàm lồi trên $\mathbb{R}^n$.

::: theorem thm:hpbl-root-concave (Căn bậc m là hàm lõm) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Khi đó $p \ge 0$ trên $\Lambda_+$, và với mọi $x, y \in \Lambda_+$,
$$ p(x + y)^{1/m} \ge p(x)^{1/m} + p(y)^{1/m} . $$
Vậy hàm $x \mapsto p(x)^{1/m}$ lõm trên $\Lambda_+$.
:::

::: proof
Trên $\Lambda_+$ mọi trị riêng đều $\ge 0$, nên $p \ge 0$ theo @eq:hpbl-factor. Trước hết cho $x, y \in \Lambda_{++}$. Theo @thm:hpbl-garding, phần 2, $p$ hyperbolic theo hướng $y$ với cùng các nón. Vậy các trị riêng $\mu_1, \dots, \mu_m$ của $x$ theo hướng $y$ đều dương. Theo @eq:hpbl-factor cho hướng $y$, tại $t = -1$ và tại $t = 0$,
$$ p(x + y) = p(y) \prod_{i=1}^m (1 + \mu_i) , \qquad p(x) = p(y) \prod_{i=1}^m \mu_i . $$
Áp dụng bất đẳng thức giữa các trung bình (@prop:lag-am-gm) cho các số dương $1/(1 + \mu_i)$, rồi cho các số $\mu_i / (1 + \mu_i)$, và cộng lại:
$$ \frac{1 + (\prod_i \mu_i)^{1/m}}{(\prod_i (1 + \mu_i))^{1/m}} \le \frac1m \sum_{i=1}^m \frac{1}{1 + \mu_i} + \frac1m \sum_{i=1}^m \frac{\mu_i}{1 + \mu_i} = 1 . $$
Nhân với $(\prod_i (1 + \mu_i))^{1/m}$ và với $p(y)^{1/m}$; ta được bất đẳng thức cần chứng minh. Với $x, y \in \Lambda_+$, áp dụng nó cho $x + e/k$ và $y + e/k$, hai điểm nằm trong $\Lambda_{++}$, rồi cho $k \to \infty$. Cuối cùng đặt $g = p^{1/m}$ trên $\Lambda_+$. Khi đó $g(s x) = s g(x)$ với $s \ge 0$, và
$$ g\big( (1 - \tau) x + \tau y \big) \ge g\big( (1 - \tau) x \big) + g(\tau y) = (1 - \tau) g(x) + \tau g(y) . $$
:::

Với $\det$, điều này cho $\det(X + Y)^{1/d} \ge \det(X)^{1/d} + \det(Y)^{1/d}$ với $X, Y \in \mathbb{S}^d_+$; @exr:hpbl-minkowski tìm trường hợp dấu bằng. Với $x_1 \cdots x_n$, nó nói rằng trung bình nhân lõm trên $\mathbb{R}^n_+$. Vì $\log$ lõm và tăng, $\log p = m \log p^{1/m}$ lõm trên $\Lambda_{++}$. Vậy hàm bằng $p$ trên $\Lambda_{++}$ và bằng $0$ ở những chỗ khác là lõm loga (@def:cvxf-log-concave). @exr:hpbl-mixed chứng minh bất đẳng thức mạnh hơn của Gårding cho dạng phân cực của $p$.

## Tổng các trị riêng lớn nhất

Đặt $\sigma_k(x) = \lambda_1(x) + \dots + \lambda_k(x)$, tổng của $k$ trị riêng lớn nhất. Theo @thm:hpbl-garding, phần 4, $\sigma_1 = \lambda_1$ lồi. Theo @eq:hpbl-derivatives với $k = m - 1$, $\sigma_m(x) = E_1(\lambda(x)) = D_e^{m-1} p(x) / ((m-1)! \, p(e))$, một đa thức thuần nhất bậc 1, nên $\sigma_m$ tuyến tính. Để chứng minh rằng mọi $\sigma_k$ đều lồi, ta dựng một đa thức hyperbolic mới có trị riêng lớn nhất là $\sigma_k / k$. Việc này cần định lý cơ bản về các đa thức đối xứng.

::: lemma lem:hpbl-symmetric (Đa thức đối xứng) {lean="none: chương này tự chứng minh dạng với hệ số thực mà nó dùng"}
Cho $s$ là một đa thức theo $u_1, \dots, u_m$ với hệ số thực, sao cho $s(u_{\pi(1)}, \dots, u_{\pi(m)}) = s(u)$ với mọi hoán vị $\pi$. Khi đó $s = r(E_1, \dots, E_m)$ với một đa thức $r$ có hệ số thực.
:::

::: proof
Chỉ cần xét $s$ thuần nhất bậc $d$, vì mỗi phần thuần nhất của $s$ đều đối xứng. Ta chứng minh rằng $r$ tồn tại và có thể chọn *có trọng số $d$*: một tổng của các hạng tử $E_1^{a_1} \cdots E_m^{a_m}$ với $a_1 + 2 a_2 + \dots + m a_m = d$. Ta quy nạp theo $m$, và với $m$ cố định thì quy nạp theo $d$. Với $m = 1$, $s = c u_1^d = c E_1^d$. Với $d = 0$, $s$ là hằng số.

Cho $m \ge 2$ và $d \ge 1$. Đa thức $s(u_1, \dots, u_{m-1}, 0)$ đối xứng và thuần nhất bậc $d$ theo $m - 1$ biến. Theo giả thiết quy nạp, nó bằng $r_0(E'_1, \dots, E'_{m-1})$, với $r_0$ có trọng số $d$ và $E'_j$ là các hàm đối xứng sơ cấp của $u_1, \dots, u_{m-1}$. Đặt $t = s - r_0(E_1, \dots, E_{m-1})$. Đa thức này đối xứng và thuần nhất bậc $d$, hoặc bằng không. Vì $E_j(u_1, \dots, u_{m-1}, 0) = E'_j$, nó triệt tiêu khi $u_m = 0$. Vậy $u_m$ chia hết $t$, và do tính đối xứng, mọi $u_i$ đều chia hết $t$. Các $u_i$ là các phần tử nguyên tố phân biệt của vành $\mathbb{R}[u_1, \dots, u_m]$, một miền phân tích duy nhất, nên $E_m = u_1 \cdots u_m$ chia hết $t$. Khi đó $t = E_m t'$, trong đó $t'$ đối xứng và hoặc bằng không, hoặc thuần nhất bậc $d - m$. Theo giả thiết quy nạp theo $d$, $t'$ là một đa thức có trọng số $d - m$ theo các $E_j$, và $s = r_0(E_1, \dots, E_{m-1}) + E_m t'$.
:::

Cho $1 \le k \le m$ và $N = \binom{m}{k}$. Đặt
$$ Q(x) = \prod_{\lvert S \rvert = k} \sum_{i \in S} \lambda_i(x) , $$
tích lấy trên mọi tập $S \subseteq \{ 1, \dots, m \}$ có $k$ phần tử.

::: proposition prop:hpbl-sum-largest (Tổng các trị riêng lớn nhất là hàm lồi) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, và cho $1 \le k \le m$. Khi đó $Q$ là một đa thức thuần nhất bậc $N$, hyperbolic theo hướng $e$, và trị riêng lớn nhất của nó là $\sigma_k / k$. Vậy $\sigma_k$ lồi [@bauschkegulerlewissendov2001, Theorem 3.1 and Corollary 3.3].
:::

::: proof
Đa thức $\prod_{\lvert S \rvert = k} \big( \sum_{i \in S} u_i - k t \big)$ theo $u$ và $t$ đối xứng theo $u$, vì một hoán vị của các $u_i$ hoán vị các tập $S$. Theo @lem:hpbl-symmetric, mỗi hệ số của nó theo $t$ là một đa thức theo $E_1(u), \dots, E_m(u)$. Tại $u = \lambda(x)$, mỗi $E_j(\lambda(x))$ là một đa thức theo $x$, theo @eq:hpbl-derivatives. Theo @lem:hpbl-scaling, $\sum_{i \in S} \lambda_i(x - t e) = \sum_{i \in S} \lambda_i(x) - k t$, nên tích ở trên tại $u = \lambda(x)$ là $Q(x - t e)$. Do đó $Q(x)$ là một đa thức theo $x$, và $Q(s x) = s^N Q(x)$ với $s > 0$. So sánh các phần thuần nhất của hai vế, ta thấy $Q$ thuần nhất bậc $N$. Ngoài ra $Q(e) = k^N > 0$. Các nghiệm của $t \mapsto Q(x - t e)$ là các số thực $\frac1k \sum_{i \in S} \lambda_i(x)$, và số lớn nhất trong chúng là $\sigma_k(x) / k$. Theo @thm:hpbl-garding, phần 4, áp dụng cho $Q$, hàm $\sigma_k / k$ lồi.
:::

## Hàm phổ

Một hàm $f$ trên $\mathbb{R}^m$ là *đối xứng* nếu $f(P u) = f(u)$ với mọi ma trận hoán vị $P$. Viết $u_{[1]} \ge \dots \ge u_{[m]}$ cho các thành phần của $u$ theo thứ tự giảm dần. Ta nói rằng $u$ *bị trội* bởi $v$, và viết $u \prec v$, nếu
$$ \sum_{i=1}^k u_{[i]} \le \sum_{i=1}^k v_{[i]} \quad (1 \le k < m) , \qquad \sum_{i=1}^m u_i = \sum_{i=1}^m v_i . $$

::: lemma lem:hpbl-majorization (Quan hệ trội) {lean="none: Mathlib không có quan hệ trội"}
Nếu $u \prec v$ trong $\mathbb{R}^m$, thì $u$ là một tổ hợp lồi của các vectơ $P v$, với $P$ là ma trận hoán vị.
:::

::: proof
Cho $K$ là bao lồi của hữu hạn điểm $P v$. Nó là ảnh của một đơn hình qua một ánh xạ tuyến tính, nên nó compact và lồi. Giả sử $u \notin K$. Theo @thm:cvxs-separation có một $w$ với $\langle w, z \rangle < \langle w, u \rangle$ với mọi $z \in K$. Với mọi $z$, $\langle w, z \rangle \le \sum_i w_{[i]} z_{[i]}$: nếu $w_i > w_j$ và $z_i < z_j$, thì việc đổi chỗ $z_i$ và $z_j$ làm tổng thay đổi một lượng $(w_i - w_j)(z_j - z_i) \ge 0$, và sau hữu hạn lần đổi chỗ, $z$ được xếp theo thứ tự của $w$. Dấu bằng xảy ra với một $z = P v$ thích hợp. Với $U_k = \sum_{i \le k} u_{[i]}$, $V_k = \sum_{i \le k} v_{[i]}$ và $U_0 = V_0 = 0$, công thức tổng Abel cho
$$ \sum_{i=1}^m w_{[i]} (u_{[i]} - v_{[i]}) = \sum_{k=1}^{m-1} (w_{[k]} - w_{[k+1]}) (U_k - V_k) + w_{[m]} (U_m - V_m) \le 0 . $$
Vậy $\langle w, u \rangle \le \sum_i w_{[i]} u_{[i]} \le \sum_i w_{[i]} v_{[i]} = \max_P \langle w, P v \rangle$, mâu thuẫn.
:::

::: theorem thm:hpbl-spectral-functions (Hàm phổ lồi) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. Cho $f : \mathbb{R}^m \to (-\infty, +\infty]$ lồi và đối xứng. Khi đó $f \circ \lambda$ lồi trên $\mathbb{R}^n$ [@bauschkegulerlewissendov2001, Theorem 3.9]. Nếu $f$ nửa liên tục dưới, thì $f \circ \lambda$ cũng vậy.
:::

::: proof
Cho $x, y \in \mathbb{R}^n$, $0 < \tau < 1$, $z = (1 - \tau) x + \tau y$ và $v = (1 - \tau) \lambda(x) + \tau \lambda(y)$. Các thành phần của $v$ giảm dần, nên tổng của $k$ thành phần lớn nhất của nó là $(1 - \tau) \sigma_k(x) + \tau \sigma_k(y)$. Theo @prop:hpbl-sum-largest, số này $\ge \sigma_k(z)$, với dấu bằng khi $k = m$ vì $\sigma_m$ tuyến tính. Vậy $\lambda(z) \prec v$. Theo @lem:hpbl-majorization, $\lambda(z) = \sum_P c_P P v$ với $c_P \ge 0$ và $\sum_P c_P = 1$. Bất đẳng thức Jensen cho $f$ và tính đối xứng cho
$$ f(\lambda(z)) \le \sum_P c_P f(P v) = f(v) \le (1 - \tau) f(\lambda(x)) + \tau f(\lambda(y)) . $$
Khẳng định cuối đúng vì $\lambda$ liên tục.
:::

Ba cách chọn $f$:

- $f(u) = \max_i u_i$ cho lại $\lambda_1$;
- $f(u) = -\sum_i \log u_i$ khi $u > 0$, và $+\infty$ trong trường hợp còn lại, cho $-\log (p(x)/p(e))$ trên $\Lambda_{++}$ và $+\infty$ ở những chỗ khác, nên $-\log p$ lồi trên $\Lambda_{++}$;
- $f(u) = \sum_i u_i^2$ cho $\sum_i \lambda_i(x)^2 = E_1(\lambda(x))^2 - 2 E_2(\lambda(x))$, một dạng toàn phương theo $x$, và do đó dạng này nửa xác định dương.

::: check chk:hpbl-concave
(a) Với $p = x_1 x_2 x_3$ và $e = \mathbf{1}$, chứng minh rằng $\lambda_2$ không lồi cũng không lõm. Hãy thử $(1, 0, 0)$, $(0, 0, 1)$, rồi $(1, 1, 0)$, $(0, 1, 1)$. (b) Vì sao $x \mapsto e^{\lambda_1(x)} + \dots + e^{\lambda_m(x)}$ lồi?
:::
