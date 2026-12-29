---
title: Hàm lồi trên $\mathbb{R}^n$
source: content/G26-convex-geometry/02-convex-bodies/02-cbod-functions.md
source_hash: "b88bb4f6"
translator: agent
reviewed_by: ""
---

Hàm tựa của một vật thể là một hàm lồi trên $\mathbb{R}^n$. Trước khi gặp nó, ta chứng minh bốn sự kiện về các hàm lồi nói chung. Trong mục này $U \subseteq \mathbb{R}^n$ là một tập lồi mở, và $f : U \to \mathbb{R}$ là lồi theo nghĩa của @def:convex-function-rn: $f((1 - \lambda) x + \lambda y) \le (1 - \lambda) f(x) + \lambda f(y)$ với $x, y \in U$ và $0 \le \lambda \le 1$. Các giá trị của $f$ là các số hữu hạn.

## Lipschitz trên các tập compact

::: theorem thm:cbod-lipschitz (Hàm lồi là Lipschitz địa phương) {lean="none: Mathlib có kết quả này dưới tên ConvexOn.locallyLipschitzOn"}
Cho $f$ là một hàm lồi trên một tập lồi mở $U \subseteq \mathbb{R}^n$, và cho $C \subseteq U$ là một tập compact. Khi đó có một số $L$ sao cho $|f(y) - f(z)| \le L |y - z|$ với mọi $y, z \in C$. Nói riêng, $f$ liên tục trên $U$.
:::

::: proof
*Bước 1: $f$ bị chặn trên ở gần mỗi điểm.* Cho $x \in U$, và chọn $\delta > 0$ với $Q = x + [-\delta, \delta]^n \subseteq U$. Trên một đoạn thẳng, $f$ không vượt quá giá trị lớn hơn trong hai giá trị của nó tại hai đầu mút. Cho $y \in Q$. Ta lần lượt dời từng tọa độ của $y$ đến $x_i - \delta$ hoặc đến $x_i + \delta$, tùy theo đầu mút nào cho giá trị lớn hơn của $f$. Không lần dời nào làm giảm $f$, và sau $n$ lần dời ta tới một đỉnh. Vậy $f(y) \le M$ trên $Q$, trong đó $M$ là giá trị lớn nhất của $f$ tại $2^n$ đỉnh.

*Bước 2: $f$ bị chặn dưới ở gần $x$.* Nếu $y \in Q$, thì $2x - y \in Q$, và $x$ là trung điểm của hai điểm này. Vậy $f(x) \le \frac12 f(y) + \frac12 f(2x - y) \le \frac12 f(y) + \frac12 M$, tức là $f(y) \ge 2 f(x) - M$. Do đó $|f| \le M_x$ trên $Q$ với một số $M_x$ nào đó.

*Bước 3: một cận Lipschitz trên một hình cầu nhỏ hơn.* Đặt $\rho = \delta/2$, để $B(x, 2\rho) \subseteq Q$. Cho $y \ne z$ nằm trong $B(x, \rho)$. Đặt $z' = z + \rho (z - y)/|z - y|$. Khi đó $z' \in B(x, 2\rho)$, và
$$ z = (1 - \lambda) y + \lambda z' \quad \text{với} \quad \lambda = \frac{|z - y|}{|z - y| + \rho} . $$
Tính lồi cho $f(z) - f(y) \le \lambda (f(z') - f(y)) \le \lambda \cdot 2 M_x \le (2 M_x/\rho) |z - y|$. Ta đổi vai trò của $y$ và $z$ và được $|f(z) - f(y)| \le L_x |z - y|$ trên $B(x, \rho)$ với $L_x = 2 M_x / \rho$.

*Bước 4: tập compact.* Viết $\rho_x$ cho bán kính ở Bước 3. Các hình cầu mở bán kính $\rho_x / 2$ tâm tại các điểm $x \in C$ phủ $C$, nên hữu hạn hình cầu trong số đó phủ $C$, chẳng hạn các hình cầu tâm $x_1, \dots, x_m$. Gọi $\eta$ là bán kính nhỏ nhất trong các bán kính $\rho_{x_j}/2$, gọi $L'$ là số lớn nhất trong các $L_{x_j}$, và gọi $M'$ là số lớn nhất trong các $M_{x_j}$. Lấy $y, z \in C$. Nếu $|y - z| < \eta$, thì $y$ cách một điểm $x_j$ nào đó không quá $\rho_{x_j}/2$, nên $y$ và $z$ nằm trong $B(x_j, \rho_{x_j})$, và $|f(y) - f(z)| \le L' |y - z|$. Nếu $|y - z| \ge \eta$, thì $|f(y) - f(z)| \le 2M' \le (2M'/\eta) |y - z|$. Vậy $L = \max(L', 2M'/\eta)$ thỏa mãn.
:::

Tập $U$ phải là tập mở. Trên $[0, 1]$, hàm $-\sqrt{x}$ lồi và liên tục, nhưng nó không Lipschitz ở gần $0$.

## Đạo hàm theo hướng

Hàm $f(x) = |x|$ không có đạo hàm tại $0$, nhưng $(f(tv) - f(0))/t = |v|$ với $t > 0$. Đạo hàm một phía này không tuyến tính theo $v$, nhưng nó dưới cộng tính và thuần nhất dương.

::: definition def:cbod-sublinear (Hàm dưới tuyến tính) {lean="none: Mathlib không có một tên riêng cho cặp điều kiện này trên một hàm thực"}
Một hàm $p : \mathbb{R}^n \to \mathbb{R}$ là một **hàm dưới tuyến tính trên $\mathbb{R}^n$** nếu $p(\lambda v) = \lambda p(v)$ với mọi $\lambda \ge 0$ và $p(v + w) \le p(v) + p(w)$ với mọi $v, w$.
:::

Điều kiện thứ nhất với $\lambda = 0$ cho $p(0) = 0$. Một hàm dưới tuyến tính là hàm lồi, vì $p((1 - \lambda) v + \lambda w) \le p((1 - \lambda) v) + p(\lambda w) = (1 - \lambda) p(v) + \lambda p(w)$. Mỗi hàm dưới tuyến tính thỏa $p(v) + p(-v) \ge p(0) = 0$.

::: proposition prop:cbod-directional (Đạo hàm theo hướng) {lean="none: Mathlib có trường hợp một biến, dưới tên ConvexOn.differentiableWithinAt_Ioi_of_mem_interior"}
Cho $f$ lồi trên tập lồi mở $U$, cho $x \in U$ và $v \in \mathbb{R}^n$. Khi đó:

1. Thương $(f(x + tv) - f(x))/t$ giảm khi $t > 0$ giảm, và giới hạn
   $$ f'(x; v) = \lim_{t \downarrow 0} \frac{f(x + tv) - f(x)}{t} $$
   tồn tại và là một số hữu hạn. Nói riêng, $f(x + tv) \ge f(x) + t f'(x; v)$ khi $t > 0$ và $x + tv \in U$.
2. Hàm $v \mapsto f'(x; v)$ là hàm dưới tuyến tính.
3. Nếu $f$ là Lipschitz với hằng số $L$ trên một hình cầu tâm $x$, thì $|f'(x; v)| \le L|v|$.
:::

::: proof

1. Hàm $g(t) = f(x + tv)$ lồi trên một khoảng mở $I$ chứa $0$. Theo bổ đề về ba dây cung (@lem:mvt-three-chords), hệ số góc $(g(t) - g(0))/t$ tăng theo $t$ trên $I \setminus \{0\}$. Vậy với $t > 0$ nó giảm khi $t \downarrow 0$, và nó luôn lớn hơn hoặc bằng hệ số góc $(g(0) - g(s))/(0 - s)$ với mỗi $s < 0$ cố định trong $I$. Một hàm giảm và bị chặn dưới có giới hạn hữu hạn. Bất đẳng thức chính là khẳng định rằng hệ số góc tại $t$ không nhỏ hơn giới hạn.
2. Với $\lambda > 0$ ta thế $t = s/\lambda$: $(f(x + t\lambda v) - f(x))/t = \lambda (f(x + s v) - f(x))/s$, và cả hai vế hội tụ khi $s \downarrow 0$. Với $\lambda = 0$ cả hai vế bằng $0$. Về tính dưới cộng tính, điểm $x + t(v + w)$ là trung điểm của $x + 2tv$ và $x + 2tw$, nên
   $$ \frac{f(x + t(v + w)) - f(x)}{t} \le \frac{f(x + 2tv) - f(x)}{2t} + \frac{f(x + 2tw) - f(x)}{2t} . $$
   Khi $t \downarrow 0$, điều này cho $f'(x; v + w) \le f'(x; v) + f'(x; w)$.
3. Với $t$ nhỏ, các thương có giá trị tuyệt đối không quá $L|v|$.
:::

## Dưới gradient

::: theorem thm:cbod-subgradient (Dưới gradient tồn tại) {lean="none: Mathlib không có dưới gradient"}
Cho $f$ lồi trên tập lồi mở $U$ và cho $x \in U$. Khi đó có một vectơ $a \in \mathbb{R}^n$ sao cho
$$ f(y) \ge f(x) + \langle a, y - x \rangle \quad \text{với mọi } y \in U . $$ {#eq:cbod-subgradient}
Mỗi vectơ như vậy thỏa $\langle a, v \rangle \le f'(x; v)$ với mọi $v$.
:::

Một vectơ $a$ như trong @eq:cbod-subgradient là một *dưới gradient* của $f$ tại $x$: đồ thị của hàm afin $y \mapsto f(x) + \langle a, y - x \rangle$ chạm vào đồ thị của $f$ tại $x$ và nằm phía dưới nó. Với $f(x) = |x|$ và $x = 0$, các dưới gradient là các vectơ $a$ với $|a| \le 1$. Điều ngược lại của khẳng định cuối cũng đúng. Nếu $\langle a, v \rangle \le f'(x; v)$ với mọi $v$, thì $f(y) - f(x) \ge f'(x; y - x) \ge \langle a, y - x \rangle$ theo @prop:cbod-directional.

::: proof
Đặt $E = \{(y, s) \in U \times \mathbb{R} : s \ge f(y)\}$, tập phía trên đồ thị. Nó là tập lồi. Điểm $(x, f(x))$ nằm trong $E$, nhưng các điểm $(x, f(x) - \epsilon)$ với $\epsilon > 0$ thì không, nên nó không phải là một điểm trong. Theo @thm:cvxh-support có $(b, \beta) \ne (0, 0)$ trong $\mathbb{R}^n \times \mathbb{R}$ sao cho
$$ \langle b, y \rangle + \beta s \le \langle b, x \rangle + \beta f(x) \quad \text{với mọi } (y, s) \in E . $$
Vì $s$ được phép lớn tùy ý, nên $\beta \le 0$. Nếu $\beta = 0$, thì $\langle b, y - x \rangle \le 0$ với mọi $y$ trong tập mở $U$, nên $b = 0$, điều này sai. Vậy $\beta < 0$. Ta lấy $s = f(y)$ và chia cho $-\beta$. Với $a = b/(-\beta)$, đây là @eq:cbod-subgradient. Để chứng minh khẳng định cuối, thay $y = x + tv$ vào @eq:cbod-subgradient, chia cho $t > 0$ và cho $t \downarrow 0$.
:::

## Đạo hàm hầu khắp nơi

Hàm $\max(|x_1|, |x_2|)$ trên $\mathbb{R}^2$ có đạo hàm ở ngoài hai đường chéo, và hai đường chéo lập thành một tập có độ đo không. Đây là bức tranh chung.

::: theorem thm:cbod-differentiable-ae (Đạo hàm hầu khắp nơi) {lean="none: Mathlib không có định lý này cho hàm lồi"}
Cho $f$ lồi trên tập lồi mở $U \subseteq \mathbb{R}^n$.

1. Nếu cả $n$ đạo hàm riêng của $f$ tồn tại tại $x \in U$, thì $f$ có đạo hàm tại $x$.
2. Tập các điểm của $U$ tại đó $f$ không có đạo hàm là một tập Borel có độ đo Lebesgue $0$.
:::

Kế hoạch của chứng minh có bốn bước.

- Tập $N_i$ nơi $\partial_i f$ không tồn tại là một tập Borel, vì các đạo hàm riêng một phía là giới hạn của các hàm liên tục.
- Mỗi đường thẳng song song với $e_i$ cắt $N_i$ theo một tập đếm được, nên $N_i$ là một tập có độ đo không theo định lý Tonelli.
- Tại nơi mọi đạo hàm riêng tồn tại, hàm dưới tuyến tính $f'(x; \cdot)$ tuyến tính trên các trục, nên nó tuyến tính.
- Một đạo hàm theo hướng tuyến tính là một đạo hàm, nhờ cận Lipschitz và tính compact của mặt cầu.

::: proof
*Bước 1.* Cố định $i$. Với $k \ge 1$, gọi $U_k$ là tập các $x \in U$ với $x \pm e_i/k \in U$. Nó là tập mở, và $U_k \subseteq U_{k+1}$ với hợp là $U$. Trên $U_k$ các hàm
$$ g_k(x) = k\big(f(x + e_i/k) - f(x)\big), \qquad \hat g_k(x) = k\big(f(x) - f(x - e_i/k)\big) $$
liên tục theo @thm:cbod-lipschitz. Theo @prop:cbod-directional, khi $k \to \infty$, $g_k(x)$ giảm tới $D^+(x) = f'(x; e_i)$ và $\hat g_k(x)$ tăng tới $D^-(x) = -f'(x; -e_i)$. Vậy với mỗi số $c$, các tập
$$ \{D^+ < c\} = \bigcup_k \{x \in U_k : g_k(x) < c\}, \qquad \{D^- > c\} = \bigcup_k \{x \in U_k : \hat g_k(x) > c\} $$
là tập mở, và $D^+$ và $D^-$ là các hàm Borel. Theo @prop:cbod-directional, $D^- \le D^+$, vì $f'(x; e_i) + f'(x; -e_i) \ge 0$. Tập nơi $\partial_i f$ không tồn tại là
$$ N_i = \{D^- < D^+\} = \bigcup_{c \in \mathbb{Q}} \big(\{D^- < c\} \cap \{D^+ > c\}\big) , $$
một tập Borel.

*Bước 2.* Cho $\ell$ là một đường thẳng song song với $e_i$ và cắt $U$. Khi đó $U \cap \ell$ là một khoảng mở, và $g(t) = f(y + t e_i)$ lồi trên đó. Theo bổ đề về ba dây cung, $g'_+(s) \le g'_-(t) \le g'_+(t)$ với $s < t$. Vậy các khoảng mở $(g'_-(t), g'_+(t))$ với các $t$ khác nhau rời nhau. Mỗi khoảng khác rỗng trong số đó chứa một số hữu tỉ, nên chỉ có đếm được các khoảng khác rỗng. Do đó $N_i \cap \ell$ đếm được, và nó có độ dài $0$. Ta viết các điểm của $\mathbb{R}^n$ dưới dạng $(y, t)$ với $t$ là tọa độ thứ $i$. Theo định lý Tonelli (@thm:fub-tonelli) áp dụng cho hàm chỉ thị của $N_i$, độ đo của $N_i$ là tích phân theo $y$ của độ dài lát cắt của $N_i$. Mọi độ dài này đều bằng $0$, nên $N_i$ là một tập có độ đo không.

*Bước 3.* Giả sử mọi đạo hàm riêng tồn tại tại $x$, và đặt $g = (\partial_1 f(x), \dots, \partial_n f(x))$ và $p = f'(x; \cdot)$. Khi đó $p(e_i) = g_i$ và $p(-e_i) = -g_i$, nên $p(v_i e_i) = v_i g_i$ với mỗi số thực $v_i$. Tính dưới cộng tính cho $p(v) \le \sum_i p(v_i e_i) = \langle g, v \rangle$, và cũng cho $p(-v) \le -\langle g, v \rangle$. Cùng với $p(v) + p(-v) \ge 0$ ta được $p(v) \ge \langle g, v \rangle$. Vậy $p(v) = \langle g, v \rangle$ với mọi $v$.

*Bước 4.* Theo @thm:cbod-lipschitz, $f$ là Lipschitz với một hằng số $L > 0$ trên một hình cầu $B(x, 2r) \subseteq U$ nào đó. Với $0 < t < r$ và $w \in S^{n-1}$ đặt $q_t(w) = (f(x + tw) - f(x))/t$. Khi đó $|q_t(w) - q_t(w')| \le L |w - w'|$, và $q_t(w) \ge \langle g, w \rangle$ theo @prop:cbod-directional và Bước 3. Cho $\epsilon > 0$. Do tính compact, có hữu hạn điểm $w_1, \dots, w_m$ của mặt cầu sao cho mỗi điểm của mặt cầu cách một $w_j$ nào đó một khoảng nhỏ hơn $\epsilon / L$. Vì $q_t(w_j)$ giảm tới $\langle g, w_j \rangle$, có $t_0 \in (0, r]$ sao cho $q_t(w_j) < \langle g, w_j \rangle + \epsilon$ với mọi $j$ và mọi $0 < t < t_0$. Cho $w \in S^{n-1}$ và chọn $j$ với $|w - w_j| < \epsilon/L$. Ta có $|g| \le L$ theo @prop:cbod-directional. Vậy với $t < t_0$
$$ 0 \le q_t(w) - \langle g, w \rangle \le |q_t(w) - q_t(w_j)| + \big(q_t(w_j) - \langle g, w_j \rangle\big) + |\langle g, w_j - w \rangle| < 3\epsilon . $$
Với $v = tw$, điều này nói rằng $|f(x + v) - f(x) - \langle g, v \rangle| < 3\epsilon |v|$ với $0 < |v| < t_0$. Vậy $f$ có đạo hàm $g$ tại $x$. Điều này chứng minh phần 1.

Để chứng minh phần 2, một hàm có đạo hàm tại $x$ thì có mọi đạo hàm riêng tại đó. Cùng với phần 1, tập các điểm không có đạo hàm là $N_1 \cup \dots \cup N_n$. Theo Bước 1 và Bước 2, nó là một tập Borel có độ đo không.
:::

Với $n = 1$, Bước 2 cho thấy một hàm lồi trên một khoảng mở có đạo hàm ở ngoài một tập đếm được. Theo @exr:cbod-c1, đạo hàm liên tục trên mỗi tập mở nơi nó tồn tại.

::: check chk:cbod-functions

1. Tìm một hằng số Lipschitz cho $f(x) = x^4$ trên $[-2, 2]$, và chứng minh rằng $f$ không Lipschitz trên $\mathbb{R}$.
2. Tính $f'(x; v)$ cho $f(x_1, x_2) = |x_1| + |x_2|$ tại $x = (0, 1)$, và tìm mọi dưới gradient tại đó.
3. Hàm $f(x_1, x_2) = |x_1| + |x_2|$ không có đạo hàm ở đâu? Kiểm tra rằng tập này có độ đo không.
4. Vì sao hàm $p(v) = |v_1| - |v_2|$ trên $\mathbb{R}^2$ không phải là hàm dưới tuyến tính?
:::
