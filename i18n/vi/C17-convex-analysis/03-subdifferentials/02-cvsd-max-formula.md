---
title: "Dưới gradient và công thức max"
source: content/C17-convex-analysis/03-subdifferentials/02-cvsd-max-formula.md
source_hash: "a7f8273f"
translator: agent
reviewed_by: ""
---

Hàm $\lvert t \rvert$ trên $\mathbb{R}$ không có đạo hàm tại $0$, nhưng mỗi đường thẳng $s t$ với $\lvert s \rvert \le 1$ nằm dưới đồ thị của nó và chạm đồ thị tại $0$. Tập các độ dốc này thay thế cho đạo hàm. Mục này định nghĩa tập đó trên một không gian lồi địa phương, và chứng tỏ rằng tính liên tục tại một điểm cho một tập độ dốc compact không rỗng và một công thức cho các đạo hàm một phía.

## Dưới vi phân

::: definition def:cvsd-subdifferential (Dưới vi phân) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian lồi địa phương"}
Cho $X$ là một không gian lồi địa phương, cho $f \colon X \to (-\infty, +\infty]$, và cho $x \in \operatorname{dom} f$. Một [[subgradient|dưới gradient]] của $f$ tại $x$ là một $y \in X^*$ với
$$ f(u) \ge f(x) + \langle u - x, y \rangle \qquad \text{với mọi } u \in X . $$ {#eq:cvsd-subgradient}
[[subdifferential|Dưới vi phân]] $\partial f(x)$ là tập các $y$ này. Với $x \notin \operatorname{dom} f$ ta đặt $\partial f(x) = \emptyset$, và $\operatorname{dom} \partial f = \{ x : \partial f(x) \ne \emptyset \}$.
:::

Với mỗi $u$, điều kiện @eq:cvsd-subgradient xác định một nửa không gian đóng yếu-sao của $X^*$, hoặc cả $X^*$ khi $f(u) = +\infty$. Vậy $\partial f(x)$ lồi và đóng yếu-sao. Theo @eq:cvsd-subgradient, $x$ là một điểm cực tiểu của $f$ khi và chỉ khi $0 \in \partial f(x)$.

Với một tập lồi $C$ và $x \in C$, tập $\partial \iota_C(x)$ là [[normal-cone|nón pháp tuyến]] $N_C(x) = \{ y : \langle u - x, y \rangle \le 0 \text{ với mọi } u \in C \}$.

::: example ex:cvsd-norm (Dưới vi phân của một chuẩn)
Cho $X$ là một không gian định chuẩn. Khi đó $\partial \lVert \cdot \rVert (0) = \overline{B}_{X^*}$, và với $x \ne 0$
$$ \partial \lVert \cdot \rVert (x) = \{ y \in X^* : \lVert y \rVert = 1 , \ \langle x, y \rangle = \lVert x \rVert \} . $$ {#eq:cvsd-norm}
Tại $x = 0$, điều kiện là $\lVert u \rVert \ge \langle u, y \rangle$ với mọi $u$, tức là $\lVert y \rVert \le 1$. Cho $x \ne 0$. Nếu $\lVert y \rVert \le 1$ và $\langle x, y \rangle = \lVert x \rVert$, thì $\lVert x \rVert + \langle u - x, y \rangle = \langle u, y \rangle \le \lVert u \rVert$. Ngược lại, cho $y \in \partial \lVert \cdot \rVert(x)$. Các điểm thử $u = 0$ và $u = 2x$ cho $\langle x, y \rangle \ge \lVert x \rVert$ và $\langle x, y \rangle \le \lVert x \rVert$. Khi đó $u = x + w$ cho $\langle w, y \rangle \le \lVert x + w \rVert - \lVert x \rVert \le \lVert w \rVert$, nên $\lVert y \rVert \le 1$, và $\langle x, y \rangle = \lVert x \rVert$ cho $\lVert y \rVert = 1$. Theo @thm:hahn-norming, tập @eq:cvsd-norm không rỗng.
:::

## Đạo hàm theo hướng

Cho $f$ lồi, $x \in \operatorname{dom} f$ và $d \in X$. Với $0 < s < t$, điểm $x + s d$ là tổ hợp lồi $(1 - \frac st) x + \frac st (x + t d)$, nên
$$ \frac{f(x + s d) - f(x)}{s} \le \frac{f(x + t d) - f(x)}{t} . $$ {#eq:cvsd-quotients}
Các tỉ sai phân giảm khi $t \downarrow 0$, và đạo hàm một phía theo hướng
$$ f'(x; d) = \lim_{t \downarrow 0} \frac{f(x + t d) - f(x)}{t} = \inf_{t > 0} \frac{f(x + t d) - f(x)}{t} $$
tồn tại trong $[-\infty, +\infty]$. Nó thuần nhất dương theo $d$. Theo @eq:cvsd-subgradient, một $y \in X^*$ thuộc $\partial f(x)$ khi và chỉ khi $\langle d, y \rangle \le f'(x; d)$ với mọi $d$: để có chiều thứ nhất, ta lấy giới hạn, còn để có chiều kia, ta lấy $t = 1$ trong infimum.

## Công thức max

::: theorem thm:cvsd-max-formula (Công thức max) {lean="none: Mathlib không có dưới vi phân trên một không gian định chuẩn; bước Hahn-Banach của nó là exists_extension_of_le_sublinear"}
Cho $X$ là một không gian định chuẩn, và cho $f \colon X \to (-\infty, +\infty]$ lồi, hữu hạn tại $x$ và liên tục tại $x$. Khi đó:

1. Tồn tại $r > 0$ và $L \ge 0$ sao cho $f$ hữu hạn trên $B(x, r)$ và $L$-Lipschitz trên đó.
2. Hàm $p(d) = f'(x; d)$ hữu hạn, dưới tuyến tính, và $\lvert p(d) \rvert \le L \lVert d \rVert$.
3. $\partial f(x)$ không rỗng, lồi, compact yếu-sao, và $\partial f(x) \subseteq L \, \overline{B}_{X^*}$.
4. Với mỗi $d \in X$, ta có $f'(x; d) = \max \{ \langle d, y \rangle : y \in \partial f(x) \}$, và giá trị lớn nhất này đạt được.
:::

::: proof
(1) Tính liên tục tại $x$ cho $\delta > 0$ với $f \le f(x) + 1$ trên $B(x, \delta)$. Theo @thm:lcvf-lipschitz, $x \in \operatorname{int} \operatorname{dom} f$ và $f$ Lipschitz trên một hình cầu $B(x, r)$, với một hằng số $L$.

(2) Với $t < r / \lVert d \rVert$, tỉ sai phân trong @eq:cvsd-quotients thuộc $[-L \lVert d \rVert, L \lVert d \rVert]$, nên giới hạn $p(d)$ hữu hạn và $\lvert p(d) \rvert \le L \lVert d \rVert$. Để có tính dưới cộng tính, ta viết $x + t(d + e) = \frac12 (x + 2 t d) + \frac12 (x + 2 t e)$. Tính lồi cho
$$ \frac{f(x + t(d + e)) - f(x)}{t} \le \frac{f(x + 2 t d) - f(x)}{2t} + \frac{f(x + 2 t e) - f(x)}{2t} , $$
và $t \downarrow 0$ cho $p(d + e) \le p(d) + p(e)$. Cùng với $p(t d) = t p(d)$ với $t > 0$, điều này cho thấy hàm $p$ dưới tuyến tính. Ngoài ra $0 = p(0) \le p(d) + p(-d)$.

(3) và (4). Cố định $d \in X$. Trên đường thẳng $\mathbb{R} d$, cho $\ell_0(t d) = t p(d)$. Khi đó $\ell_0 \le p$ trên đường thẳng này: với $t \ge 0$ hai vế bằng nhau, và với $t < 0$ ta được $t p(d) = \lvert t \rvert (-p(d)) \le \lvert t \rvert p(-d) = p(t d)$. Theo @thm:hahn-dominated, tồn tại một ánh xạ tuyến tính $\ell$ trên $X$ với $\ell = \ell_0$ trên $\mathbb{R} d$ và $\ell \le p$ trên $X$. Khi đó $\ell(w) \le L \lVert w \rVert$ và $-\ell(w) = \ell(-w) \le L \lVert w \rVert$, nên $\ell \in X^*$ với $\lVert \ell \rVert \le L$. Vì $\ell \le p = f'(x; \cdot)$, nhận xét sau định nghĩa của $f'(x; d)$ cho $\ell \in \partial f(x)$, và $\langle d, \ell \rangle = p(d)$. Mỗi $y \in \partial f(x)$ thỏa mãn $\langle d, y \rangle \le p(d)$, nên $p(d)$ là giá trị lớn nhất, và nó đạt được. Chính cận $\langle w, y \rangle \le p(w) \le L \lVert w \rVert$ này cũng cho $\partial f(x) \subseteq L \, \overline{B}_{X^*}$. Hình cầu này compact yếu-sao theo @thm:wtop-alaoglu, và $\partial f(x)$ đóng yếu-sao trong nó, nên $\partial f(x)$ compact yếu-sao.
:::

Vậy tính liên tục tại một điểm cho hai điều: $f$ Lipschitz gần $x$, và các dưới gradient tại $x$ lập thành một tập bị chặn không rỗng. Cả hai đều không đúng với hàm của @sec:cvsd-opening. Định lý không cần tính đầy đủ. Trên một không gian Banach, mỗi $f \in \Gamma_0(X)$ liên tục trên $\operatorname{int} \operatorname{dom} f$ theo @thm:lcvf-core, nên ở đó định lý áp dụng được tại mỗi điểm trong của miền hữu hiệu.

::: corollary cor:cvsd-gateaux (Đạo hàm Gâteaux) {lean="none: Mathlib không có dưới vi phân của một hàm lồi trên một không gian định chuẩn"}
Cho $f$ như trong @thm:cvsd-max-formula. Khi đó $f$ khả vi Gâteaux tại $x$ khi và chỉ khi $\partial f(x)$ có đúng một phần tử. Trong trường hợp này $\partial f(x) = \{ y \}$, với $y$ là đạo hàm Gâteaux.
:::

::: proof
Nếu $\partial f(x) = \{ y \}$, thì công thức max cho $f'(x; d) = \langle d, y \rangle$ với mỗi $d$. Giới hạn từ bên trái theo hướng $d$ là $-f'(x; -d) = \langle d, y \rangle$, nên giới hạn hai phía của @def:bder-gateaux tồn tại và được cho bởi ánh xạ tuyến tính bị chặn $y$. Ngược lại, cho $f'(x; \cdot) = y$ tuyến tính và bị chặn. Mỗi $w \in \partial f(x)$ thỏa mãn $\langle d, w \rangle \le \langle d, y \rangle$ với mọi $d$. Thay $d$ bằng $-d$, ta được $w = y$.
:::

## Chuẩn của $C[0, 1]$

Cho $X = C[0, 1]$ với chuẩn max, cho $u \ne 0$, và cho $M = \{ t : \lvert u(t) \rvert = \lVert u \rVert \}$ và $s(t) = \operatorname{sign} u(t)$ với $t \in M$. Ta viết $\delta_t$ cho phiếm hàm $v \mapsto v(t)$, như vậy $\lVert \delta_t \rVert = 1$. Ta khẳng định rằng
$$ \lVert \cdot \rVert'(u; d) = \max_{t \in M} s(t) d(t) . $$ {#eq:cvsd-max-norm}
Với $t \in M$, ta có $\lVert u + \tau d \rVert \ge s(t)(u(t) + \tau d(t)) = \lVert u \rVert + \tau s(t) d(t)$, và điều này cho "$\ge$". Để có "$\le$", cho $\tau_k \downarrow 0$, và chọn $t_k$ với $\lvert u(t_k) + \tau_k d(t_k) \rvert = \lVert u + \tau_k d \rVert$. Một dãy con có $t_k \to t^*$, và khi đó $\lvert u(t^*) \rvert = \lVert u \rVert$, nên $t^* \in M$. Với $k$ lớn, các số $u(t_k)$ và $u(t_k) + \tau_k d(t_k)$ có dấu $s(t^*)$, nên
$$ \lVert u + \tau_k d \rVert = s(t^*) \bigl( u(t_k) + \tau_k d(t_k) \bigr) \le \lVert u \rVert + \tau_k s(t^*) d(t_k) . $$
Khi đó các tỉ sai phân không vượt quá $s(t^*) d(t_k)$, và số này dần tới $s(t^*) d(t^*)$.

Cho $K$ là bao lồi đóng yếu-sao của các phiếm hàm $s(t) \delta_t$ với $t \in M$. Hàm tựa của nó đối với cặp $(X^*, X)$ là vế phải của @eq:cvsd-max-norm, theo phần 1 của @prop:csep-support-function. Theo công thức max, tập lồi đóng yếu-sao $\partial \lVert \cdot \rVert (u)$ có cùng hàm tựa. Vậy phần 3 của @prop:csep-support-function, áp dụng cho cặp $(X^*, X)$, cho $\partial \lVert \cdot \rVert (u) = K$.

Lấy $u(t) = \cos 2 \pi t$. Khi đó $M = \{ 0, \frac12, 1 \}$ với các dấu $1, -1, 1$. Bao lồi của ba điểm là tập compact, nên nó đóng yếu-sao, và
$$ \partial \lVert \cdot \rVert (u) = \{ \lambda_1 \delta_0 - \lambda_2 \delta_{1/2} + \lambda_3 \delta_1 : \lambda_i \ge 0 , \ \lambda_1 + \lambda_2 + \lambda_3 = 1 \} . $$
Với $d(t) = t$, công thức max cho $\max(0, -\frac12, 1) = 1$, đạt được tại $\delta_1$. Tập này có nhiều hơn một điểm, nên chuẩn không khả vi Gâteaux tại $u$.

## Dưới gradient của hàm liên hợp

::: proposition prop:cvsd-inverse (Dưới gradient và hàm liên hợp) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $X$ là một không gian định chuẩn, cho $f \colon X \to (-\infty, +\infty]$ chính thường, và cho $x \in X$ và $y \in X^*$.

1. $y \in \partial f(x)$ khi và chỉ khi $f(x) + f^*(y) = \langle x, y \rangle$.
2. Nếu $f \in \Gamma_0(X)$, thì $y \in \partial f(x)$ khi và chỉ khi $x \in \partial f^*(y)$. Ở đây $f^*$ là một hàm trên không gian Banach $X^*$, nên $\partial f^*(y) \subseteq X^{**}$, và ta coi $x$ là phần tử của $X^{**}$ qua phép nhúng chính tắc.
:::

::: proof
(1) Điều kiện @eq:cvsd-subgradient nói rằng $\langle u, y \rangle - f(u) \le \langle x, y \rangle - f(x)$ với mọi $u$, tức là $f^*(y) \le \langle x, y \rangle - f(x)$. Bất đẳng thức Fenchel-Young cho chiều ngược lại.

(2) Phát biểu $x \in \partial f^*(y)$ nói rằng $\langle x, v \rangle - f^*(v) \le \langle x, y \rangle - f^*(y)$ với mọi $v \in X^*$. Supremum theo $v$ của vế trái là $f^{**}(x)$ đối với cặp đối ngẫu $(X, X^*)$. Theo @thm:lcvf-fenchel-moreau, $f^{**}(x) = f(x)$, nên điều kiện là $f(x) + f^*(y) \le \langle x, y \rangle$. Theo phần 1, đây chính là $y \in \partial f(x)$.
:::

Trong một không gian không phản xạ, $\partial f^*(y)$ có thể chứa các phần tử của $X^{**}$ nằm ngoài $X$, và phần 2 không nói gì về chúng (@exr:cvsd-support-subdifferential).

## Khi công thức không còn đúng

Cho $f(t) = -\sqrt t$ với $t \ge 0$ và $f(t) = +\infty$ với $t < 0$. Khi đó $f \in \Gamma_0(\mathbb{R})$ và $f(0) = 0$, nhưng $f'(0; 1) = \lim_{t \downarrow 0} -t^{-1/2} = -\infty$. Một độ dốc $y$ tại $0$ phải thỏa mãn $-\sqrt t \ge y t$ với mọi $t > 0$, và điều này không đúng với $t$ nhỏ. Vậy $\partial f(0) = \emptyset$. Hàm này hữu hạn tại $0$ và không liên tục tại đó, vì nó bằng $+\infty$ ở bên trái. Với hàm chỉ của $[0, 1]$ tại $0$, dưới vi phân là $(-\infty, 0]$: không rỗng, nhưng không bị chặn.

::: check chk:cvsd-max-formula
1. Tìm $\partial f(0)$ với $f(t) = \max(t, 2t)$ trên $\mathbb{R}$, và kiểm tra công thức max tại $d = \pm 1$.
2. Tìm $\partial \lVert \cdot \rVert_1 (1, 0)$ trong $\mathbb{R}^2$.
3. Cho $u(t) = t$ trong $C[0, 1]$. Tìm $\partial \lVert \cdot \rVert (u)$. Chuẩn có khả vi Gâteaux tại $u$ không?
:::
