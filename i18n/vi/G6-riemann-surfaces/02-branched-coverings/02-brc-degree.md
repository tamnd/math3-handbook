---
title: Bậc
source: content/G6-riemann-surfaces/02-branched-coverings/02-brc-degree.md
source_hash: "fd6dd464"
translator: agent
reviewed_by: ""
---

Bốn ánh xạ của Mục 2.1 nhận hầu hết các giá trị cùng một số lần. Mục này chứng tỏ rằng điều đó đúng với mọi ánh xạ chỉnh hình khác hằng giữa các mặt compact, một khi các nghịch ảnh được đếm cả bội.

## Bội

Trong mục này, $X$ và $Y$ là các mặt Riemann và $f \colon X \to Y$ là một ánh xạ chỉnh hình khác hằng. Theo @thm:rsurf-local-normal-form, mỗi điểm $p \in X$ có một bản đồ $z$ với $z(p) = 0$, và $f(p)$ có một bản đồ $w$ với $w(f(p)) = 0$, sao cho $w \circ f = z^k$ gần $p$ với một số nguyên $k \ge 1$ nào đó.

::: definition def:brc-multiplicity (Bội)
Cho $p \in X$, và cho $z$ và $w$ là các bản đồ tại $p$ và tại $f(p)$, triệt tiêu tại các điểm đó. Cấp $k \ge 1$ của không điểm của $w \circ f$ tại $p$, viết trong bản đồ $z$, là bội của $f$ tại $p$. Nó được ký hiệu là $e_p$, hoặc $e_p(f)$, và còn được gọi là **chỉ số phân nhánh** của $f$ tại $p$.
:::

::: lean def:brc-multiplicity
:::

Cấp này không phụ thuộc vào các bản đồ. Một bản đồ khác tại $p$ có dạng $\varphi(z)$ với $\varphi(0) = 0$ và $\varphi'(0) \ne 0$, và một bản đồ khác tại $f(p)$ có dạng $\psi(w)$ với $\psi(0) = 0$ và $\psi'(0) \ne 0$. Không phép đổi nào trong hai phép này làm thay đổi cấp của một không điểm. Cho $f$ là một hàm phân hình trên $X$, xem như một ánh xạ vào $\mathbb{P}^1$ như trong @prop:rsurf-meromorphic-maps. Khi đó $e_p$ là cấp của không điểm của $f - f(p)$ tại $p$ khi $f(p) \ne \infty$, và là cấp của cực điểm khi $f(p) = \infty$. Nếu $g \colon Y \to Z$ là một ánh xạ chỉnh hình khác hằng nữa thì cấp của các không điểm nhân với nhau qua phép hợp thành, nên
$$ e_p(g \circ f) = e_{f(p)}(g) \, e_p(f) . $$ {#eq:brc-multiplicity-chain}

::: definition def:brc-branch-point (Điểm phân nhánh và điểm rẽ nhánh)
Một điểm $p \in X$ với $e_p \ge 2$ là một **điểm phân nhánh** của $f$, và ảnh $f(p)$ của nó là một **điểm rẽ nhánh** của $f$.
:::

::: lean def:brc-branch-point
:::

Trong dạng chuẩn tắc $w = z^k$, đạo hàm $k z^{k-1}$ khác $0$ khi $z \ne 0$, nên mỗi điểm gần $p$ khác $p$ có bội $1$. Do đó các điểm phân nhánh lập thành một tập rời rạc đóng, và một mặt compact $X$ chỉ có hữu hạn điểm như vậy.

## Bậc của một ánh xạ

::: theorem thm:brc-degree (Bậc) {lean="none: Mathlib không có dạng chuẩn tắc địa phương của một ánh xạ chỉnh hình giữa các mặt Riemann, cũng không có bậc của một ánh xạ như vậy"}
Cho $X$ và $Y$ là các mặt Riemann compact và cho $f \colon X \to Y$ là một ánh xạ chỉnh hình khác hằng.

1. Với mỗi $q \in Y$, thớ $f^{-1}(q)$ hữu hạn, và số
$$ d_q = \sum_{p \in f^{-1}(q)} e_p $$ {#eq:brc-fibre-sum}
không phụ thuộc vào $q$.
2. Nếu $g \colon Y \to Z$ là một ánh xạ chỉnh hình khác hằng vào một mặt Riemann compact $Z$ thì $d(g \circ f) = d(g) \, d(f)$, trong đó $d$ là số trong phần 1.
:::

::: proof
1. Thớ $f^{-1}(q)$ đóng, nên nó compact. Nó rời rạc theo dạng chuẩn tắc, vì $p$ là điểm duy nhất gần $p$ có $z^k = 0$. Vậy nó hữu hạn, chẳng hạn $\{ p_1, \dots, p_r \}$, với $e_{p_i} = k_i$. Lấy các lân cận mở $U_i$ của $p_i$, rời nhau từng đôi, với các bản đồ $z_i$ mà trong đó $f$ là $z_i \mapsto z_i^{k_i}$, ứng với một bản đồ chung $w$ tại $q$ có $w(q) = 0$. Cố định $\delta > 0$ nhỏ, và thu hẹp $U_i$ thành đĩa $|z_i| < \delta^{1/k_i}$. Khi đó $f$ biến mỗi $U_i$ lên tập $V_0$ gồm các điểm có $|w| < \delta$.

Ta khẳng định rằng có một lân cận $V \subseteq V_0$ của $q$ với $f^{-1}(V) \subseteq U_1 \cup \dots \cup U_r$. Nếu không, có các điểm $x_m \notin \bigcup U_i$ với $w(f(x_m)) \to 0$. Tập $X \setminus \bigcup U_i$ compact, nên một dãy con của $(x_m)$ hội tụ tới một điểm $x$ nằm ngoài $\bigcup U_i$, và $f(x) = q$ do tính liên tục. Điều này mâu thuẫn với $f^{-1}(q) \subseteq \bigcup U_i$.

Cho $q' \in V$ với $q' \ne q$, và $w(q') = c \ne 0$. Trong $U_i$, phương trình $z_i^{k_i} = c$ có $k_i$ nghiệm, và $k_i z_i^{k_i - 1} \ne 0$ tại mỗi nghiệm, nên mỗi nghiệm là một điểm có bội $1$. Vì $f^{-1}(q') \subseteq \bigcup U_i$, điều này cho $d_{q'} = k_1 + \dots + k_r = d_q$. Vậy $q \mapsto d_q$ là hằng địa phương, và nó là hằng vì $Y$ liên thông.

2. Theo phần 1 cho $f$ và @eq:brc-multiplicity-chain, thớ của $g \circ f$ phía trên $s \in Z$ cho
$$ \sum_{q \in g^{-1}(s)} \sum_{p \in f^{-1}(q)} e_q(g) \, e_p(f) = \sum_{q \in g^{-1}(s)} e_q(g) \, d(f) = d(g) \, d(f) . $$
:::

::: definition def:brc-degree (Bậc)
Số $d_q$ của @thm:brc-degree là **bậc của ánh xạ chỉnh hình** $f$, ký hiệu là $\deg f$.
:::

::: lean def:brc-degree
:::

Vậy $f$ nhận mỗi giá trị của $Y$ đúng $\deg f$ lần, tính cả bội, và nó nhận mỗi giá trị không phải là điểm rẽ nhánh tại đúng $\deg f$ điểm (@fig:brc-fibre-count). Với một hàm phân hình $f$ trên một mặt compact $X$, thớ phía trên $\infty$ cho thấy $\deg f$ là số cực điểm, tính cả cấp. Thớ phía trên $0$ cho số không điểm, nên một hàm phân hình khác hằng trên một mặt compact có số không điểm bằng số cực điểm.

::: figure fig:brc-fibre-count {fig=g6-brc-fibre-count width=0.7}
Một ánh xạ bậc $3$, vẽ với $X$ nằm trên $Y$. Phía trên hầu hết các điểm của $Y$, thớ có ba điểm. Phía trên điểm rẽ nhánh $q$, hai lá gặp nhau tại một điểm $p$ với $e_p = 2$, và thớ là $\{ p, p' \}$ với $e_p + e_{p'} = 2 + 1 = 3$.
:::

Các ánh xạ của Mục 2.1 có các bậc $n$, $2$, $2$ và $d$, và có các điểm phân nhánh đã tìm thấy ở đó.

::: corollary cor:brc-simple-pole (Một cực điểm đơn) {lean="none: phát biểu nói về một ánh xạ vào mặt cầu Riemann, mà Mathlib không xem là một đa tạp phức"}
Cho $X$ là một mặt Riemann compact có một hàm phân hình $f$ với đúng một cực điểm, cực điểm đó có cấp $1$. Khi đó $f \colon X \to \mathbb{P}^1$ là một ánh xạ song chỉnh hình.
:::

::: proof
Thớ phía trên $\infty$ cho $\deg f = 1$. Vậy mỗi thớ là một điểm $p$ với $e_p = 1$, và $f$ là một song ánh. Trong dạng chuẩn tắc, $f$ là $z \mapsto z$ gần mỗi điểm, nên ánh xạ ngược chỉnh hình.
:::

Vậy một mặt compact giống $g \ge 1$ không có hàm phân hình nào với đúng một cực điểm, cực điểm đơn, vì $\mathbb{P}^1$ có giống $0$. Với một hình xuyến, đây là @cor:ell-no-order-one của N5.

## Hàm hữu tỉ

Theo @prop:rsurf-sphere-functions, các hàm phân hình trên $\mathbb{P}^1$ là các hàm hữu tỉ. Ta viết $f = p/q$ với các đa thức $p$ và $q$ không có nghiệm chung, $q \ne 0$.

::: proposition prop:brc-rational-degree (Bậc của một hàm hữu tỉ) {lean="none: một hàm hữu tỉ là một ánh xạ từ mặt cầu Riemann vào chính nó, và Mathlib không xem mặt cầu là một đa tạp phức"}
Cho $f = p/q$ là một hàm hữu tỉ khác hằng ở dạng tối giản. Khi đó $f \colon \mathbb{P}^1 \to \mathbb{P}^1$ có bậc $\max(\deg p, \deg q)$.
:::

::: proof
Ta đếm thớ phía trên $0$. Nếu $p(a) = 0$ với $a \in \mathbb{C}$ thì $q(a) \ne 0$, nên $f$ có một không điểm tại $a$, cùng cấp với không điểm của $p$. Các không điểm này góp tổng cộng $\deg p$. Tại $\infty$, trong bản đồ $u = 1/z$,
$$ f(1/u) = u^{\deg q - \deg p} \, \frac{a_0 + a_1 u + \dots}{b_0 + b_1 u + \dots} , $$
trong đó $a_0$ và $b_0$ là các hệ số cao nhất của $p$ và $q$. Vậy $f$ có một không điểm cấp $\deg q - \deg p$ tại $\infty$ nếu $\deg q > \deg p$, và $f(\infty) \ne 0$ trong trường hợp còn lại. Tổng là $\deg p + \max(0, \deg q - \deg p) = \max(\deg p, \deg q)$.
:::

Các ánh xạ Möbius là các hàm hữu tỉ bậc $1$, nên chúng là các tự đẳng cấu của $\mathbb{P}^1$, như trong @thm:rsurf-automorphisms.

::: check chk:brc-degree
1. Tìm các điểm phân nhánh của $f(z) = z^2 + 1/z^2$ trên $\mathbb{P}^1$ cùng bội của chúng, và kiểm tra rằng thớ phía trên $\infty$ cho $\deg f = 4$.
2. Dùng @eq:brc-multiplicity-chain để tìm $e_0$ của $z \mapsto (z^2)^3$, và so sánh với bậc.
3. Cho $f$ là một hàm phân hình khác hằng trên một hình xuyến $\mathbb{C}/\Lambda$. Vì sao $f$ có ít nhất hai cực điểm, tính cả cấp?
:::
