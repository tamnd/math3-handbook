---
title: "Mặt, pháp tuyến và điểm lộ"
source: content/G26-convex-geometry/02-convex-bodies/07-cbod-faces.md
source_hash: "3e3e31c3"
translator: agent
reviewed_by: ""
---

## Mặt xem như một đạo hàm

Mặt $F(K, u)$ trong @def:cbod-support-function là tập compact, lồi và khác rỗng, nên nó là một vật thể lồi có hàm tựa riêng. Hàm tựa đó là một đạo hàm của $h_K$.

::: proposition prop:cbod-face-support (Hàm tựa của một mặt) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Cho $K$ là một vật thể lồi và $u \ne 0$. Với mọi $v \in \mathbb{R}^n$,
$$ h_{F(K, u)}(v) = h_K'(u; v) = \lim_{t \downarrow 0} \frac{h_K(u + tv) - h_K(u)}{t} . $$ {#eq:cbod-face-support}
:::

::: proof
Giới hạn này tồn tại theo @prop:cbod-directional. Viết $h = h_K$. Nếu $x \in F(K, u)$ và $t > 0$, thì $h(u + tv) \ge \langle x, u + tv \rangle = h(u) + t\langle x, v \rangle$. Vậy $h'(u; v) \ge \langle x, v \rangle$, và lấy giá trị lớn nhất theo $x$ ta được $h'(u; v) \ge h_{F(K, u)}(v)$.

Để chứng minh bất đẳng thức kia, lấy $t > 0$ đủ nhỏ để $u + tv \ne 0$, và lấy một điểm $x_t \in F(K, u + tv)$. Khi đó
$$ h(u + tv) = \langle x_t, u \rangle + t \langle x_t, v \rangle \le h(u) + t \langle x_t, v \rangle . $$
Lấy $t_k \downarrow 0$ sao cho $x_{t_k}$ hội tụ tới một điểm $x \in K$. Khi đó $\langle x, u \rangle = \lim h(u + t_k v) = h(u)$, vì $h$ liên tục, nên $x \in F(K, u)$. Bất đẳng thức ở trên cho $h'(u; v) \le \langle x, v \rangle \le h_{F(K, u)}(v)$.
:::

::: corollary cor:cbod-face-sum (Các mặt của một tổng) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Với các vật thể lồi $K$ và $L$ và $u \ne 0$, $F(K + L, u) = F(K, u) + F(L, u)$.
:::

::: proof
Theo @prop:cbod-support-rules, $h_{K + L} = h_K + h_L$, nên các đạo hàm theo hướng cộng lại với nhau. Theo @eq:cbod-face-support, hai vế có cùng một hàm tựa, và @thm:cbod-support cho thấy hai vế bằng nhau.
:::

Trong mặt phẳng, đây là quy tắc của @ex:cbod-triangle-hexagon. Một cạnh của $K + L$ có pháp tuyến ngoài $u$ là tổng của các mặt theo hướng $u$, và mỗi mặt là một cạnh hoặc một đỉnh.

::: corollary cor:cbod-gradient (Các điểm trơn của hàm tựa) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Cho $K$ là một vật thể lồi và $u \ne 0$. Khi đó $h_K$ có đạo hàm tại $u$ khi và chỉ khi $F(K, u)$ chỉ gồm một điểm $x$, và khi đó $\nabla h_K(u) = x$. Tập các vectơ đơn vị $u$ mà tại đó điều này không xảy ra có độ đo $\sigma = 0$.
:::

::: proof
Nếu $F(K, u) = \{x\}$, thì $h_K'(u; v) = \langle x, v \rangle$ với mọi $v$. Nói riêng, hai đạo hàm riêng một phía theo mỗi tọa độ bằng nhau, nên mọi đạo hàm riêng đều tồn tại. Theo @thm:cbod-differentiable-ae, phần 1, $h_K$ có đạo hàm tại $u$, và đạo hàm đó là $x$. Ngược lại, nếu $h_K$ có đạo hàm tại $u$, thì $h_{F(K, u)}(v) = \langle \nabla h_K(u), v \rangle$, và đây là hàm tựa của điểm $\nabla h_K(u)$. Theo @thm:cbod-support, $F(K, u) = \{\nabla h_K(u)\}$.

Theo @thm:cbod-differentiable-ae, phần 2, tập $N$ các điểm mà tại đó $h_K$ không có đạo hàm là một tập Borel có độ đo không. Vì $F(K, \lambda u) = F(K, u)$ với $\lambda > 0$, $N$ là một nón. Theo @thm:cvar-polar, $\operatorname{vol}(N \cap B) = \frac1n \sigma(N \cap S^{n-1})$, nên $\sigma(N \cap S^{n-1}) = 0$.
:::

## Nón pháp tuyến

::: definition def:cbod-normal-cone (Nón pháp tuyến) {lean="none: Mathlib không có nón pháp tuyến của một tập lồi"}
*Nón pháp tuyến* của một vật thể lồi $K$ tại một điểm $x \in K$ là $N(K, x) = \{ u : \langle x, u \rangle = h_K(u) \}$. Với $u \ne 0$, điều kiện này nói rằng $x \in F(K, u)$.
:::

Tập $N(K, x)$ là một nón lồi đóng. Nó bằng $\{0\}$ khi $x$ là một điểm trong. Tại một đỉnh của một đa giác, nó là góc giữa các pháp tuyến ngoài của hai cạnh tại đỉnh đó. Tại một điểm mà ở đó biên trơn, nó là một tia.

::: example ex:cbod-ellipse-normals (Các pháp tuyến của một hình elip)
Cho $K = \{ x : x_1^2/a^2 + x_2^2/b^2 \le 1 \}$. Theo @ex:cbod-support-examples, $h_K(u) = (a^2 u_1^2 + b^2 u_2^2)^{1/2}$, và hàm này có đạo hàm tại mọi $u \ne 0$. Theo @cor:cbod-gradient, $F(K, u)$ chỉ gồm một điểm $\nabla h_K(u) = (a^2 u_1, b^2 u_2)/h_K(u)$. Giải ra $u$: một điểm biên $x$ có nón pháp tuyến $N(K, x) = \{ \lambda (x_1/a^2, x_2/b^2) : \lambda \ge 0 \}$. Với $a \ne b$, đường pháp tuyến này chỉ đi qua tâm tại bốn đầu mút của các trục.
:::

## Điểm lộ và định lý Straszewicz

::: definition def:cbod-exposed (Mặt lộ và điểm lộ) {lean="none: Mathlib có các khái niệm này dưới tên IsExposed và Set.exposedPoints"}
Một **mặt lộ** của một vật thể lồi $K$ là một tập $F(K, u)$ với $u \ne 0$. Một điểm $x \in K$ là một **điểm lộ** nếu $\{x\} = F(K, u)$ với một $u \ne 0$ nào đó. Ta viết $\operatorname{exp} K$ cho tập các điểm lộ.
:::

Một điểm lộ là một điểm cực biên (@sec:cvxh-extreme), như trong @exr:cvxh-exposed. Cho $\{x\} = F(K, u)$ và $x = \frac12(y + z)$ với $y, z \in K$. Khi đó $\langle y, u \rangle$ và $\langle z, u \rangle$ không lớn hơn $h_K(u)$ và có trung bình bằng $h_K(u)$, nên cả hai điểm nằm trong $F(K, u)$, và $y = z = x$. Điều ngược lại không đúng (@fig:cbod-exposed).

::: example ex:cbod-stadium (Một hình sân vận động)
Cho $K = \operatorname{conv}\big( B((-1, 0), 1) \cup B((1, 0), 1) \big) = [-1, 1] \times \{0\} + B$, với $h_K(u) = |u_1| + |u|$. Biên của nó gồm hai đoạn thẳng trên các đường thẳng $x_2 = \pm 1$ và hai nửa đường tròn. Điểm $p = (1, 1)$ là điểm cực biên: nếu $p = \frac12(y + z)$ với $y, z \in K$, thì $y_2 = z_2 = 1$, và $K \cap \{x_2 = 1\} = [-1, 1] \times \{1\}$ buộc $y = z = p$. Nhưng $\langle p, u \rangle = u_1 + u_2$ chỉ bằng $|u_1| + |u|$ khi $u_1 = 0$ và $u_2 \ge 0$. Vậy $N(K, p)$ là tia của $e_2$, và mặt lộ duy nhất chứa $p$ là đoạn thẳng $F(K, e_2) = [-1, 1] \times \{1\}$. Bốn điểm $(\pm 1, \pm 1)$ là điểm cực biên nhưng không phải là điểm lộ.

Một mặt lộ của một mặt lộ không nhất thiết là một mặt lộ của $K$. Ở đây $F(F(K, e_2), e_1) = \{(1, 1)\}$, và tập này không bằng $F(K, u)$ với bất kỳ $u$ nào.
:::

::: figure fig:cbod-exposed {fig=g26-cbod-exposed width=0.75}
Hình sân vận động $[-1, 1] \times \{0\} + B$. Bốn chấm rỗng $(\pm 1, \pm 1)$, nơi một đoạn thẳng gặp một nửa đường tròn, là điểm cực biên nhưng không phải là điểm lộ. Đường thẳng tựa duy nhất đi qua $(1, 1)$ là đường thẳng $x_2 = 1$, và nó chạm vào toàn bộ đoạn thẳng phía trên. Mỗi điểm khác của các nửa đường tròn là điểm lộ.
:::

::: pitfall pit:cbod-faces-exposed
Một số sách gọi một tập con lồi $F$ của $K$ là một mặt nếu mỗi đoạn thẳng của $K$ có phần trong tương đối cắt $F$ đều nằm trong $F$. Mỗi mặt lộ là một mặt theo nghĩa này, nhưng điều ngược lại không đúng: $\{(1, 1)\}$ là một mặt của hình sân vận động nhưng không phải là một mặt lộ.
:::

Trong hình sân vận động, các điểm lộ trù mật trong tập các điểm cực biên. Với mọi vật thể, **định lý Straszewicz** khẳng định điều này [@straszewicz1935].

::: theorem thm:cbod-straszewicz (Định lý Straszewicz) {lean="none: Mathlib không có định lý Straszewicz"}
Cho $K$ là một vật thể lồi. Khi đó $K = \operatorname{conv}(\overline{\operatorname{exp} K})$, nên $K$ là bao đóng của bao lồi của các điểm lộ của nó, và mỗi điểm cực biên của $K$ là một giới hạn của các điểm lộ.
:::

::: proof
Trước hết, một điểm $x \in K$ xa một điểm $c$ nhất là một điểm lộ. Nếu $x = c$, thì $K = \{c\}$. Trong trường hợp còn lại, đặt $u = x - c$. Với $y \in K$, bất đẳng thức Cauchy-Schwarz cho $\langle y - c, u \rangle \le |y - c| |u| \le |u|^2 = \langle x - c, u \rangle$, nên $x \in F(K, u)$. Nếu $y \in F(K, u)$, thì mọi dấu bằng đều xảy ra, nên $y - c = u$ và $y = x$.

Đặt $E = \overline{\operatorname{exp} K} \subseteq K$, một tập compact, và $M = \operatorname{conv} E$. Theo @cor:cvxh-hull-compact, $M$ là tập compact, và $M \subseteq K$. Cho $x \in K \setminus M$. Theo @thm:cvxh-separation, có một vectơ đơn vị $u$ với $\alpha = \langle x, u \rangle > \beta = \max_M \langle \cdot, u \rangle$. Gọi $D$ là đường kính của $K$, lấy $t > D^2 / (2(\alpha - \beta))$ và $c = x - tu$. Một điểm $y \in K$ xa $c$ nhất là một điểm lộ, nên $y \in M$ và
$$ |y - c|^2 = |y - x|^2 + 2t \langle y - x, u \rangle + t^2 \le D^2 + 2t(\beta - \alpha) + t^2 < t^2 = |x - c|^2 . $$
Điều này mâu thuẫn với cách chọn $y$. Vậy $K = M$.

Cho $x$ là một điểm cực biên của $K$. Khi đó $x = \sum_{i=1}^m \lambda_i z_i$ với $z_i \in E$ và $\lambda_i > 0$. Nếu $m = 1$, thì $x = z_1$. Nếu $m \ge 2$, thì $x = \lambda_1 z_1 + (1 - \lambda_1) y$ với $y = \sum_{i \ge 2} \lambda_i z_i / (1 - \lambda_1) \in K$, và vì $x$ là điểm cực biên nên $z_1 = x$. Vậy $x \in E$. Cuối cùng, một tổ hợp lồi của các giới hạn của điểm lộ là một giới hạn của các tổ hợp lồi của điểm lộ. Vậy $M \subseteq \overline{\operatorname{conv}(\operatorname{exp} K)} \subseteq M$, vì $M$ đóng.
:::

::: check chk:cbod-faces

1. Tìm $F(C, u)$ với hình vuông $C = [-1, 1]^2$, khi $u = (1, 0)$ và khi $u = (1, 1)$.
2. Đỉnh $(1, 0)$ của nửa hình tròn $D^+$ có phải là một điểm lộ không?
3. Tìm $\nabla h_B(u)$ với $u \ne 0$, và kiểm tra @cor:cbod-gradient với hình cầu.
:::
