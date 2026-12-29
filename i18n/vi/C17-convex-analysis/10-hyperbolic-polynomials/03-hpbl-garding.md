---
title: "Định lý Gårding"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/03-hpbl-garding.md
source_hash: "9993361e"
translator: agent
reviewed_by: ""
---

Trong @sec:hpbl-opening, các điểm có mọi trị riêng dương lập thành một miền lồi, miền bên trong ôvan trong. Mục này chứng minh rằng điều đó luôn xảy ra. Công cụ đầu tiên là một sự kiện về nghiệm của đa thức: các nghiệm di chuyển liên tục theo các hệ số.

::: lemma lem:hpbl-roots (Nghiệm phụ thuộc liên tục vào các hệ số) {lean="none: Mathlib không có phát biểu về tính liên tục của danh sách các nghiệm"}
Cho $g_k$ và $g$ là các đa thức phức monic bậc $m \ge 1$, và giả sử mỗi hệ số của $g_k$ dần tới hệ số tương ứng của $g$ khi $k \to \infty$. Liệt kê các nghiệm của $g_k$ thành $z_k = (z_{k,1}, \dots, z_{k,m})$, tính cả bội, theo một thứ tự bất kỳ.

1. Mọi dãy con của $(z_k)$ có một dãy con của nó hội tụ tới một vectơ có các thành phần là các nghiệm của $g$, tính cả bội.
2. Nếu mọi nghiệm của mọi $g_k$ nằm trong một tập đóng $F \subseteq \mathbb{C}$, thì mọi nghiệm của $g$ nằm trong $F$.
3. Nếu mọi nghiệm của mọi $g_k$ đều thực và $z_k$ liệt kê chúng theo thứ tự giảm dần, thì $z_k$ dần tới danh sách các nghiệm của $g$ theo thứ tự giảm dần.
:::

::: proof
Cho $h(t) = t^m + c_{m-1} t^{m-1} + \dots + c_0$ và $M = \max_i \lvert c_i \rvert$. Nếu $\lvert z \rvert > 1 + M$, thì
$$ \Big\lvert \sum_{i<m} c_i z^i \Big\rvert \le M \sum_{i<m} \lvert z \rvert^i = M \frac{\lvert z \rvert^m - 1}{\lvert z \rvert - 1} < \lvert z \rvert^m , $$
nên $h(z) \ne 0$. Các hệ số của các $g_k$ hội tụ, nên chúng bị chặn, và mọi nghiệm của mọi $g_k$ nằm trong cùng một hình tròn.

(1) Theo định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass-rn) trong $\mathbb{C}^m = \mathbb{R}^{2m}$, mỗi dãy con có một dãy con của nó hội tụ tới một $w \in \mathbb{C}^m$ nào đó. Dọc theo dãy con này, $g_k(t) = \prod_j (t - z_{k,j})$ với mỗi $t$, và vế phải dần tới $\prod_j (t - w_j)$. Vậy $g(t) = \prod_j (t - w_j)$, và theo tính duy nhất của phân tích thành nhân tử, các nghiệm của $g$, tính cả bội, là các $w_j$.

(2) Mỗi nghiệm của $g$ là một $w_j$ nào đó, tức là một giới hạn của các điểm của $F$.

(3) Cho $r$ là danh sách các nghiệm của $g$ theo thứ tự giảm dần. Theo (1), mọi dãy con của $(z_k)$ có một dãy con của nó với một giới hạn $w$. Các thành phần của mỗi $z_k$ giảm dần, nên các thành phần của $w$ cũng giảm dần, và $w$ liệt kê các nghiệm của $g$; vậy $w = r$. Nếu $z_k$ không dần tới $r$, thì có một dãy con luôn cách $r$ một khoảng ít nhất $\varepsilon > 0$, và điều này không thể xảy ra.
:::

Với một đa thức $p$ hyperbolic theo hướng $e$, áp dụng phần 3 cho $g_k(t) = (-1)^m p(x_k - t e) / p(e)$ với một dãy $x_k \to x$. Các hệ số của nó là các đa thức theo $x_k$. Vậy *mỗi trị riêng $\lambda_j$ là một hàm liên tục trên $\mathbb{R}^n$.*

::: definition def:hpbl-cone (Nón hyperbolic) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$. **Nón hyperbolic** của nó là
$$ \Lambda_+(p, e) = \{ x \in \mathbb{R}^n : \lambda_m(x) \ge 0 \} , $$
tập các điểm có mọi trị riêng đều $\ge 0$. Ta cũng viết $\Lambda_{++}(p, e) = \{ x : \lambda_m(x) > 0 \}$. Khi $p$ và $e$ đã rõ, ta viết $\Lambda_+$ và $\Lambda_{++}$.
:::

Theo @lem:hpbl-scaling, $s x \in \Lambda_+$ khi $x \in \Lambda_+$ và $s \ge 0$, nên $\Lambda_+$ là một nón, và $e \in \Lambda_{++}$. Vì $\lambda_m$ liên tục, $\Lambda_+$ đóng và $\Lambda_{++}$ mở. Với ba họ của @sec:hpbl-definition:

- với $x_1 \cdots x_n$ và $\mathbf{1}$, $\Lambda_+ = \mathbb{R}^n_+$ và $\Lambda_{++}$ là tập các $x$ có mọi $x_i > 0$;
- với dạng Lorentz, $\Lambda_+$ là nón Lorentz gồm các $(x, t)$ với $t \ge \lVert x \rVert$;
- với $\det$ trên $\mathbb{S}^d$ và $I$, $\Lambda_+ = \mathbb{S}^d_+$ và $\Lambda_{++}$ là tập các ma trận xác định dương.

Đây là ba nón của các quy hoạch nón trong Chương 8. Định lý tiếp theo nói rằng mọi nón hyperbolic đều lồi.

Chứng minh có bốn bước. Thứ nhất, $\Lambda_{++}$ là phần liên thông của $\{ p \ne 0 \}$ chứa $e$. Thứ hai, đẩy các nghiệm của $t \mapsto p(x - t a)$ ra khỏi trục thực, vào nửa mặt phẳng trên, và thấy rằng chúng không thể vượt qua trục thực. Thứ ba, tính hình sao đối với mọi điểm của $\Lambda_{++}$ cho tính lồi. Thứ tư, tính lồi cho tính lõm của $\lambda_m$.

::: theorem thm:hpbl-garding (Gårding) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, và cho $U = \{ x \in \mathbb{R}^n : p(x) \ne 0 \}$.

1. $\Lambda_{++}(p, e)$ là thành phần liên thông của $U$ chứa $e$.
2. Với mỗi $a \in \Lambda_{++}(p, e)$, $p$ hyperbolic theo hướng $a$, $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$ và $\Lambda_+(p, a) = \Lambda_+(p, e)$.
3. $\Lambda_+$ và $\Lambda_{++}$ là các nón lồi, $\Lambda_+$ là bao đóng của $\Lambda_{++}$, và $\Lambda_{++}$ là phần trong của $\Lambda_+$.
4. Hàm $\lambda_m$ lõm và $\lambda_m(s x) = s \lambda_m(x)$ với $s \ge 0$. Hàm $\lambda_1$ lồi.
:::

::: proof
*Bước 1.* Cho $C$ là thành phần liên thông của $U$ chứa $e$ (@def:mcon-component). Theo @eq:hpbl-factor, $p(x) \ne 0$ với $x \in \Lambda_{++}$, nên $\Lambda_{++} \subseteq U$. Với $x \in \Lambda_{++}$ và $0 \le \tau \le 1$, @lem:hpbl-scaling cho
$$ \lambda_m\big( (1 - \tau) x + \tau e \big) = (1 - \tau) \lambda_m(x) + \tau > 0 . $$ {#eq:hpbl-star}
Vậy đoạn $[x, e]$ nằm trong $\Lambda_{++}$. Đoạn này liên thông và chứa $e$, nên nó nằm trong $C$ (@thm:mcon-components), và $\Lambda_{++} \subseteq C$. Ngược lại, $\Lambda_{++}$ là tập mở. Nó cũng đóng tương đối trong $U$: nếu $x_k \in \Lambda_{++}$ và $x_k \to x \in U$, thì $\lambda_m(x) \ge 0$ do tính liên tục, và $\lambda_m(x) \ne 0$ vì $p(x) \ne 0$. Vì $U$ mở, $U \setminus \Lambda_{++}$ cũng mở. Vậy $C$ là hợp của hai tập mở rời nhau $C \cap \Lambda_{++}$ và $C \setminus \Lambda_{++}$, và tập thứ nhất chứa $e$. Vì $C$ liên thông, $C \setminus \Lambda_{++} = \emptyset$. Điều này chứng minh phần 1.

*Bước 2.* Cho $a \in \Lambda_{++}$. Khi đó $p(a) > 0$ theo @eq:hpbl-factor. Cố định $x \in \mathbb{R}^n$ và $s > 0$. Với $0 \le \tau \le 1$ đặt $a_\tau = (1 - \tau) e + \tau a$; điểm này nằm trong $\Lambda_{++}$ theo @eq:hpbl-star, nên $p(a_\tau) > 0$. Đặt
$$ g_\tau(t) = p(x + i s e - t a_\tau) , \qquad t \in \mathbb{C} . $$
Như trong @sec:hpbl-definition, $g_\tau$ có bậc $m$ với hệ số cao nhất $(-1)^m p(a_\tau) \ne 0$. Nó không có nghiệm thực: với $t$ thực, điểm $y = x - t a_\tau$ là thực, và @eq:hpbl-factor tại $-i s$ cho
$$ p(y + i s e) = p(e) \prod_{j=1}^m \big( \lambda_j(y) + i s \big) \ne 0 . $$
Tại $\tau = 0$, cùng đẳng thức đó cho $g_0(t) = p(e) \prod_j (\lambda_j(x) + i s - t)$, nên mọi nghiệm của $g_0$ nằm trong nửa mặt phẳng trên $\operatorname{Im} t > 0$ (@fig:hpbl-garding).

Cho $N(\tau)$ là số nghiệm của $g_\tau$, tính cả bội, trong nửa mặt phẳng dưới. Ta chứng minh rằng $N$ là hằng số gần mỗi $\tau$. Nếu không, có các $\tau_k \to \tau$ với $N(\tau_k) \ne N(\tau)$, và ta có thể giả sử $N(\tau_k) = N'$ với mọi $k$. Các hệ số của $g_\tau$ phụ thuộc liên tục vào $\tau$. Áp dụng @lem:hpbl-roots cho $g_{\tau_k}$ chia cho hệ số cao nhất của nó, với $N'$ nghiệm trong nửa mặt phẳng dưới được liệt kê trước. Qua giới hạn, $N'$ nghiệm của $g_\tau$ nằm trong $\operatorname{Im} t \le 0$ và các nghiệm còn lại nằm trong $\operatorname{Im} t \ge 0$. Không nghiệm nào của $g_\tau$ là thực, nên $N(\tau) = N'$, mâu thuẫn. Vậy mỗi tập $\{ \tau : N(\tau) = j \}$ mở trong $[0, 1]$. Các tập này rời nhau và phủ tập liên thông $[0, 1]$, nên $N$ là hằng số, và $N(1) = N(0) = 0$.

Vậy mọi nghiệm của $t \mapsto p(x + i s e - t a)$ nằm trong $\operatorname{Im} t \ge 0$, với mỗi $s > 0$. Cho $s \to 0$. Sau khi chia cho hệ số cao nhất $(-1)^m p(a)$, các hệ số hội tụ tới các hệ số của $t \mapsto p(x - t a)$. Theo @lem:hpbl-roots, phần 2, các nghiệm của $p(x - t a)$ nằm trong $\operatorname{Im} t \ge 0$. Nhưng đa thức này có hệ số thực, nên liên hợp phức của một nghiệm cũng là một nghiệm. Do đó mọi nghiệm của nó đều thực, và $p$ hyperbolic theo hướng $a$.

Theo phần 1 cho hướng $a$, $\Lambda_{++}(p, a)$ là thành phần liên thông của $U$ chứa $a$. Vì $a \in C$, thành phần này là $C$ (@thm:mcon-components). Vậy $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$.

*Bước 3.* Cho $x, y \in \Lambda_{++}$. Theo bước 2, $\Lambda_{++} = \Lambda_{++}(p, y)$, và theo @eq:hpbl-star cho hướng $y$, đoạn $[x, y]$ nằm trong nó. Vậy $\Lambda_{++}$ lồi, và nó là một nón theo @lem:hpbl-scaling. Tiếp theo, $\Lambda_+$ đóng và chứa $\Lambda_{++}$. Với $x \in \Lambda_+$ và $\varepsilon > 0$, $\lambda_m(x + \varepsilon e) = \lambda_m(x) + \varepsilon > 0$, và $x + \varepsilon e \to x$. Vậy $\Lambda_+$ là bao đóng của $\Lambda_{++}$. Nó lồi: nếu $x_k \to x$ và $y_k \to y$ với các dãy nằm trong $\Lambda_{++}$, thì $(1 - \tau) x_k + \tau y_k \to (1 - \tau) x + \tau y$. Tập mở $\Lambda_{++}$ nằm trong phần trong của $\Lambda_+$. Nếu $x$ là một điểm trong của $\Lambda_+$, thì $x - \varepsilon e \in \Lambda_+$ với một $\varepsilon > 0$ nhỏ, nên $\lambda_m(x) \ge \varepsilon > 0$. Điều này chứng minh phần 3. Bây giờ $\Lambda_+(p, a)$ là bao đóng của $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$, tức là $\Lambda_+(p, e)$; phần 2 được chứng minh xong.

*Bước 4.* Theo @lem:hpbl-scaling, $\lambda_m(x - t e) = \lambda_m(x) - t$, nên $\lambda_m(x) = \max \{ t : x - t e \in \Lambda_+ \}$. Với $x, y \in \mathbb{R}^n$, các điểm $x - \lambda_m(x) e$ và $y - \lambda_m(y) e$ nằm trong nón lồi $\Lambda_+$, nên tổng của chúng cũng vậy, và $\lambda_m(x + y) \ge \lambda_m(x) + \lambda_m(y)$. Cùng với $\lambda_m(s x) = s \lambda_m(x)$ với $s \ge 0$, ta được
$$ \lambda_m\big( (1 - \tau) x + \tau y \big) \ge (1 - \tau) \lambda_m(x) + \tau \lambda_m(y) . $$
Cuối cùng, $\lambda_1(x) = -\lambda_m(-x)$ theo @lem:hpbl-scaling với $s = -1$, nên $\lambda_1$ lồi.
:::

::: figure fig:hpbl-garding {fig=c17-hpbl-garding width=0.9}
Bước 2 của chứng minh. Các nghiệm của $g_\tau(t) = p(x + i s e - t a_\tau)$ bắt đầu tại $\lambda_j(x) + i s$ khi $\tau = 0$. Khi $\tau$ tăng, chúng di chuyển, nhưng không bao giờ chạm trục thực, nên chúng ở lại trong nửa mặt phẳng trên. Tại $s = 0$ chúng hạ xuống trục thực.
:::

Vậy trong @sec:hpbl-opening, miền bên trong lồi không phải do tình cờ: nó là $\Lambda_{++}$ của $P = \det(z I + x A + y B)$, cắt bởi mặt phẳng $z = 1$. Miền nằm trong ôvan ngoài là hợp của các mảnh của $\{ P \ne 0 \}$ và không phải là một nón hyperbolic.

::: remark rem:hpbl-lines (Đường thẳng trong nón)
Ta có $x \in \Lambda_+ \cap (-\Lambda_+)$ khi và chỉ khi $\lambda_m(x) \ge 0$ và $\lambda_m(-x) = -\lambda_1(x) \ge 0$, tức là khi $\lambda(x) = 0$. Một nón lồi đóng $K$ chứa một đường thẳng $\{ x + s v : s \in \mathbb{R} \}$ với $v \ne 0$ khi và chỉ khi $K \cap (-K) \ne \{0\}$: các điểm $(x \pm s v)/s$ nằm trong $K$ và dần tới $\pm v$. Với $p = x_1^2 - x_2^2 = (x_1 - x_2)(x_1 + x_2)$ trên $\mathbb{R}^3$ và $e = (1, 0, 0)$, nón $\{ x_1 \ge \lvert x_2 \rvert \}$ chứa trục $x_3$. @exr:hpbl-lineality chứng minh rằng các $v$ với $\lambda(v) = 0$ chính là các $v$ với $p(x + v) = p(x)$ với mọi $x$, và rằng chúng lập thành một không gian con [@garding1959, Theorem 3].
:::

::: check chk:hpbl-garding
(a) Điểm $(1, 1, -\frac15)$ có thuộc $\Lambda_{++}(e_2, \mathbf{1})$ trên $\mathbb{R}^3$ không? (b) Điểm $(x, t) = (1, 1, 1)$ có thuộc nón Lorentz không? Hãy dùng các trị riêng của nó. (c) Chứng minh rằng $-e \notin \Lambda_+$.
:::
