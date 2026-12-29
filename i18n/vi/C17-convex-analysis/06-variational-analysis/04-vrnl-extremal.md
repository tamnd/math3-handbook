---
title: "Nguyên lý cực trị và các quy tắc tính"
source: content/C17-convex-analysis/06-variational-analysis/04-vrnl-extremal.md
source_hash: "938a3a9d"
translator: agent
reviewed_by: ""
---

Cho $A$ và $B$ là các hình tròn đơn vị đóng trong $\mathbb{R}^2$ với các tâm $(-1, 0)$ và $(1, 0)$. Chúng tiếp xúc nhau tại $0$, và chỉ cần đẩy nhẹ $A$ sang trái là chúng rời nhau. Vectơ $v = (1, 0)$ là pháp tuyến của $A$ tại $0$, còn $-v$ là pháp tuyến của $B$. Nguyên lý cực trị nói rằng điều này xảy ra với mọi cặp tập đóng mà một phép đẩy nhỏ tách rời ở gần một điểm chung, với các pháp tuyến giới hạn thay cho các pháp tuyến lồi. Cùng phương pháp phạt ấy sau đó cho một quy tắc tổng mờ (fuzzy sum rule). Từ quy tắc này ta có quy tắc tổng cho dưới gradient giới hạn, một bất đẳng thức giá trị trung bình, và mối liên hệ giữa $\partial_L f$ và $\partial_C f$.

Ta làm việc trong $\mathbb{R}^n$ như ở @sec:vrnl-normals. Một hàm nửa liên tục dưới đạt cực tiểu trên một tập compact khác rỗng $K$ nếu nó hữu hạn tại ít nhất một điểm của tập đó. Cho $m$ là cận dưới đúng trên $K$ và $f(u_k) \to m$ với $u_k \in K$. Theo @thm:bolzano-weierstrass-rn, một dãy con dần tới một $u \in K$, và $f(u) \le \liminf f(u_k) = m$, nên $m$ hữu hạn và $f(u) = m$.

## Điểm cực trị

::: definition def:vrnl-locally-extremal (Điểm cực trị địa phương) {lean="none: Mathlib không có cặp tập cực trị"}
Cho $A, B \subseteq \mathbb{R}^n$ đóng và $x \in A \cap B$. Điểm $x$ là một điểm cực trị địa phương của cặp $\{ A, B \}$ nếu có $r > 0$ và các vectơ $a_k \to 0$ sao cho
$$ (A - a_k) \cap B \cap \overline{B}(x, r) = \varnothing \qquad \text{với mọi } k . $$
:::

Với hai hình tròn, $a_k = (1/k, 0)$ dời $A$ sang trái, và $(A - a_k) \cap B = \varnothing$.

::: theorem thm:vrnl-extremal (Nguyên lý cực trị) {lean="none: Mathlib không có nón pháp tuyến giới hạn của một tập"}
Cho $A, B \subseteq \mathbb{R}^n$ đóng, và cho $x$ là một điểm cực trị địa phương của $\{ A, B \}$. Khi đó có $v \in \mathbb{R}^n$ với
$$ \lVert v \rVert = 1 , \qquad v \in N_A(x) , \qquad -v \in N_B(x) . $$
:::

Đây là **nguyên lý cực trị cho các tập đóng**. Chứng minh gồm bốn bước. Ta lấy cực tiểu khoảng cách giữa $a - a_k$ và $b$ trên các $a \in A$ và $b \in B$ ở gần $x$, với một số hạng phạt nhỏ giữ các điểm cực tiểu ở gần $x$. Sau phép đẩy, các điểm cực tiểu không trùng nhau, nên khoảng cách trơn tại đó. Quy tắc Fermat cho các pháp tuyến Fréchet tại các điểm cực tiểu, và chúng gần như là hai vectơ đơn vị đối nhau. Một giới hạn của chúng cho $v$.

::: proof
Đặt $U = \overline{B}(x, r)$. Với mỗi $k$, đặt
$$ \varphi_k(a, b) = \lVert a - b - a_k \rVert + \lVert a - x \rVert^2 + \lVert b - x \rVert^2 . $$
Tập $(A \cap U) \times (B \cap U)$ compact và chứa $(x, x)$, còn $\varphi_k$ liên tục. Cho $(y_k, z_k)$ là một điểm cực tiểu. Khi đó $\varphi_k(y_k, z_k) \le \varphi_k(x, x) = \lVert a_k \rVert$, nên $\lVert y_k - x \rVert^2 \le \lVert a_k \rVert$ và $\lVert z_k - x \rVert^2 \le \lVert a_k \rVert$. Cả hai điểm dần tới $x$, và với $k$ lớn chúng nằm trong hình cầu mở $B(x, r)$.

Nếu $y_k - a_k = z_k$, thì $z_k \in (A - a_k) \cap B \cap U$, một tập rỗng. Vậy $e_k = y_k - z_k - a_k \ne 0$, và chuẩn thuộc lớp $C^1$ ở gần $e_k$ với gradient $w_k = e_k / \lVert e_k \rVert$, một vectơ đơn vị.

Cố định một $k$ lớn. Gần $y_k$, mọi điểm của $A$ đều thuộc $U$, nên $y_k$ là một điểm cực tiểu địa phương của
$$ a \mapsto \lVert a - z_k - a_k \rVert + \lVert a - x \rVert^2 + \iota_A(a) . $$
Theo phần 4 của @prop:vrnl-limiting-subgradients, $0$ là một dưới gradient Fréchet của hàm này tại $y_k$. Theo @lem:vrnl-smooth-sum và phần 3 của @prop:vrnl-limiting-subgradients,
$$ v_k = -w_k - 2 (y_k - x) \in \hat N_A(y_k) . $$
Tương tự, $z_k$ là một điểm cực tiểu địa phương của $b \mapsto \lVert y_k - b - a_k \rVert + \lVert b - x \rVert^2 + \iota_B(b)$. Gradient của số hạng đầu tại $z_k$ là $-w_k$, nên
$$ u_k = w_k - 2 (z_k - x) \in \hat N_B(z_k) . $$
Các vectơ đơn vị $w_k$ có một dãy con hội tụ, $w_k \to w$ với $\lVert w \rVert = 1$. Đặt $v = -w$. Dọc theo dãy con này, $v_k \to v$ với $y_k \to x$ trong $A$, và $u_k \to -v$ với $z_k \to x$ trong $B$. Theo @def:vrnl-limiting-normal-cone, $v \in N_A(x)$ và $-v \in N_B(x)$.
:::

Với các tập lồi đóng, định lý này là định lý tách. Cho $A$ và $B$ đóng và lồi với $x \in A \cap B$. Nếu $x$ là điểm cực trị địa phương, thì theo phần 5 của @prop:vrnl-limiting-subgradients, $v$ là một vectơ của nón pháp tuyến lồi, và
$$ \langle v, a \rangle \le \langle v, x \rangle \le \langle v, b \rangle \qquad \text{với mọi } a \in A, \ b \in B . $$
Ngược lại, nếu một vectơ đơn vị $v$ thỏa mãn các bất đẳng thức này, thì $a_k = v / k$ dùng được. Một điểm $a - v/k$ có $\langle v, a - v/k \rangle \le \langle v, x \rangle - 1/k < \langle v, b \rangle$, nên $(A - a_k) \cap B = \varnothing$. Vậy với các tập lồi, $x$ là điểm cực trị địa phương khi và chỉ khi có một siêu phẳng qua $x$ tách $A$ và $B$. @fig:vrnl-extremal cho thấy điều này với hai hình tròn.

::: figure fig:vrnl-extremal {fig=c17-vrnl-extremal width=0.8}
Trái: các hình tròn $A$ và $B$ tiếp xúc nhau tại $0$. Pháp tuyến đơn vị $v = (1, 0)$ của $A$ và pháp tuyến $-v$ của $B$ có hướng ngược nhau. Phải: hình tròn đã dời $A - a_k$ với $a_k = (0.3, 0)$ (nét đứt) không cắt $B$.
:::

Các nón giới hạn là cần thiết. Cho $A = \mathbb{R}^2 \setminus (0, \infty)^2$, góc lõm của @sec:vrnl-normals, và $B = [0, \infty)^2$. Với $a_k = (1/k, 1/k)$, tập $A - a_k = \mathbb{R}^2 \setminus (-1/k, \infty)^2$ không cắt $B$, nên $0$ là điểm cực trị địa phương. Nhưng $\hat N_A(0) = \{ 0 \}$, nên không pháp tuyến Fréchet nào dùng được. Pháp tuyến giới hạn $v = (1, 0) \in N_A(0)$ thì dùng được, vì $-v \in N_B(0) = (-\infty, 0]^2$.

Hai trục $A = \mathbb{R} \times \{ 0 \}$ và $B = \{ 0 \} \times \mathbb{R}$ không nhận $0$ làm điểm cực trị địa phương. Với mỗi $a \in \mathbb{R}^2$, tập $(A - a) \cap B$ là điểm $(0, -a_2)$, và điểm này nằm trong mọi hình cầu quanh $0$ khi $a$ đủ nhỏ. Các nón phù hợp với điều đó: $N_A(0) = \{ 0 \} \times \mathbb{R}$ và $N_B(0) = \mathbb{R} \times \{ 0 \}$, nên $v \in N_A(0)$ và $-v \in N_B(0)$ buộc $v = 0$.

## Quy tắc tổng

Quy tắc tổng cho dưới gradient giới hạn dựa trên một quy tắc mờ cho dưới gradient Fréchet. Ta chứng minh quy tắc mờ bằng cách lấy cực tiểu trực tiếp, không dùng nguyên lý cực trị.

::: lemma lem:vrnl-fuzzy-sum (Quy tắc tổng mờ) {lean="none: Mathlib không có dưới vi phân Fréchet"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ nửa liên tục dưới, $x \in \operatorname{dom} f$, và cho $g \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz với hằng số $L$ trên $\overline{B}(x, \delta_0)$. Cho $v \in \hat\partial (f + g)(x)$ và $\varepsilon > 0$. Khi đó có $u, w \in B(x, \varepsilon)$, $v_1 \in \hat\partial f(u)$ và $v_2 \in \hat\partial g(w)$ với $\lvert f(u) - f(x) \rvert < \varepsilon$ và $\lVert v_1 + v_2 - v \rVert < \varepsilon$.
:::

::: proof
Đặt $F(u) = f(u) - \langle v, u - x \rangle$, nên $0 \in \hat\partial (F + g)(x)$ theo @lem:vrnl-smooth-sum, và đặt $s = F(x) + g(x)$. Đặt $\eta = \varepsilon / 5$. Chọn $\delta \in (0, \delta_0]$ với $\delta (1 + L + \lVert v \rVert + \eta) < \varepsilon$ và
$$ F(u) + g(u) \ge s - \eta \lVert u - x \rVert \qquad \text{với } u \in \overline{B}(x, \delta) . $$
Đặt $c = 4 \eta / \delta$. Với $j = 1, 2, \ldots$, cho $(u_j, w_j)$ là một điểm cực tiểu của hàm nửa liên tục dưới
$$ \Phi_j(u, w) = F(u) + g(w) + j \lVert u - w \rVert^2 + c \lVert u - x \rVert^2 $$
trên $\overline{B}(x, \delta)^2$. Đặt $\rho_j = \lVert u_j - x \rVert$ và $t_j = \lVert u_j - w_j \rVert$. Từ $\Phi_j(u_j, w_j) \le \Phi_j(x, x) = s$ và $g(w_j) \ge g(u_j) - L t_j$, ta được
$$ j t_j^2 - L t_j + c \rho_j^2 - \eta \rho_j \le 0 . $$ {#eq:vrnl-fuzzy}
Vì $j t^2 - L t \ge -L^2 / (4 j)$, @eq:vrnl-fuzzy cho $\rho_j (c \rho_j - \eta) \le L^2 / (4 j)$. Nếu $\rho_j \ge \delta / 2$, thì $c \rho_j - \eta \ge \eta$ và $\rho_j \le L^2 / (4 j \eta)$, điều này sai với $j$ lớn. Vậy $\rho_j < \delta / 2$ với $j$ lớn. Ngoài ra @eq:vrnl-fuzzy cho $j t_j^2 \le L t_j + \eta \rho_j \le (2 L + \eta) \delta$, nên $t_j \to 0$. Cố định $j$ đủ lớn để $\rho_j < \delta / 2$ và $t_j < \delta / 2$. Khi đó $u_j$ và $w_j$ là các điểm trong của $\overline{B}(x, \delta)$.

Điểm $u_j$ là một điểm cực tiểu địa phương của $u \mapsto F(u) + j \lVert u - w_j \rVert^2 + c \lVert u - x \rVert^2$, và $w_j$ là một điểm cực tiểu địa phương của $w \mapsto g(w) + j \lVert u_j - w \rVert^2$. Quy tắc Fermat và @lem:vrnl-smooth-sum cho
$$ v_1 = v - 2 j (u_j - w_j) - 2 c (u_j - x) \in \hat\partial f(u_j) , \qquad v_2 = 2 j (u_j - w_j) \in \hat\partial g(w_j) . $$
Khi đó $\lVert v_1 + v_2 - v \rVert = 2 c \rho_j < c \delta = 4 \eta < \varepsilon$. Với các giá trị, $F(u_j) \le s - g(w_j) \le F(x) + L \lVert w_j - x \rVert \le F(x) + L \delta$, và $F(u_j) \ge s - \eta \rho_j - g(u_j) \ge F(x) - (L + \eta) \delta$. Vì $f(u_j) = F(u_j) + \langle v, u_j - x \rangle$, ta được $\lvert f(u_j) - f(x) \rvert \le (L + \eta + \lVert v \rVert) \delta < \varepsilon$. Lấy $u = u_j$ và $w = w_j$, cả hai đều thuộc $B(x, \delta) \subseteq B(x, \varepsilon)$.
:::

::: theorem thm:vrnl-sum-rule (Quy tắc tổng cho dưới gradient giới hạn) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ nửa liên tục dưới, $x \in \operatorname{dom} f$, và cho $g \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz ở gần $x$. Khi đó
$$ \partial_L (f + g)(x) \subseteq \partial_L f(x) + \partial_L g(x) . $$
:::

::: proof
Hàm $f + g$ nửa liên tục dưới ở gần $x$, vì $g$ liên tục ở đó. Cho $g$ là $L$-Lipschitz trên $\overline{B}(x, 2 \delta_0)$. Cho $v \in \partial_L (f + g)(x)$. Theo phần 1 của @prop:vrnl-limiting-subgradients, có $x_k \to x$ và $v^k \in \hat\partial (f + g)(x_k)$ với $v^k \to v$ và $(f + g)(x_k) \to (f + g)(x)$. Vì $g$ liên tục, $f(x_k) \to f(x)$. Với $k$ lớn, $g$ là $L$-Lipschitz trên $\overline{B}(x_k, \delta_0)$, và @lem:vrnl-fuzzy-sum với $\varepsilon = 1/k$ cho $u_k, w_k \in B(x_k, 1/k)$, $v_1^k \in \hat\partial f(u_k)$ và $v_2^k \in \hat\partial g(w_k)$ với $\lvert f(u_k) - f(x_k) \rvert < 1/k$ và $\lVert v_1^k + v_2^k - v^k \rVert < 1/k$.

Chứng minh phần 6 của @prop:vrnl-limiting-subgradients cho $\lVert v_2^k \rVert \le L$. Vậy một dãy con có $v_2^k \to v_2$. Vì $w_k \to x$ và $g(w_k) \to g(x)$, phần 1 cho $v_2 \in \partial_L g(x)$. Dọc theo dãy con này, $v_1^k \to v - v_2$, $u_k \to x$ và $f(u_k) \to f(x)$, nên $v - v_2 \in \partial_L f(x)$.
:::

Cận $\lVert v_2^k \rVert \le L$ là chỗ ta dùng tính chất Lipschitz của $g$. Không có tính chất đó, $v_1^k$ và $v_2^k$ có thể lớn lên theo hai hướng ngược nhau, và hướng của chúng sẽ dần tới các pháp tuyến nằm ngang của các trên đồ thị. Theo @sec:vrnl-normals, một hàm Lipschitz không có pháp tuyến nào như vậy. Quy tắc này không đúng với $f = \sqrt{\lvert \cdot \rvert}$ và $g = -\sqrt{\lvert \cdot \rvert}$ trên $\mathbb{R}$, trong đó $g$ liên tục nhưng không Lipschitz. Ở đây $f + g = 0$ có $\partial_L (f + g)(0) = \{ 0 \}$, còn $\partial_L g(0) = \varnothing$ theo @sec:vrnl-normals.

Với $f$ lồi, chính thường, nửa liên tục dưới và $g$ lồi hữu hạn, hàm $g$ Lipschitz địa phương theo @thm:lcvf-lipschitz. Khi đó phần 5 của @prop:vrnl-limiting-subgradients biến định lý thành $\partial (f + g)(x) \subseteq \partial f(x) + \partial g(x)$, nửa khó của @thm:cvsd-sum-rule.

## Dưới gradient giới hạn và dưới gradient Clarke

::: lemma lem:vrnl-mean-value (Bất đẳng thức giá trị trung bình) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz với hằng số $L$ trên một tập mở $W$ chứa đoạn $[a, b]$, với $a \ne b$. Đặt $d = b - a$.

1. Với mỗi $\varepsilon > 0$, có $c$ với $\operatorname{dist}(c, [a, b]) < \varepsilon$ và $\xi \in \hat\partial f(c)$ với $\langle \xi, d \rangle \ge f(b) - f(a) - \varepsilon$.
2. Có $c \in [a, b]$ và $\xi \in \partial_L f(c)$ với $\langle \xi, d \rangle \ge f(b) - f(a)$.
:::

::: proof
1. Đặt $r = f(b) - f(a)$, $\ell(u) = -r \langle d, u - a \rangle / \lVert d \rVert^2$ và $S = [a, b]$. Tại $a + \tau d$, hàm $f + \ell$ nhận giá trị $g(\tau) = f(a + \tau d) - r \tau$, và $g(0) = g(1) = f(a)$. Hàm liên tục $g$ đạt cực tiểu trên $[0, 1]$, và vì $g(0) = g(1)$, nó đạt cực tiểu tại một $\tau^* < 1$ nào đó. Vậy $u^* = a + \tau^* d \ne b$ là một điểm cực tiểu toàn cục của $\iota_S + (f + \ell)$, và $0 \in \hat\partial (\iota_S + f + \ell)(u^*)$. Hàm $f + \ell$ Lipschitz ở gần $u^*$. Cho $\varepsilon' > 0$ nhỏ hơn $\varepsilon$, $\varepsilon / \lVert d \rVert$ và $\lVert b - u^* \rVert$. @lem:vrnl-fuzzy-sum với $\iota_S$ và $f + \ell$ cho $u, c \in B(u^*, \varepsilon')$, $\zeta \in \hat\partial \iota_S(u)$ và $\xi' \in \hat\partial (f + \ell)(c)$ với $\lvert \iota_S(u) \rvert < \varepsilon'$ và $\lVert \zeta + \xi' \rVert < \varepsilon'$. Vậy $u \in S$, và $u \ne b$. Theo phần 3 của @prop:vrnl-limiting-subgradients, $\zeta \in \hat N_S(u)$, và phần 5 cho $\langle \zeta, u' - u \rangle \le 0$ với $u' \in S$. Điểm $u + t d$ thuộc $S$ với $t > 0$ nhỏ, nên $\langle \zeta, d \rangle \le 0$. Theo @lem:vrnl-smooth-sum, $\xi = \xi' + r d / \lVert d \rVert^2 \in \hat\partial f(c)$. Khi đó
$$ \langle \xi, d \rangle - r = \langle \xi', d \rangle = \langle \xi' + \zeta, d \rangle - \langle \zeta, d \rangle \ge - \varepsilon' \lVert d \rVert > - \varepsilon . $$
Ngoài ra $\operatorname{dist}(c, S) \le \lVert c - u^* \rVert < \varepsilon$.

2. Tập $S$ compact, nên có $\rho > 0$ sao cho $B(u, 2 \rho) \subseteq W$ với mọi $u \in S$. Phần 1 với $\varepsilon = 1/k < \rho$ cho $c_k$ và $\xi_k \in \hat\partial f(c_k)$ với $\langle \xi_k, d \rangle \ge r - 1/k$. Hàm $f$ là $L$-Lipschitz trên $B(c_k, \rho)$, nên $\lVert \xi_k \rVert \le L$ theo chứng minh phần 6 của @prop:vrnl-limiting-subgradients. Một dãy con có $c_k \to c \in S$ và $\xi_k \to \xi$. Vì $f$ liên tục, $f(c_k) \to f(c)$, và phần 1 của mệnh đề đó cho $\xi \in \partial_L f(c)$ với $\langle \xi, d \rangle \ge r$.
:::

::: theorem thm:vrnl-clarke-hull (Dưới gradient Clarke từ dưới gradient giới hạn) {lean="none: Mathlib không có dưới vi phân giới hạn hay dưới vi phân Clarke"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz ở gần $x$. Khi đó $\partial_L f(x)$ khác rỗng và compact,
$$ f^\circ(x; v) = \max_{\xi \in \partial_L f(x)} \langle v, \xi \rangle \qquad \text{với mọi } v \in \mathbb{R}^n , $$
và $\partial_C f(x) = \operatorname{conv} \partial_L f(x)$.
:::

::: proof
Cho $f$ là $L$-Lipschitz trên $B(x, 2 \rho)$. Tập $\partial_L f(x)$ đóng theo phần 2 của @prop:vrnl-limiting-subgradients và bị chặn theo phần 6, nên nó compact.

Trước hết, $\partial_L f(x) \subseteq \partial_C f(x)$. Cho $y \in B(x, \rho)$ và $\xi \in \hat\partial f(y)$. Với mỗi $v$, định nghĩa của $\hat\partial f(y)$ cho $\langle v, \xi \rangle \le \liminf_{t \downarrow 0} (f(y + t v) - f(y))/t \le f^\circ(y; v)$. Vậy $\hat\partial f(y) \subseteq \partial_C f(y)$. Mỗi $\xi \in \partial_L f(x)$ là giới hạn của các $\xi_k \in \hat\partial f(y_k)$ như vậy với $y_k \to x$, nên $\xi \in \partial_C f(x)$ theo phần 4 của @prop:vrnl-clarke-properties. Khi đó phần 3 của mệnh đề ấy cho $\langle v, \xi \rangle \le f^\circ(x; v)$ với $\xi \in \partial_L f(x)$.

Tiếp theo, cố định $v \ne 0$. Chọn $y_k \to x$ và $t_k \downarrow 0$ với $(f(y_k + t_k v) - f(y_k))/t_k \to f^\circ(x; v)$. Phần 2 của @lem:vrnl-mean-value trên $[y_k, y_k + t_k v]$ cho $c_k$ trên đoạn này và $\xi_k \in \partial_L f(c_k)$ với $t_k \langle v, \xi_k \rangle \ge f(y_k + t_k v) - f(y_k)$. Khi đó $c_k \to x$, và $\lVert \xi_k \rVert \le L$ với $k$ lớn theo phần 6 của @prop:vrnl-limiting-subgradients. Một dãy con có $\xi_k \to \xi$, và $\xi \in \partial_L f(x)$ theo phần 2 của mệnh đề đó, vì $f$ liên tục. Vậy $\langle v, \xi \rangle \ge f^\circ(x; v)$. Điều này chứng tỏ rằng $\partial_L f(x) \ne \varnothing$ và cho công thức với $v \ne 0$. Với $v = 0$, cả hai vế đều bằng $0$.

Cuối cùng, $K = \operatorname{conv} \partial_L f(x)$ compact. Theo @thm:cvxs-caratheodory, nó là ảnh của tập compact $\Delta_n \times \partial_L f(x)^{n+1}$ qua một ánh xạ liên tục, trong đó $\Delta_n$ là tập các bộ trọng số $\lambda \in \mathbb{R}^{n+1}_+$ có tổng bằng $1$. Ngoài ra $K \subseteq \partial_C f(x)$, vì $\partial_C f(x)$ lồi. Giả sử có $\xi \in \partial_C f(x) \setminus K$. Theo @thm:cvxs-separation, có $a$ với $\langle a, \xi \rangle > \max_K \langle a, \cdot \rangle = f^\circ(x; a)$. Điều này mâu thuẫn với $\xi \in \partial_C f(x)$. Vậy $\partial_C f(x) = K$.
:::

Với hàm ở đầu chương $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$, @sec:vrnl-opening đã tìm được $\partial_L f(0) = [-1, 1] \times \{ -1, 1 \}$. Bao lồi của nó là $[-1, 1]^2 = \partial_C f(0)$, và giá trị lớn nhất của $\xi_1 v_1 + \xi_2 v_2$ trên $\partial_L f(0)$ là $\lvert v_1 \rvert + \lvert v_2 \rvert = f^\circ(0; v)$. Bao lồi làm mất thông tin $\xi_2 = \pm 1$, và cùng với nó là sự kiện $0$ không phải là một điểm cực tiểu địa phương. Không có tính chất Lipschitz thì định lý không còn đúng: với $f = -\sqrt{\lvert \cdot \rvert}$, ta có $\partial_L f(0) = \varnothing$.

::: check chk:vrnl-extremal
1. Cho $A = \{ x \in \mathbb{R}^2 : x_2 \le 0 \}$ và $B = \{ x : x_2 \ge x_1^2 \}$. Chứng tỏ rằng $0$ là một điểm cực trị địa phương của $\{ A, B \}$, và tìm vectơ $v$ của @thm:vrnl-extremal.
2. Cho $f = \iota_{[0, \infty)}$ và $g(x) = \lvert x \rvert$ trên $\mathbb{R}$. Tính cả hai vế của @thm:vrnl-sum-rule tại $0$.
3. Vì sao $\varphi_k$ trong chứng minh của @thm:vrnl-extremal chứa các số hạng $\lVert a - x \rVert^2 + \lVert b - x \rVert^2$?
:::
